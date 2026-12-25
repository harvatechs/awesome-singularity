#!/usr/bin/env python3
"""Semantic diff utility comparing two Awesome Singularity catalog JSON exports."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def diff_catalogs(old_rows: list[dict[str, Any]], new_rows: list[dict[str, Any]]) -> dict[str, Any]:
    old_map = {r["id"]: r for r in old_rows}
    new_map = {r["id"]: r for r in new_rows}

    added = sorted(set(new_map) - set(old_map))
    removed = sorted(set(old_map) - set(new_map))
    changed = []

    for rid in sorted(set(old_map) & set(new_map)):
        old_ev = old_map[rid]["evidence"]
        new_ev = new_map[rid]["evidence"]
        diffs = {}
        for k in ("editorial_location", "publication", "scope", "formal_evidence", "independent_assessment", "lifecycle", "editors_pick"):
            if old_ev.get(k) != new_ev.get(k):
                diffs[k] = {"old": old_ev.get(k), "new": new_ev.get(k)}
        if diffs:
            changed.append({"id": rid, "evidence_changes": diffs})

    return {"added": added, "removed": removed, "changed": changed}


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare two catalog.json exports semantically.")
    parser.add_argument("old_json", type=Path)
    parser.add_argument("new_json", type=Path)
    args = parser.parse_args()
    old_rows = json.loads(args.old_json.read_text(encoding="utf-8"))
    new_rows = json.loads(args.new_json.read_text(encoding="utf-8"))
    print(json.dumps(diff_catalogs(old_rows, new_rows), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
