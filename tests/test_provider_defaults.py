"""The available providers must work without optional vendor SDKs."""

import pytest
from pydantic import ValidationError

from src.ai.client import create_ai_client
from src.models import AI_PROVIDER_DEFAULTS, AIConfig, AIProvider, SOURCE_REGISTRY


def test_defaults_match_available_providers():
    assert set(AI_PROVIDER_DEFAULTS) == set(AIProvider)
    assert "openbb" not in SOURCE_REGISTRY


@pytest.mark.parametrize("provider", ["anthropic", "gemini", "openai-chatgpt"])
def test_removed_providers_cannot_route_requests(provider):
    with pytest.raises(ValidationError):
        AIConfig(provider=provider, model="test", api_key_env="TEST_KEY")


def test_removed_minimax_protocol_fails_before_sending_credentials(monkeypatch):
    monkeypatch.setenv("TEST_KEY", "offline")
    config = AIConfig(provider="minimax", model="test", api_key_env="TEST_KEY",
                      base_url="https://api.minimax.io/anthropic/")
    with pytest.raises(ValueError, match="OpenAI-compatible"):
        create_ai_client(config)
