"""Read a private JSON selection sheet from stdin. Emit a plan, never clone."""
from datetime import datetime, timezone, timedelta
import json
import re
import sys


def utc(value):
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("timestamps need a timezone")
    return stamp.astimezone(timezone.utc)


def plan(sheet):
    cutoff = utc(sheet["as_of"]) - timedelta(hours=sheet["hours"])
    if sheet["hours"] < 0:
        raise ValueError("negative window")
    seen = set()
    for row in sheet["repositories"]:
        name, group = row["full_name"], row["group"]
        if not re.fullmatch(r"[\w-]+/[\w.-]+", name) or name.split("/")[1] in (".", ".."):
            raise ValueError("invalid owner/name")
        key = name.split("/")[1].casefold()
        if key in seen:
            raise ValueError("resolve duplicate names before planning")
        seen.add(key)
        selected = sheet["selected"].get(group, [])
        if not isinstance(selected, list):
            raise ValueError("selection must list full names")
        if name in sheet.get("exclude", []) or name not in selected:
            continue
        if row.get("website") is not False or group == "Websites":
            if row.get("website") is not True or name not in sheet["sites"]:
                continue
        if name not in sheet.get("age_exempt", []):
            if not row.get("pushed_at") or utc(row["pushed_at"]) < cutoff:
                continue
        yield name


if __name__ == "__main__":
    print(json.dumps(list(plan(json.load(sys.stdin))), indent=2))
