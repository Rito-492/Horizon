import json
from datetime import datetime

import pytest
from scripts.edition_guard import SCHEDULES, complete, plan

DAY = "2026-12-16"


def write(root, lang, ids=()):
    path = f"2026/12/{DAY}-am.{lang}.json"
    entry = dict(date=DAY, language=lang, edition="am", path=path)
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(dict(entry, schema_version=1, selected=len(ids),
                                    items=[{"id": i} for i in ids])))
    index = root / "index.json"
    data = json.loads(index.read_text()) if index.exists() else {"schema_version": 1, "entries": []}
    data["entries"].append(entry)
    index.write_text(json.dumps(data))


@pytest.mark.parametrize("cron", SCHEDULES)
def test_missing(tmp_path, cron):
    slot, start, mode = SCHEDULES[cron]
    now = datetime.combine(datetime.fromisoformat(DAY).date(), start)
    if mode == "audit":
        with pytest.raises(ValueError, match="Missing Chinese"):
            plan(tmp_path, now, cron)
    else:
        assert plan(tmp_path, now, cron) == slot


@pytest.mark.parametrize("ids", [[], ["a", "b"]])
def test_duplicate_and_force(tmp_path, ids):
    now = datetime.fromisoformat(DAY + "T10:00")
    assert plan(tmp_path, now, "6 23 * * *") == "am"
    write(tmp_path, "zh", ids)
    for cron in ("36 22 * * *", "6 23 * * *", "36 23 * * *", ""):
        assert plan(tmp_path, now, cron) is None
    assert plan(tmp_path, now, "", force=True) == "am"
    assert plan(tmp_path, now, "6 23 * * *", force=True) is None
    assert plan(tmp_path, now.replace(hour=19), "") == "pm"


def test_expired(tmp_path):
    assert plan(tmp_path, datetime.fromisoformat(DAY + "T18:36"), "6 23 * * *") is None
    assert plan(tmp_path, datetime.fromisoformat(DAY + "T00:01"), "36 10 * * *") is None


def test_invalid_archive(tmp_path):
    write(tmp_path, "en", ["a"])
    assert not complete(tmp_path, DAY, "am")
    write(tmp_path, "zh", ["b", "b"])
    with pytest.raises(ValueError, match="Invalid news IDs"):
        complete(tmp_path, DAY, "am")
    (tmp_path / "index.json").write_text("invalid")
    with pytest.raises(ValueError):
        complete(tmp_path, DAY, "am")
