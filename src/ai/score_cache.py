"""Short-lived, encrypted snapshots of validated first-pass edition scores."""

import base64
import hashlib
import json
import logging
import os
from pathlib import Path
import time

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from pydantic import BaseModel, ValidationError

from .._file_utils import _atomic_write_text
from ..models import AIConfig, EditionAnalysis

logger = logging.getLogger(__name__)
TTL = 24 * 3600
MAX_ENTRIES = 500
MAX_BYTES = 8 * 1024 * 1024


class _Entry(BaseModel):
    created: int
    result: EditionAnalysis


class ScoreCache:
    """Keep scores separate from all public artifacts and never renew hits."""

    def __init__(self, path: Path, config: AIConfig, secret: str):
        self.path = path
        key = HKDF(algorithm=hashes.SHA256(), length=32, salt=None,
                   info=b"horizon/edition-score-cache/v1").derive(secret.encode())
        self.cipher = Fernet(base64.urlsafe_b64encode(key))
        self.namespace = config.model_dump_json()
        self.entries: dict[str, _Entry] = {}
        self.hits = 0
        self.misses = 0
        self.writes = 0
        self._restore()

    @classmethod
    def from_env(cls, config: AIConfig):
        path = os.getenv("HORIZON_SCORE_CACHE")
        # Provider chains and implicit endpoints can route requests to different models.
        if not path or config.provider_chain or not config.base_url or config.azure_endpoint_env:
            return None
        secret = os.getenv(config.api_key_env)
        return cls(Path(path), config, secret) if secret else None

    def fingerprint(self, profile: str, system: str, user: str) -> str:
        payload = json.dumps([self.namespace, profile, system, user], ensure_ascii=False)
        return hashlib.sha256(payload.encode()).hexdigest()

    def get(self, key: str) -> EditionAnalysis | None:
        entry = self.entries.get(key)
        if entry and 0 <= time.time() - entry.created < TTL:
            self.hits += 1
            return entry.result.model_copy(deep=True)
        self.misses += 1
        return None

    def put(self, key: str, result: EditionAnalysis) -> None:
        if result.score is None or not result.section or not result.reading:
            return
        self.entries[key] = _Entry(created=int(time.time()), result=result.model_copy(deep=True))
        self.writes += 1

    def _restore(self) -> None:
        try:
            with self.path.open("rb") as stream:
                data = stream.read(MAX_BYTES + 1)
            if len(data) > MAX_BYTES:
                raise ValueError("oversized cache")
            payload = json.loads(self.cipher.decrypt(data, ttl=TTL))
            if not isinstance(payload, dict) or len(payload) > MAX_ENTRIES:
                raise ValueError("invalid cache")
            now = time.time()
            for key, raw in payload.items():
                # Earlier prompts cached ten-point floats. Never interpret
                # those entries as integer edition scores.
                try:
                    entry = _Entry.model_validate(raw)
                except ValidationError:
                    continue
                score = entry.result
                if (0 <= now - entry.created < TTL and score.score is not None
                        and score.section and score.reading):
                    self.entries[key] = entry
        except FileNotFoundError:
            pass
        except (OSError, InvalidToken, ValueError, RecursionError):
            logger.warning("Score cache unavailable or expired; scoring normally.")

    def save(self) -> None:
        if not self.writes:
            return
        try:
            recent = sorted(self.entries.items(), key=lambda pair: pair[1].created)[-MAX_ENTRIES:]
            payload = {key: entry.model_dump() for key, entry in recent}
            token = self.cipher.encrypt(json.dumps(payload, ensure_ascii=False).encode())
            if len(token) > MAX_BYTES:
                raise ValueError("oversized cache")
            self.path.parent.mkdir(parents=True, exist_ok=True)
            _atomic_write_text(self.path, token.decode("ascii"))
        except (OSError, ValueError):
            logger.warning("Could not save score cache; continuing without it.")
