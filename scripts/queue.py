#!/usr/bin/env python3
"""Validate and render the research queue without network access (adapted from starter kit)."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def render(rows: list[dict]) -> str:
    if not isinstance(rows, list):
        raise ValueError("Expected an array")
    ids, urls = set(), set()
    lines = [
        "# Awesome Singularity — Research Queue",
        "",
        "What has AI helped us discover, and how do we know?",
        "",
        f"{len(rows)} leads awaiting review. These do not count as discoveries.",
        "",
    ]
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Expected object row")
        required = {"id", "url", "title", "status", "next"}
        allowed = required | {"checked_date", "blocker", "related_result_id", "source_ids"}
        if not required.issubset(set(row)) or not set(row).issubset(allowed):
            raise ValueError("Unexpected fields")
        for field in required:
            v = row[field]
            if not isinstance(v, str) or not v.strip() or not v.isprintable():
                raise ValueError(f"Expected nonempty single-line text for {field}")
        key, url = row["id"], row["url"]
        if row["status"] != "queue" or not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", key):
            raise ValueError("Invalid ID or attempted promotion")
        if not re.fullmatch(r"https://[a-zA-Z0-9.-]+/[a-zA-Z0-9._~/%-]+", url):
            raise ValueError("Expected a simple HTTPS source URL")
        parts = urlsplit(url)
        canonical = (parts.hostname, parts.path.rstrip("/").removesuffix(".git"))
        if key in ids:
            raise ValueError("Duplicate lead ID")
        ids.add(key)
        urls.add(canonical)
        if any(c in row["title"] + row["next"] for c in "[]<>*" + chr(92) + chr(96)):
            raise ValueError("Use plain text")
        lines.append(f'- [{row["title"]}]({url}) — {row["next"]}')
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate data/queue/leads.json offline.")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    rows = json.loads((args.root / "data/queue/leads.json").read_text(encoding="utf-8"))
    render(rows)
    print(f"Queue check passed ({len(rows)} leads in review queue).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
