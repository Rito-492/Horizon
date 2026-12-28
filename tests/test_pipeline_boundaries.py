"""Regression checks for the shared service and legacy integrations."""

import asyncio
import json
from pathlib import Path
import subprocess
import sys

import pytest

from src.pipeline.configuration import ConfigurationService
from src.pipeline.errors import PipelineError

ROOT = Path(__file__).resolve().parents[1]


def test_legacy_imports_share_the_same_service_and_artifacts(tmp_path):
    from src.mcp.errors import HorizonMcpError
    from src.mcp.run_store import RunStore
    from src.mcp.service import HorizonPipelineService as LegacyService
    from src.pipeline.service import HorizonPipelineService

    assert LegacyService is HorizonPipelineService
    assert HorizonMcpError is PipelineError
    store = RunStore(tmp_path)
    run_id = store.create_run("legacy")
    store.save_items(run_id, "raw", [{"id": "first"}])
    service = HorizonPipelineService(runs_root=tmp_path)
    assert service.get_run_stage(run_id, "raw")["items"] == [{"id": "first"}]


def test_skill_preflight_without_mcp_or_generation_modules(tmp_path):
    # A fresh interpreter prevents other tests' imports from masking dependencies.
    script = """
import runpy
import sys

sys.argv.pop(0)
try:
    runpy.run_path(sys.argv[0], run_name="__main__")
except SystemExit as exc:
    assert exc.code == 0
blocked = ("src.mcp", "mcp", "src.ai", "src.scrapers", "src.services", "src.orchestrator")
unexpected = [name for name in sys.modules if name.startswith(blocked)]
assert not unexpected, unexpected
"""
    runs = tmp_path / "runs"
    result = subprocess.run(
        [sys.executable, "-c", script, str(ROOT / "skills/horizon/scripts/horizon_ops.py"),
         "validate_config", "--runs-root", str(runs), "--params",
         json.dumps({"config_path": "data/config.github.json", "check_env": False})],
        cwd=ROOT, capture_output=True, text=True, check=True,
    )
    assert json.loads(result.stdout)["ok"]
    assert not runs.exists()


@pytest.mark.parametrize("field", ["source", "settings", "order"])
def test_preflight_rejects_unresolved_profiles(tmp_path, field):
    from src.storage.manager import read_config_data
    config = read_config_data(ROOT / "data/config.github.json")
    config["processing"] = {"profile_settings": {}}
    config["digest"]["profile_order"] = []
    if field == "source":
        config["sources"]["rss"][0]["profile"] = "missing"
    elif field == "settings":
        config["processing"]["profile_settings"]["missing"] = {"threshold": 6}
    else:
        config["digest"]["profile_order"].append("missing")
    path = tmp_path / "config.json"
    path.write_text(json.dumps(config))
    with pytest.raises(PipelineError) as exc:
        asyncio.run(ConfigurationService().validate_config(str(ROOT), str(path), check_env=False))
    assert exc.value.code == "HZ_CONFIG_INVALID"
    assert "missing" in exc.value.details["error"]
