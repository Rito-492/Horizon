"""Check the selected Horizon model with one small JSON request before a manual run."""

import asyncio
import json
import sys
from pathlib import Path

from src.ai.client import create_ai_client
from src.mcp.horizon_adapter import load_config, load_environment


async def check_model(config_path: Path) -> None:
    load_environment(Path.cwd())
    config = load_config(config_path)
    client = create_ai_client(config.ai)
    reply = await client.complete(
        system='Return only a JSON object with a boolean field named "ok".',
        user='Respond with {"ok": true}.',
        max_tokens=1024,
    )
    if json.loads(reply) != {"ok": True}:
        raise ValueError("Unexpected model output")
    print(f"JSON model check passed for {config.ai.provider.value}/{config.ai.model}.")


if __name__ == "__main__":
    try:
        asyncio.run(check_model(Path(sys.argv[1])))
    except Exception as exc:
        # Provider exceptions can contain expanded URLs, secret values or response bodies.
        status = getattr(exc, "status_code", None)
        code = f" HTTP {status}" if status else ""
        sys.exit(f"JSON model check failed ({type(exc).__name__}{code}). Check model settings and quota.")
