#!/usr/bin/env python3
"""Offline validator for harvatechs/awesome-singularity structured data and rules."""
from __future__ import annotations

import argparse
import calendar
import ipaddress
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^([0-9]{4})(?:-([0-9]{2})(?:-([0-9]{2}))?)?$")
FULL_DATE_RE = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$")

RESULT_KINDS = {
    "new-theorem", "new-proof", "counterexample", "bound", "construction",
    "conjecture", "formalization", "computational-observation", "algorithm",
    "scientific-prediction", "experimental-discovery", "system-benchmark", "bulk-catalog"
}
DOMAINS = {"mathematics", "algorithms", "science", "systems"}
EDITORIAL_LOCATIONS = {"queue", "catalog", "archive", "reference"}
PUBLICATION_STATES = {"announcement", "manuscript", "preprint", "accepted", "published", "unknown"}
SCOPE_STATES = {"full", "partial", "special-case", "conditional", "context", "unknown"}
FORMAL_STATES = {
    "unknown", "none-reported", "artifact-linked",
    "author-checked", "independently-replayed", "not-applicable"
}
ASSESSMENT_STATES = {"unassessed", "supportive", "mixed", "challenged", "refuted"}
LIFECYCLE_STATES = {"current", "corrected", "superseded", "withdrawn"}
RELATIONSHIPS = {"supports", "challenges", "context"}
SOURCE_TYPES = {
    "journal-paper", "preprint", "manuscript", "repository", "formal-artifact",
    "authority-page", "announcement", "critique", "database", "secondary-summary"
}
INDEPENDENCE_VALUES = {
    "primary-originator", "independent-authority", "independent-scrutiny", "secondary-index"
}
ACCESS_STATUSES = {"accessible", "snippet-verified", "restricted", "unavailable"}
PROBLEM_PROGRAMS = {"millennium-prize", "erdos-problems", "open-problem"}
PROBLEM_STATUSES = {"unsolved", "active", "solved", "unknown"}
PRIZE_STATUSES = {"unclaimed", "awarded-accepted", "awarded-declined", "not-applicable", "unknown"}

REQUIRED_RESULT_KEYS = {
    "id", "slug", "title", "kind", "domain", "subjects", "plain_summary",
    "technical_statement", "significance", "prior_baseline", "novelty",
    "limitations", "problem_ids", "related_results", "provenance_family",
    "aliases", "people", "affiliations", "system_name", "system_version",
    "ai_roles", "human_roles", "dates", "evidence", "assertions", "caveats",
    "history"
}
REQUIRED_SOURCE_KEYS = {
    "id", "title", "author_or_org", "url", "type", "checked_date",
    "locator", "independence", "access_status"
}
OPTIONAL_SOURCE_KEYS = {"doi", "arxiv_id", "version_or_commit", "published_date", "notes"}
REQUIRED_PROBLEM_KEYS = {
    "id", "title", "program", "official_url", "describers", "official_status",
    "official_status_wording", "prize_status", "prize_award_note",
    "authority_checked_date", "official_statement_summary",
    "ai_contribution_summary", "linked_results", "linked_queue_ids",
    "source_ids", "history"
}
REQUIRED_QUEUE_KEYS = {"id", "title", "url", "status", "checked_date", "blocker", "next"}
OPTIONAL_QUEUE_KEYS = {"related_result_id", "source_ids"}


class ValidationError(ValueError):
    """Raised when repository data violates schema or editorial integrity rules."""


def validate_date(value: str | None, *, require_full: bool = False, field: str = "date") -> None:
    if value is None:
        if require_full:
            raise ValidationError(f"{field}: required full date is null")
        return
    if not isinstance(value, str):
        raise ValidationError(f"{field}: expected string date, got {type(value).__name__}")
    pattern = FULL_DATE_RE if require_full else DATE_RE
    m = pattern.fullmatch(value)
    if not m:
        raise ValidationError(f"{field}: invalid date format '{value}'")
    year = int(m.group(1))
    if year < 1900 or year > 2100:
        raise ValidationError(f"{field}: year out of valid range in '{value}'")
    if m.group(2) is not None:
        month = int(m.group(2))
        if month < 1 or month > 12:
            raise ValidationError(f"{field}: invalid month in '{value}'")
        if m.group(3) is not None:
            day = int(m.group(3))
            max_day = calendar.monthrange(year, month)[1]
            if day < 1 or day > max_day:
                raise ValidationError(f"{field}: invalid day in '{value}'")


def validate_safe_url(url: Any, field: str = "url") -> None:
    if not isinstance(url, str) or not url.strip():
        raise ValidationError(f"{field}: URL must be a non-empty string")
    if any(ch.isspace() for ch in url):
        raise ValidationError(f"{field}: URL contains whitespace: '{url}'")
    parts = urlsplit(url)
    if parts.scheme != "https":
        raise ValidationError(f"{field}: only https:// URLs are allowed (got '{url}')")
    host = (parts.hostname or "").lower()
    if not host or "." not in host:
        raise ValidationError(f"{field}: invalid hostname in '{url}'")
    if host in {"localhost", "localhost.localdomain"} or host.endswith(".local") or host.endswith(".internal"):
        raise ValidationError(f"{field}: private/local hostname blocked: '{url}'")
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        ip = None
    if ip is not None and (ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast):
        raise ValidationError(f"{field}: private/non-global IP blocked: '{url}'")


def validate_nonempty_str(val: Any, field: str) -> None:
    if not isinstance(val, str) or not val.strip():
        raise ValidationError(f"{field}: expected non-empty string")


def validate_sources(sources: Any) -> dict[str, dict[str, Any]]:
    if not isinstance(sources, list):
        raise ValidationError("sources.json must be a JSON array")
    by_id: dict[str, dict[str, Any]] = {}
    for idx, src in enumerate(sources):
        ctx = f"sources[{idx}]"
        if not isinstance(src, dict):
            raise ValidationError(f"{ctx}: expected object")
        keys = set(src.keys())
        missing = REQUIRED_SOURCE_KEYS - keys
        extra = keys - (REQUIRED_SOURCE_KEYS | OPTIONAL_SOURCE_KEYS)
        if missing:
            raise ValidationError(f"{ctx}: missing keys {sorted(missing)}")
        if extra:
            raise ValidationError(f"{ctx}: unexpected keys {sorted(extra)}")
        sid = src["id"]
        if not isinstance(sid, str) or not SLUG_RE.fullmatch(sid):
            raise ValidationError(f"{ctx}: invalid source id '{sid}'")
        if sid in by_id:
            raise ValidationError(f"Duplicate source id '{sid}'")
        validate_nonempty_str(src["title"], f"{sid}.title")
        validate_nonempty_str(src["author_or_org"], f"{sid}.author_or_org")
        validate_safe_url(src["url"], f"{sid}.url")
        if src["type"] not in SOURCE_TYPES:
            raise ValidationError(f"{sid}.type: invalid value '{src['type']}'")
        if src["independence"] not in INDEPENDENCE_VALUES:
            raise ValidationError(f"{sid}.independence: invalid value '{src['independence']}'")
        if src["access_status"] not in ACCESS_STATUSES:
            raise ValidationError(f"{sid}.access_status: invalid value '{src['access_status']}'")
        validate_date(src["checked_date"], require_full=True, field=f"{sid}.checked_date")
        if src.get("published_date") is not None:
            validate_date(src["published_date"], require_full=False, field=f"{sid}.published_date")
        validate_nonempty_str(src["locator"], f"{sid}.locator")
        by_id[sid] = src
    return by_id


def validate_queue(queue: Any, sources_by_id: dict[str, dict[str, Any]], result_ids: set[str]) -> dict[str, dict[str, Any]]:
    if not isinstance(queue, list):
        raise ValidationError("leads.json must be a JSON array")
    by_id: dict[str, dict[str, Any]] = {}
    for idx, item in enumerate(queue):
        ctx = f"queue[{idx}]"
        if not isinstance(item, dict):
            raise ValidationError(f"{ctx}: expected object")
        keys = set(item.keys())
        missing = REQUIRED_QUEUE_KEYS - keys
        extra = keys - (REQUIRED_QUEUE_KEYS | OPTIONAL_QUEUE_KEYS)
        if missing:
            raise ValidationError(f"{ctx}: missing keys {sorted(missing)}")
        if extra:
            raise ValidationError(f"{ctx}: unexpected keys {sorted(extra)}")
        qid = item["id"]
        if not isinstance(qid, str) or not SLUG_RE.fullmatch(qid):
            raise ValidationError(f"{ctx}: invalid queue id '{qid}'")
        if qid in by_id:
            raise ValidationError(f"Duplicate queue id '{qid}'")
        if item["status"] != "queue":
            raise ValidationError(f"{qid}.status: queue items must remain 'queue' (got '{item['status']}')")
        validate_nonempty_str(item["title"], f"{qid}.title")
        validate_safe_url(item["url"], f"{qid}.url")
        validate_date(item["checked_date"], require_full=True, field=f"{qid}.checked_date")
        validate_nonempty_str(item["blocker"], f"{qid}.blocker")
        validate_nonempty_str(item["next"], f"{qid}.next")
        rel = item.get("related_result_id")
        if rel is not None and rel not in result_ids:
            raise ValidationError(f"{qid}.related_result_id: unknown result '{rel}'")
        for sid in item.get("source_ids", []):
            if sid not in sources_by_id:
                raise ValidationError(f"{qid}.source_ids: unknown source '{sid}'")
        by_id[qid] = item
    return by_id


def validate_result(
    rec: Any,
    sources_by_id: dict[str, dict[str, Any]],
    *,
    expected_stem: str | None = None,
) -> None:
    if not isinstance(rec, dict):
        raise ValidationError("Result record must be a JSON object")
    keys = set(rec.keys())
    missing = REQUIRED_RESULT_KEYS - keys
    extra = keys - REQUIRED_RESULT_KEYS
    if missing:
        raise ValidationError(f"Result missing required keys: {sorted(missing)}")
    if extra:
        raise ValidationError(f"Result has unexpected keys: {sorted(extra)}")
    rid = rec["id"]
    if not isinstance(rid, str) or not SLUG_RE.fullmatch(rid):
        raise ValidationError(f"Invalid result id '{rid}'")
    if rec["slug"] != rid:
        raise ValidationError(f"{rid}: slug '{rec['slug']}' must match id '{rid}'")
    if expected_stem is not None and expected_stem != rid:
        raise ValidationError(f"{rid}: filename stem '{expected_stem}' must match id '{rid}'")

    for f in ("title", "plain_summary", "technical_statement", "significance",
              "prior_baseline", "novelty", "limitations", "system_name", "system_version"):
        validate_nonempty_str(rec[f], f"{rid}.{f}")

    if rec["kind"] not in RESULT_KINDS:
        raise ValidationError(f"{rid}.kind: invalid value '{rec['kind']}'")
    if rec["domain"] not in DOMAINS:
        raise ValidationError(f"{rid}.domain: invalid value '{rec['domain']}'")

    for list_field in ("subjects", "people", "affiliations", "ai_roles", "human_roles"):
        val = rec[list_field]
        if not isinstance(val, list) or not val or not all(isinstance(x, str) and x.strip() for x in val):
            raise ValidationError(f"{rid}.{list_field}: must be a non-empty list of strings")

    for opt_list in ("problem_ids", "related_results", "aliases", "caveats"):
        val = rec[opt_list]
        if not isinstance(val, list) or not all(isinstance(x, str) and x.strip() for x in val):
            raise ValidationError(f"{rid}.{opt_list}: must be a list of non-empty strings")

    dates = rec["dates"]
    if not isinstance(dates, dict) or set(dates.keys()) != {"first_disclosure", "publication", "last_revised", "last_checked"}:
        raise ValidationError(f"{rid}.dates: unexpected keys")
    validate_date(dates["first_disclosure"], require_full=False, field=f"{rid}.dates.first_disclosure")
    validate_date(dates["publication"], require_full=False, field=f"{rid}.dates.publication")
    validate_date(dates["last_revised"], require_full=False, field=f"{rid}.dates.last_revised")
    validate_date(dates["last_checked"], require_full=True, field=f"{rid}.dates.last_checked")

    ev = rec["evidence"]
    allowed_ev = {
        "editorial_location", "publication", "scope", "formal_evidence",
        "independent_assessment", "lifecycle", "editors_pick",
        "editors_pick_note", "formal_replay"
    }
    req_ev = {
        "editorial_location", "publication", "scope", "formal_evidence",
        "independent_assessment", "lifecycle", "editors_pick"
    }
    if not isinstance(ev, dict) or (req_ev - set(ev.keys())) or (set(ev.keys()) - allowed_ev):
        raise ValidationError(f"{rid}.evidence: invalid keys")
    if ev["editorial_location"] not in EDITORIAL_LOCATIONS:
        raise ValidationError(f"{rid}.evidence.editorial_location: invalid '{ev['editorial_location']}'")
    if ev["publication"] not in PUBLICATION_STATES:
        raise ValidationError(f"{rid}.evidence.publication: invalid '{ev['publication']}'")
    if ev["scope"] not in SCOPE_STATES:
        raise ValidationError(f"{rid}.evidence.scope: invalid '{ev['scope']}'")
    if ev["formal_evidence"] not in FORMAL_STATES:
        raise ValidationError(f"{rid}.evidence.formal_evidence: invalid '{ev['formal_evidence']}'")
    if ev["independent_assessment"] not in ASSESSMENT_STATES:
        raise ValidationError(f"{rid}.evidence.independent_assessment: invalid '{ev['independent_assessment']}'")
    if ev["lifecycle"] not in LIFECYCLE_STATES:
        raise ValidationError(f"{rid}.evidence.lifecycle: invalid '{ev['lifecycle']}'")
    if not isinstance(ev["editors_pick"], bool):
        raise ValidationError(f"{rid}.evidence.editors_pick: must be boolean")

    # Editorial guardrail: withdrawn, challenged, refuted, or non-catalog records cannot be Editor's Picks
    if ev["editors_pick"]:
        if ev["editorial_location"] != "catalog":
            raise ValidationError(f"{rid}: editors_pick requires editorial_location == 'catalog'")
        if ev["lifecycle"] == "withdrawn":
            raise ValidationError(f"{rid}: withdrawn record cannot be an editors_pick")
        if ev["independent_assessment"] in {"challenged", "refuted"}:
            raise ValidationError(f"{rid}: challenged or refuted record cannot be an editors_pick")
        validate_nonempty_str(ev.get("editors_pick_note"), f"{rid}.evidence.editors_pick_note")

    # Editorial guardrail: independently-replayed requires replay metadata & exit_code == 0
    if ev["formal_evidence"] == "independently-replayed":
        replay = ev.get("formal_replay")
        if not isinstance(replay, dict):
            raise ValidationError(
                f"{rid}: formal_evidence='independently-replayed' requires formal_replay metadata (never convert a bare artifact link into replay)"
            )
        validate_nonempty_str(replay.get("scope_note"), f"{rid}.formal_replay.scope_note")
        validate_date(replay.get("checked_date"), require_full=True, field=f"{rid}.formal_replay.checked_date")
        if replay.get("exit_code") != 0:
            raise ValidationError(f"{rid}: independently-replayed requires exit_code == 0")

    # Assertions & citations
    assertions = rec["assertions"]
    if not isinstance(assertions, list) or not assertions:
        raise ValidationError(f"{rid}.assertions: at least one cited assertion is required")
    for idx, a in enumerate(assertions):
        if not isinstance(a, dict) or set(a.keys()) != {"claim", "source_ids", "relationship"}:
            raise ValidationError(f"{rid}.assertions[{idx}]: invalid keys")
        validate_nonempty_str(a["claim"], f"{rid}.assertions[{idx}].claim")
        if a["relationship"] not in RELATIONSHIPS:
            raise ValidationError(f"{rid}.assertions[{idx}].relationship: invalid")
        sids = a["source_ids"]
        if not isinstance(sids, list) or not sids:
            raise ValidationError(f"{rid}.assertions[{idx}].source_ids: must cite at least one source")
        for sid in sids:
            if sid not in sources_by_id:
                raise ValidationError(f"{rid}.assertions[{idx}]: unknown source_id '{sid}'")

    # Append-only history
    history = rec["history"]
    if not isinstance(history, list) or not history:
        raise ValidationError(f"{rid}.history: must contain at least one dated entry")
    for idx, h in enumerate(history):
        if not isinstance(h, dict) or set(h.keys()) != {"date", "field", "old_value", "new_value", "source_ids", "reason"}:
            raise ValidationError(f"{rid}.history[{idx}]: invalid keys")
        validate_date(h["date"], require_full=False, field=f"{rid}.history[{idx}].date")
        validate_nonempty_str(h["field"], f"{rid}.history[{idx}].field")
        validate_nonempty_str(h["new_value"], f"{rid}.history[{idx}].new_value")
        validate_nonempty_str(h["reason"], f"{rid}.history[{idx}].reason")
        for sid in h["source_ids"]:
            if sid not in sources_by_id:
                raise ValidationError(f"{rid}.history[{idx}]: unknown source_id '{sid}'")


def validate_problem(
    prob: Any,
    sources_by_id: dict[str, dict[str, Any]],
    result_ids: set[str],
    queue_ids: set[str],
    *,
    expected_stem: str | None = None,
) -> None:
    if not isinstance(prob, dict):
        raise ValidationError("Problem record must be a JSON object")
    keys = set(prob.keys())
    if keys != REQUIRED_PROBLEM_KEYS:
        raise ValidationError(f"Problem keys mismatch: missing={sorted(REQUIRED_PROBLEM_KEYS - keys)} extra={sorted(keys - REQUIRED_PROBLEM_KEYS)}")
    pid = prob["id"]
    if not isinstance(pid, str) or not SLUG_RE.fullmatch(pid):
        raise ValidationError(f"Invalid problem id '{pid}'")
    if expected_stem is not None and expected_stem != pid:
        raise ValidationError(f"{pid}: filename stem '{expected_stem}' must match id")
    validate_nonempty_str(prob["title"], f"{pid}.title")
    if prob["program"] not in PROBLEM_PROGRAMS:
        raise ValidationError(f"{pid}.program: invalid '{prob['program']}'")
    validate_safe_url(prob["official_url"], f"{pid}.official_url")
    if prob["official_status"] not in PROBLEM_STATUSES:
        raise ValidationError(f"{pid}.official_status: invalid '{prob['official_status']}'")
    if prob["prize_status"] not in PRIZE_STATUSES:
        raise ValidationError(f"{pid}.prize_status: invalid '{prob['prize_status']}'")
    validate_date(prob["authority_checked_date"], require_full=True, field=f"{pid}.authority_checked_date")
    for sid in prob["source_ids"]:
        if sid not in sources_by_id:
            raise ValidationError(f"{pid}.source_ids: unknown source '{sid}'")
    for rid in prob["linked_results"]:
        if rid not in result_ids:
            raise ValidationError(f"{pid}.linked_results: unknown result '{rid}'")
    for qid in prob["linked_queue_ids"]:
        if qid not in queue_ids:
            raise ValidationError(f"{pid}.linked_queue_ids: unknown queue id '{qid}'")

    # Editorial guardrail: prevent fabricated prize promotion or solved status without an independent-authority source
    if prob["official_status"] == "solved" or prob["prize_status"] in {"awarded-accepted", "awarded-declined"}:
        has_authority = any(
            sources_by_id[sid]["independence"] == "independent-authority"
            for sid in prob["source_ids"]
        )
        if not has_authority:
            raise ValidationError(
                f"{pid}: solved or prize-awarded status requires an independent-authority source"
            )
        if prob["program"] == "millennium-prize" and pid != "millennium-poincare":
            # Guard against accidental/fabricated prize promotion on open Millennium problems
            # without an explicit dated history entry citing an independent-authority prize decision
            has_prize_history = any(
                "awarded" in h["note"].lower() and any(
                    sources_by_id[sid]["independence"] == "independent-authority"
                    for sid in h["source_ids"]
                )
                for h in prob["history"]
            )
            if not has_prize_history:
                raise ValidationError(
                    f"{pid}: Millennium Prize promotion requires an explicit dated authority decision in history"
                )


def validate_collection(
    results: list[dict[str, Any]],
    problems: list[dict[str, Any]],
    sources: list[dict[str, Any]],
    queue: list[dict[str, Any]],
) -> dict[str, Any]:
    sources_by_id = validate_sources(sources)

    result_ids: set[str] = set()
    seen_titles: dict[str, str] = {}
    seen_aliases: dict[str, str] = {}

    for r in results:
        validate_result(r, sources_by_id)
        rid = r["id"]
        if rid in result_ids:
            raise ValidationError(f"Duplicate result id '{rid}'")
        result_ids.add(rid)

        norm_title = re.sub(r"\s+", " ", r["title"].strip().lower())
        if norm_title in seen_titles:
            raise ValidationError(f"Duplicate result title '{r['title']}' ({seen_titles[norm_title]} vs {rid})")
        seen_titles[norm_title] = rid

        for alias in r["aliases"]:
            norm_alias = re.sub(r"\s+", " ", alias.strip().lower())
            if norm_alias in seen_aliases:
                raise ValidationError(f"Alias collision '{alias}' ({seen_aliases[norm_alias]} vs {rid})")
            seen_aliases[norm_alias] = rid

    for r in results:
        for rel in r["related_results"]:
            if rel not in result_ids:
                raise ValidationError(f"{r['id']}.related_results: unknown result '{rel}'")

    queue_by_id = validate_queue(queue, sources_by_id, result_ids)
    queue_ids = set(queue_by_id.keys())

    problem_ids: set[str] = set()
    millennium_ids: set[str] = set()
    for p in problems:
        validate_problem(p, sources_by_id, result_ids, queue_ids)
        pid = p["id"]
        if pid in problem_ids:
            raise ValidationError(f"Duplicate problem id '{pid}'")
        problem_ids.add(pid)
        if p["program"] == "millennium-prize":
            millennium_ids.add(pid)

    expected_seven = {
        "millennium-bsd", "millennium-hodge", "millennium-navier-stokes",
        "millennium-p-vs-np", "millennium-poincare", "millennium-riemann",
        "millennium-yang-mills"
    }
    if problems and millennium_ids != expected_seven:
        raise ValidationError(f"Millennium tracker must include all 7 problems; missing={sorted(expected_seven - millennium_ids)}")

    return {
        "sources": len(sources_by_id),
        "problems": len(problem_ids),
        "queue": len(queue_ids),
        "results_total": len(result_ids),
        "catalog": sum(1 for r in results if r["evidence"]["editorial_location"] == "catalog"),
        "archive": sum(1 for r in results if r["evidence"]["editorial_location"] == "archive"),
        "reference": sum(1 for r in results if r["evidence"]["editorial_location"] == "reference"),
        "queue_detail": sum(1 for r in results if r["evidence"]["editorial_location"] == "queue"),
    }


def load_repository(root: Path = ROOT) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    sources = json.loads((root / "data/sources/sources.json").read_text(encoding="utf-8"))
    queue = json.loads((root / "data/queue/leads.json").read_text(encoding="utf-8"))
    results = []
    for path in sorted((root / "data/results").glob("*.json")):
        rec = json.loads(path.read_text(encoding="utf-8"))
        if rec.get("id") != path.stem:
            raise ValidationError(f"{path.name}: filename stem must match id '{rec.get('id')}'")
        results.append(rec)
    problems = []
    for path in sorted((root / "data/problems").glob("*.json")):
        prob = json.loads(path.read_text(encoding="utf-8"))
        if prob.get("id") != path.stem:
            raise ValidationError(f"{path.name}: filename stem must match id '{prob.get('id')}'")
        problems.append(prob)
    return results, problems, sources, queue


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Awesome Singularity data files.")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        results, problems, sources, queue = load_repository(args.root)
        stats = validate_collection(results, problems, sources, queue)
    except ValidationError as exc:
        print(f"VALIDATION FAILED: {exc}", file=sys.stderr)
        return 1
    print(f"Validation passed: {json.dumps(stats)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
