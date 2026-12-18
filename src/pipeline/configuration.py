"""Inspect and validate a workspace without loading collectors or AI clients."""

from __future__ import annotations

import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from ..models import AIProvider, Config
from ..processing import ProfileRegistry
from .errors import PipelineError
from .workspace import (
    apply_source_filter,
    get_enabled_sources,
    load_config,
    load_environment,
    resolve_config_path,
    resolve_horizon_path,
)


_REDACTED = "<redacted>"
_SENSITIVE_NAME = re.compile(
    r"(?:^|[-_])(authorization|cookie|credential|key|password|secret|signature|token|api[-_]?key)(?:$|[-_])",
    re.IGNORECASE,
)


def _redact_config(value: Any, key: str = "") -> Any:
    """Redact secrets from expanded config while preserving its structure."""
    if key.lower().endswith("_env"):
        return value
    if _SENSITIVE_NAME.search(key):
        return _REDACTED
    if isinstance(value, dict):
        return {item_key: _redact_config(item, str(item_key)) for item_key, item in value.items()}
    if isinstance(value, list):
        return [_redact_config(item) for item in value]
    if not isinstance(value, str):
        return value

    lines = value.splitlines()
    if any(":" in line for line in lines):
        redacted_lines = []
        for line in lines:
            name, separator, header_value = line.partition(":")
            if separator and _SENSITIVE_NAME.search(name.strip()):
                line = f"{name}:{' ' if header_value.startswith(' ') else ''}{_REDACTED}"
            redacted_lines.append(line)
        value = "\n".join(redacted_lines)

    try:
        parts = urlsplit(value)
        if parts.scheme in {"http", "https"} and parts.netloc:
            netloc = parts.netloc
            if parts.username is not None or parts.password is not None:
                netloc = f"{_REDACTED}@{parts.hostname or ''}"
                if parts.port is not None:
                    netloc += f":{parts.port}"
            query = [
                (name, _REDACTED if _SENSITIVE_NAME.search(name) else item_value)
                for name, item_value in parse_qsl(parts.query, keep_blank_values=True)
            ]
            value = urlunsplit(parts._replace(netloc=netloc, query=urlencode(query)))
    except ValueError:
        pass
    return value


@dataclass
class PipelineContext:
    """Resolved execution context per call."""

    horizon_path: Path
    config_path: Path
    config: Config


class ConfigurationService:
    """Resolve the same settings for validation and every processing stage."""

    def get_effective_config(
        self,
        horizon_path: str | None = None,
        config_path: str | None = None,
        sources: list[str] | None = None,
    ) -> dict[str, Any]:
        """Return effective config after optional source filtering."""

        ctx, selected_sources, unknown_sources = self._build_context(
            horizon_path=horizon_path,
            config_path=config_path,
            sources=sources,
        )
        return {
            "horizon_path": str(ctx.horizon_path),
            "config_path": str(ctx.config_path),
            "selected_sources": selected_sources,
            "unknown_sources": unknown_sources,
            "config": _redact_config(ctx.config.model_dump(mode="json")),
        }

    async def validate_config(
        self,
        horizon_path: str | None = None,
        config_path: str | None = None,
        sources: list[str] | None = None,
        check_env: bool = True,
    ) -> dict[str, Any]:
        ctx, selected_sources, unknown_sources = self._build_context(
            horizon_path=horizon_path,
            config_path=config_path,
            sources=sources,
        )

        try:
            self._profiles(ctx).validate_config_references(ctx.config)
        except ValueError as exc:
            raise PipelineError(
                code="HZ_CONFIG_INVALID",
                message="Config references unknown processing profiles.",
                details={"config_path": str(ctx.config_path), "error": str(exc)},
            ) from exc

        warnings: list[str] = []
        missing_env: list[str] = []

        if check_env:
            required = []
            if ctx.config.ai.provider != AIProvider.OLLAMA:
                required.append(ctx.config.ai.api_key_env)
            for key in required:
                if not os.getenv(key):
                    missing_env.append(key)

            if ctx.config.sources.github and not os.getenv("GITHUB_TOKEN"):
                warnings.append("GITHUB_TOKEN is not set; GitHub fetching may hit strict rate limits.")

            if getattr(ctx.config, "email", None) and ctx.config.email and ctx.config.email.enabled:
                pwd_key = ctx.config.email.password_env
                if not os.getenv(pwd_key):
                    missing_env.append(pwd_key)

            if getattr(ctx.config, "webhook", None) and ctx.config.webhook and ctx.config.webhook.enabled:
                if ctx.config.webhook.url_env and not os.getenv(ctx.config.webhook.url_env):
                    missing_env.append(ctx.config.webhook.url_env)

        return {
            "horizon_path": str(ctx.horizon_path),
            "config_path": str(ctx.config_path),
            "ai": {
                "provider": ctx.config.ai.provider.value,
                "model": ctx.config.ai.model,
                "languages": list(ctx.config.ai.languages),
                "api_key_env": ctx.config.ai.api_key_env,
            },
            "collection": {
                "time_window_hours": ctx.config.collection.time_window_hours,
            },
            "digest": {
                "max_items": ctx.config.digest.max_items,
                "profile_order": list(ctx.config.digest.profile_order),
                "category_groups": {
                    key: group.model_dump(mode="json")
                    for key, group in ctx.config.digest.category_groups.items()
                },
                "group_by": ctx.config.digest.group_by,
                "default_group": ctx.config.digest.default_group,
                "default_group_limit": ctx.config.digest.default_group_limit,
            },
            "enabled_sources": get_enabled_sources(ctx.config),
            "processing": {
                "profiles_dir": ctx.config.processing.profiles_dir,
                "default_profile": ctx.config.processing.default_profile,
            },
            "selected_sources": selected_sources,
            "unknown_sources": unknown_sources,
            "missing_env": missing_env,
            "warnings": warnings,
        }

    def _build_context(
        self,
        horizon_path: str | None,
        config_path: str | None,
        sources: list[str] | None,
    ) -> tuple[PipelineContext, list[str], list[str]]:
        resolved_horizon = resolve_horizon_path(horizon_path)
        load_environment(resolved_horizon)
        resolved_config = resolve_config_path(resolved_horizon, config_path)
        config = load_config(resolved_config)
        effective_config, selected_sources, unknown_sources = apply_source_filter(config, sources)

        return (
            PipelineContext(
                horizon_path=resolved_horizon,
                config_path=resolved_config,
                config=effective_config,
            ),
            selected_sources,
            unknown_sources,
        )

    @staticmethod
    def _profiles(ctx: PipelineContext) -> ProfileRegistry:
        return ProfileRegistry.load(
            Path(ctx.config.processing.profiles_dir).expanduser(),
            ctx.config.processing.default_profile,
            base_dir=ctx.horizon_path,
        )
