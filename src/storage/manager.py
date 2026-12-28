"""Storage manager for configuration and state persistence."""

import json
import os
import re
import shutil
from pathlib import Path
from typing import Any

from pydantic import HttpUrl, ValidationError

from .._file_utils import _atomic_write_text
from ..models import Config


# Matches ${VAR_NAME} in string config values. Names follow env-var rules
# (ASCII letters, digits, underscore; must not start with a digit).
_ENV_VAR_PATTERN = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}")


def safe_output_path(root: Path, filename: str) -> Path:
    """Return an output path only when it resolves below root."""
    resolved_root = root.resolve()
    candidate = (resolved_root / filename).resolve()
    if candidate.parent != resolved_root:
        raise ValueError(f"Output path escapes intended root: {candidate}")
    return candidate


def _expand_env_vars(value: Any) -> Any:
    """Recursively expand ``${VAR}`` references inside any string leaves.

    Containers (dicts, lists, tuples) are walked; non-string leaves are
    returned unchanged. Strings with no ``${...}`` tokens are returned
    unchanged. References to unset variables are **left as-is**, so
    ``${MISSING}`` round-trips to ``${MISSING}`` and surfaces as a clear
    downstream error rather than a silent empty string.

    This is intentionally identical to the behaviour ``RSSScraper`` uses
    for RSS feed URLs, so a single ``${VAR}`` convention works everywhere
    in the config (AI ``base_url``, feed URLs, webhook URLs, ...).
    """
    if isinstance(value, str):
        return _ENV_VAR_PATTERN.sub(
            lambda m: os.environ.get(m.group(1), m.group(0)),
            value,
        )
    if isinstance(value, dict):
        return {k: _expand_env_vars(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_expand_env_vars(v) for v in value]
    if isinstance(value, tuple):
        return tuple(_expand_env_vars(v) for v in value)
    return value


class ConfigError(ValueError):
    """Raised when configuration is missing or invalid."""

    pass


def read_config_data(path: Path) -> dict:
    """Resolve the optional sibling files before environment or model overrides."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ConfigError("Expected a JSON object for the configuration")
    if data.get("sources") == "sources.json":
        source_file = safe_output_path(path.parent, "sources.json")
        data["sources"] = json.loads(source_file.read_text(encoding="utf-8"))
    digest = data.get("digest")
    if isinstance(digest, dict) and digest.get("preferences_file") == "preferences.md":
        preferences = safe_output_path(path.parent, "preferences.md").read_text(encoding="utf-8").strip()
        if not preferences or "preferences" in digest:
            raise ConfigError("Expected one non-empty preferences.md file")
        del digest["preferences_file"]
        digest["preferences"] = preferences
    return data


def load_runtime_config(data: Any) -> Config:
    """Resolve the same model selection for the CLI and the skill, without saving it."""
    # Editorial text is sent to the model verbatim. Never interpolate secrets into it.
    digest = data.get("digest") if isinstance(data, dict) else None
    data = _expand_env_vars(data)
    if isinstance(digest, dict) and "preferences" in digest:
        data["digest"]["preferences"] = digest["preferences"]
    provider = os.getenv("AI_PROVIDER", "").strip()
    model = os.getenv("AI_MODEL", "").strip()
    endpoint = os.getenv("AI_BASE_URL", "").strip()
    key_name = os.getenv("AI_API_KEY_ENV", "").strip()
    if any((provider, model, endpoint, key_name)):
        if not provider or not model:
            raise ConfigError("Set AI_PROVIDER and AI_MODEL together to override the JSON model.")
        if key_name and not re.fullmatch(r"[A-Z][A-Z0-9_]*_API_KEY", key_name):
            raise ConfigError("AI_API_KEY_ENV must name an uppercase *_API_KEY variable.")
        if endpoint:
            try:
                url = HttpUrl(endpoint)
            except ValidationError:
                raise ConfigError("AI_BASE_URL must be an HTTP(S) base URL.") from None
            if url.username or url.password or url.query or url.fragment:
                raise ConfigError("AI_BASE_URL must be an HTTP(S) base URL without credentials or query.")
        # Never inherit another provider's URL, credentials or fallback chain.
        if isinstance(data, dict) and isinstance(data.get("ai"), dict):
            data["ai"].update(
                provider=provider, model=model, base_url=endpoint or None,
                api_key_env=key_name or "AI_API_KEY", provider_chain=None,
            )
    return Config.model_validate(data)


class StorageManager:
    """Manages file-based storage for configuration and state."""

    def __init__(self, data_dir: str = "data", config_path: str | None = None):
        self.data_dir = Path(data_dir)
        self.config_path = Path(config_path) if config_path is not None else self.data_dir / "config.json"
        self.summaries_dir = self.data_dir / "summaries"

        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.summaries_dir.mkdir(parents=True, exist_ok=True)

    def load_config(self) -> Config:
        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {self.config_path}\n"
                f"Please create it based on the template in README.md"
            )

        try:
            data = read_config_data(self.config_path)
        except json.JSONDecodeError as e:
            raise ConfigError(f"Invalid JSON in configuration file: {self.config_path}\nError: {e}") from e
        except OSError as e:
            raise ConfigError(
                f"Cannot read configuration file: {self.config_path}\n" f"Error: {e}"
            ) from e

        try:
            return load_runtime_config(data)
        except ValidationError as e:
            raise ConfigError(
                f"Configuration validation failed for {self.config_path}\n"
                f"Details: {e}"
            ) from e

    def save_config(self, config: Config, backup: bool = True) -> Path:
        """Save configuration to config.json, optionally backing up the existing file.

        Args:
            config: The Config object to save.
            backup: If True and config.json exists, copy it to config.json.bak first.

        Returns:
            Path to the saved config file.
        """
        self.config_path.parent.mkdir(parents=True, exist_ok=True)

        if backup and self.config_path.exists():
            shutil.copy2(self.config_path, self.config_path.with_suffix(".json.bak"))

        content = json.dumps(
            config.model_dump(mode="json"), indent=2, ensure_ascii=False
        )
        _atomic_write_text(self.config_path, f"{content}\n")

        return self.config_path

    def save_daily_summary(self, date: str, markdown: str, language: str = "en") -> Path:
        filename = f"horizon-{date}-{language}.md"
        filepath = safe_output_path(self.summaries_dir, filename)

        _atomic_write_text(filepath, markdown)

        return filepath

    def load_subscribers(self) -> list:
        """Loads the list of email subscribers."""
        subscribers_path = self.data_dir / "subscribers.json"
        if not subscribers_path.exists():
            return []

        try:
            with open(subscribers_path, "r", encoding="utf-8") as f:
                subscribers = json.load(f)
        except (json.JSONDecodeError, UnicodeError) as exc:
            raise ConfigError(f"Invalid subscriber file: {subscribers_path}") from exc
        if not isinstance(subscribers, list) or any(not isinstance(address, str) for address in subscribers):
            raise ConfigError(f"Invalid subscriber list: {subscribers_path}; expected a list of strings")
        return subscribers

    def add_subscriber(self, email_addr: str):
        """Adds a new subscriber email."""
        subscribers = self.load_subscribers()
        if email_addr not in subscribers:
            subscribers.append(email_addr)
            self._save_subscribers(subscribers)

    def remove_subscriber(self, email_addr: str):
        """Removes a subscriber email."""
        subscribers = self.load_subscribers()
        if email_addr in subscribers:
            subscribers.remove(email_addr)
            self._save_subscribers(subscribers)

    def _save_subscribers(self, subscribers: list):
        """Helper to save subscribers list."""
        subscribers_path = self.data_dir / "subscribers.json"
        _atomic_write_text(subscribers_path, json.dumps(subscribers, indent=2))
