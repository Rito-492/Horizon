"""Compatibility imports for clients using the original MCP module."""

from ..pipeline.workspace import (
    VALID_SOURCES,
    ENV_KEY_RE,
    resolve_horizon_path,
    resolve_config_path,
    load_environment,
    load_config,
    make_storage,
    apply_source_filter,
    get_enabled_sources,
    items_to_dicts,
    dicts_to_items,
    get_source_counts,
    _load_mcp_secrets,
)

__all__ = [
    "VALID_SOURCES",
    "ENV_KEY_RE",
    "resolve_horizon_path",
    "resolve_config_path",
    "load_environment",
    "load_config",
    "make_storage",
    "apply_source_filter",
    "get_enabled_sources",
    "items_to_dicts",
    "dicts_to_items",
    "get_source_counts",
    "_load_mcp_secrets",
]
