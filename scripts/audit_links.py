#!/usr/bin/env python3
"""Polite, SSRF-safe live link auditor for data/sources/sources.json (separate from offline tests)."""
from __future__ import annotations

import argparse
import ipaddress
import json
import socket
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.validate import ValidationError, validate_safe_url

USER_AGENT = "AwesomeSingularityLinkAuditor/1.0 (+https://github.com/harvatechs/awesome-singularity)"


def check_public_resolution(url: str) -> None:
    """Resolve hostname and block any private, loopback, or link-local IP addresses."""
    validate_safe_url(url)
    host = urlsplit(url).hostname
    assert host is not None
    for family, _, _, _, sockaddr in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM):
        ip = ipaddress.ip_address(sockaddr[0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            raise ValidationError(f"Blocked non-public resolved IP {ip} for {url}")


def probe_url(url: str, timeout: float = 15.0) -> dict[str, object]:
    check_public_resolution(url)
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": USER_AGENT})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return {"url": url, "status": resp.status, "final_url": resp.geturl(), "ok": 200 <= resp.status < 400}
        except urllib.error.HTTPError as err:
            if err.code == 405 and req.get_method() == "HEAD":
                req = urllib.request.Request(url, method="GET", headers={"User-Agent": USER_AGENT})
                continue
            if err.code in {429, 503} and attempt == 0:
                retry_after = err.headers.get("Retry-After")
                delay = min(int(retry_after), 10) if retry_after and retry_after.isdigit() else 2
                time.sleep(delay)
                continue
            return {"url": url, "status": err.code, "final_url": url, "ok": False, "error": str(err)}
        except Exception as exc:
            return {"url": url, "status": None, "final_url": url, "ok": False, "error": str(exc)}
    return {"url": url, "status": None, "final_url": url, "ok": False, "error": "retries exhausted"}


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit external source URLs politely without deleting evidence.")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--dry-run", action="store_true", help="Validate URL syntax/safety only without network requests.")
    parser.add_argument("--cache", type=Path, default=ROOT / ".cache/link-audit.json")
    args = parser.parse_args()

    sources = json.loads((args.root / "data/sources/sources.json").read_text(encoding="utf-8"))
    if args.dry_run:
        for s in sources:
            validate_safe_url(s["url"], field=s["id"])
        print(f"Dry-run URL safety check passed for {len(sources)} sources.")
        return 0

    results = []
    failures = 0
    for s in sources:
        res = probe_url(s["url"])
        res["id"] = s["id"]
        res["checked_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if not res["ok"]:
            failures += 1
        results.append(res)

    args.cache.parent.mkdir(parents=True, exist_ok=True)
    args.cache.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Audited {len(results)} URLs ({failures} non-2xx/3xx flagged in {args.cache}; no evidence deleted).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
