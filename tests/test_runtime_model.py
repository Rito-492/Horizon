import asyncio
import json
from pathlib import Path

import httpx
import openai
import pytest

from scripts.check_model import check_model
from src.mcp.horizon_adapter import load_config
from src.storage.manager import ConfigError, StorageManager


CONFIG = Path(__file__).resolve().parents[1] / "data/config.github.json"


@pytest.fixture
def storage(monkeypatch, tmp_path):
    for name in ("AI_PROVIDER", "AI_MODEL", "AI_BASE_URL", "AI_API_KEY_ENV"):
        monkeypatch.delenv(name, raising=False)
    return StorageManager(str(tmp_path), config_path=str(CONFIG))


def test_defaults_preserve_github_config(storage):
    ai = storage.load_config().ai
    assert ai.model == "deepseek-v4-flash"
    assert ai.api_key_env == "DEEPSEEK_API_KEY"
    assert ai.base_url == "https://api.deepseek.com"


def test_no_inherited_endpoint_or_secret(storage, monkeypatch):
    monkeypatch.setenv("AI_PROVIDER", "openai")
    monkeypatch.setenv("AI_MODEL", "another-model")
    config = storage.load_config()
    assert config.ai.api_key_env == "AI_API_KEY"
    assert config.ai.base_url is None
    assert config.ai.languages == ["zh"]


@pytest.mark.parametrize("settings", [
    {"AI_PROVIDER": "openai"},
    {"AI_MODEL": "only-a-model"},
    {"AI_BASE_URL": "https://example.org/v1"},
    {"AI_PROVIDER": "openai", "AI_MODEL": "test", "AI_API_KEY_ENV": "GITHUB_TOKEN"},
    {"AI_PROVIDER": "openai", "AI_MODEL": "test", "AI_API_KEY_ENV": "sk-do-not-print"},
    {"AI_PROVIDER": "openai", "AI_MODEL": "test", "AI_BASE_URL": "https://user:password@example.com"},
    {"AI_PROVIDER": "openai", "AI_MODEL": "test", "AI_BASE_URL": "file:///tmp/config"},
])
def test_reject_unsafe_or_incomplete_override(storage, monkeypatch, settings):
    for key, value in settings.items():
        monkeypatch.setenv(key, value)
    with pytest.raises(ConfigError) as error:
        storage.load_config()
    assert "sk-do-not-print" not in str(error.value)
    assert "password" not in str(error.value)


def test_mimo_uses_openai_transport_and_selected_key(storage, monkeypatch):
    monkeypatch.setenv("AI_PROVIDER", "openai")
    monkeypatch.setenv("AI_MODEL", "mimo-v2.6-flash")
    monkeypatch.setenv("AI_BASE_URL", "https://api.xiaomimimo.com/v1")
    monkeypatch.setenv("AI_API_KEY_ENV", "MIMO_API_KEY")
    monkeypatch.setenv("MIMO_API_KEY", "offline-test-key")
    monkeypatch.setattr("scripts.check_model.load_environment", lambda path: None)
    config = storage.load_config()
    assert load_config(CONFIG) == config
    assert "offline-test-key" not in config.model_dump_json()

    def respond(request):
        assert str(request.url) == "https://api.xiaomimimo.com/v1/chat/completions"
        assert request.headers["authorization"] == "Bearer offline-test-key"
        payload = json.loads(request.content)
        assert payload["model"] == "mimo-v2.6-flash"
        assert payload["response_format"] == {"type": "json_object"}
        return httpx.Response(200, json={
            "choices": [{"message": {"role": "assistant", "content": '{"ok": true}'}}],
        })

    async def exercise():
        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as client:
            monkeypatch.setattr("src.ai.client.AsyncOpenAI",
                                lambda **kw: openai.AsyncOpenAI(http_client=client, **kw))
            await check_model(CONFIG)
    asyncio.run(exercise())


def test_preferences_resolve_next_to_config_without_env_expansion(tmp_path, monkeypatch):
    monkeypatch.setenv("TEST_PRIVATE", "sensitive")
    path = tmp_path / "config.json"
    path.write_text(CONFIG.read_text())
    (tmp_path / "sources.json").write_text('{"rss": []}')
    (tmp_path / "preferences.md").write_text("Read about ${TEST_PRIVATE}")
    assert load_config(path).digest.preferences == "Read about ${TEST_PRIVATE}"
    (tmp_path / "preferences.md").write_text(" ")
    with pytest.raises(ConfigError, match="non-empty"):
        StorageManager(str(tmp_path)).load_config()
