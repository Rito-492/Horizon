"""Compatibility imports for clients using the original MCP module."""

from ..pipeline.errors import (
    PipelineError as HorizonMcpError,
)

__all__ = [
    "HorizonMcpError",
]
