"""Decide whether a serialized Pages run needs to call the model."""
import json
import os
from datetime import datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

# GitHub supplies the original UTC cron string even when the job starts late.
SCHEDULES = {
    "36 22 * * *": ("am", time(6, 36), "primary"),
    "6 23 * * *": ("am", time(7, 6), "retry"),
    "36 23 * * *": ("am", time(7, 36), "audit"),
    "36 10 * * *": ("pm", time(18, 36), "primary"),
    "6 11 * * *": ("pm", time(19, 6), "retry"),
    "36 11 * * *": ("pm", time(19, 36), "audit"),
}


def complete(root: Path, day: str, slot: str) -> bool:
    index = root / "index.json"
    if not index.exists():
        if root.exists() and any(root.rglob("*.json")):
            raise ValueError("Archive index missing")
        return False
    data = json.loads(index.read_text())
    if data["schema_version"] != 1 or not isinstance(data["entries"], list):
        raise ValueError("Invalid digest index")
    expected = f"{day[:4]}/{day[5:7]}/{day}-{slot}.zh.json"
    matches = [entry for entry in data["entries"]
               if entry["date"] == day and entry.get("edition") == slot and entry["language"] == "zh"]
    if not matches:
        if (root / expected).exists():
            raise ValueError(f"Unindexed digest: {expected}")
        return False
    if len(matches) != 1 or matches[0]["path"] != expected:
        raise ValueError(f"Invalid index entry for {day} {slot}")
    digest = json.loads((root / expected).read_text())
    if (digest["schema_version"] != 1 or digest["date"] != day
            or digest["edition"] != slot or digest["language"] != "zh"
            or not isinstance(digest["items"], list)
            or digest["selected"] != len(digest["items"])):
        raise ValueError(f"Invalid digest: {expected}")
    ids = {item["id"] for item in digest["items"]}
    if len(ids) != digest["selected"] or not all(isinstance(i, str) and i for i in ids):
        raise ValueError(f"Invalid news IDs: {expected}")
    return True


def plan(root, now, cron, force=False):
    day = now.date().isoformat()
    if cron:
        slot, start, mode = SCHEDULES[cron]
        if now.time() < start or (slot == "am" and now.time() >= time(18, 36)):
            print(f"Skipping expired schedule {cron} at {now.isoformat()}")
            return None
    else:
        slot = "am" if now.time() < time(18, 36) else "pm"
        mode = "manual"
    print(f"{mode} check for {day} {slot}")
    if not cron and force:
        return slot
    if complete(root, day, slot):
        print("Chinese edition already archived. Skipping generation.")
        return None
    if mode == "audit":
        raise ValueError(f"Missing Chinese edition after recovery window: {day} {slot}")
    return slot


if __name__ == "__main__":
    root = Path("data/digests")
    if os.getenv("VERIFY_DAY"):
        day, slot = os.environ["VERIFY_DAY"], os.environ["HORIZON_EDITION"]
        if not complete(root, day, slot):
            raise SystemExit(f"::error::Generation did not produce the Chinese digest for {day} {slot}")
    else:
        now = datetime.now(ZoneInfo("Asia/Shanghai"))
        cron = os.environ["CRON"]
        if os.environ["GITHUB_EVENT_NAME"] == "schedule" and not cron:
            raise SystemExit("Missing trigger schedule")
        slot = plan(root, now, cron, os.environ["FORCE"] == "true")
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            print("skip=" + str(slot is None).lower(), file=output)
            print(f"slot={slot or ''}", file=output)
            print(f"day={now.date().isoformat()}", file=output)
