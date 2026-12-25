#!/usr/bin/env python3
"""One-command validate, generate, and non-writing freshness check for Awesome Singularity."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.generate import run as run_generate
from scripts.validate import ValidationError, load_repository, validate_collection


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and build Awesome Singularity.")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="Validate and verify generated files without writing.")
    args = parser.parse_args()

    try:
        results, problems, sources, queue = load_repository(args.root)
        stats = validate_collection(results, problems, sources, queue)
        print(f"Validation passed: {stats}")
    except ValidationError as exc:
        print(f"VALIDATION FAILED: {exc}", file=sys.stderr)
        return 1

    return run_generate(args.root, check=args.check)


if __name__ == "__main__":
    raise SystemExit(main())
