#!/usr/bin/env python3
"""Deterministic generator for README, collections, permanent detail pages, and exports."""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

from scripts.validate import ROOT, load_repository, validate_collection

FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def md_escape(text: str) -> str:
    """Escape pipe and newline characters for safe Markdown table cells."""
    return text.replace("|", "\\|").replace("\r\n", " ").replace("\n", " ").strip()


def csv_safe(value: Any) -> str:
    """Protect spreadsheet consumers from CSV formula injection."""
    text = "" if value is None else str(value)
    text = text.replace("\r\n", " ").replace("\n", " ")
    if text and text[0] in FORMULA_PREFIXES:
        return "'" + text
    return text


def slug_anchor(text: str) -> str:
    """GitHub-compatible Markdown heading anchor."""
    s = text.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    return s


def date_sort_key(date_str: str | None) -> tuple[int, str]:
    """Sort first_disclosure descending, unknown dates last, without inventing Jan 1."""
    if not date_str:
        return (1, "")
    return (0, date_str)


def sort_results(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Sort by first_disclosure descending, stable id ascending for ties, unknown last."""
    known = [r for r in results if r["dates"]["first_disclosure"]]
    unknown = [r for r in results if not r["dates"]["first_disclosure"]]
    # Sort by id ascending first, then stable sort by date descending
    known.sort(key=lambda r: r["id"])
    known.sort(key=lambda r: r["dates"]["first_disclosure"], reverse=True)
    unknown.sort(key=lambda r: r["id"])
    return known + unknown


def derive_freshness(
    results: list[dict[str, Any]],
    problems: list[dict[str, Any]],
    sources: list[dict[str, Any]],
    queue: list[dict[str, Any]],
) -> str:
    dates = [r["dates"]["last_checked"] for r in results]
    dates += [p["authority_checked_date"] for p in problems]
    dates += [s["checked_date"] for s in sources]
    dates += [q["checked_date"] for q in queue]
    return max(dates) if dates else "unknown"


def evidence_tag(r: dict[str, Any]) -> str:
    ev = r["evidence"]
    return f"`{ev['publication']}` · `{ev['scope']}` · `{ev['formal_evidence']}` · `{ev['independent_assessment']}`"


def compact_evidence(r: dict[str, Any]) -> str:
    ev = r["evidence"]
    formal_map = {
        "independently-replayed": "replayed ✓",
        "author-checked": "author-chk",
        "artifact-linked": "artifact",
        "none-reported": "none",
        "not-applicable": "n/a",
        "unknown": "unknown",
    }
    formal_label = formal_map.get(ev["formal_evidence"], ev["formal_evidence"])
    return f"`{ev['publication']}` · `{ev['scope']}` · `{formal_label}` · `{ev['independent_assessment']}`"


def short_system(system_name: str) -> str:
    clean = re.sub(r"\s*\([^)]*\)", "", system_name).strip()
    return clean if len(clean) <= 32 else clean[:29].rstrip() + "..."


def render_catalog_table(items: list[dict[str, Any]], sources_by_id: dict[str, dict[str, Any]]) -> list[str]:
    lines = [
        "| # | Finding | Subject | Date | Type | AI System | Evidence (`pub · scope · formal · review`) | Source |",
        "| ---: | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for idx, r in enumerate(items, start=1):
        primary_sid = r["assertions"][0]["source_ids"][0]
        src = sources_by_id[primary_sid]
        date_val = r["dates"]["first_disclosure"] or "unknown"
        subject = r["subjects"][0]
        sys_label = short_system(r["system_name"])
        src_kind = src["type"].replace("-paper", "").replace("-artifact", "").replace("-summary", "")
        lines.append(
            f"| {idx} | **[{md_escape(r['title'])}](entries/{r['slug']}.md)** | `{md_escape(subject)}` | `{date_val}` | `{r['kind']}` | {md_escape(sys_label)} | {compact_evidence(r)} | [{md_escape(src_kind)}]({src['url']}) |"
        )
    return lines


def render_entry_page(r: dict[str, Any], sources_by_id: dict[str, dict[str, Any]]) -> str:
    ev = r["evidence"]
    d = r["dates"]
    lines = [
        f"# {r['title']}",
        "",
        "[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)",
        "",
        f"- **Stable ID**: `{r['id']}`",
        f"- **Editorial location**: `{ev['editorial_location']}`",
        f"- **Kind / Domain**: `{r['kind']}` · `{r['domain']}` ({', '.join(r['subjects'])})",
        f"- **Evidence**: {evidence_tag(r)} · lifecycle `{ev['lifecycle']}`",
        f"- **Dates**: first disclosed `{d['first_disclosure'] or 'unknown'}` · publication `{d['publication'] or 'unknown'}` · last checked `{d['last_checked']}`",
        "",
        "## What changed",
        "",
        r["plain_summary"],
        "",
        r["significance"],
        "",
        "## What was known",
        "",
        r["prior_baseline"],
        "",
        "## Precise result",
        "",
        r["technical_statement"],
        "",
        f"**Novelty**: {r['novelty']}",
        "",
        "## What AI did",
        "",
        f"- **System**: {r['system_name']} (version: `{r['system_version']}`)",
        f"- **Documented AI roles**: {', '.join(r['ai_roles'])}",
        "",
        "## What humans did",
        "",
        f"- **People**: {', '.join(r['people'])}",
        f"- **Affiliations**: {', '.join(r['affiliations'])}",
        f"- **Documented human roles**: {', '.join(r['human_roles'])}",
        "",
        "## What has been checked",
        "",
        f"- **Publication status**: `{ev['publication']}`",
        f"- **Scope**: `{ev['scope']}`",
        f"- **Formal evidence**: `{ev['formal_evidence']}`",
        f"- **Independent assessment**: `{ev['independent_assessment']}`",
        f"- **Lifecycle**: `{ev['lifecycle']}`",
    ]

    replay = ev.get("formal_replay")
    if replay:
        lines += [
            "",
            "### Formal verification record",
            "",
            f"- **Commit / Reference**: `{replay.get('commit') or 'unknown'}`",
            f"- **Toolchain**: {replay.get('toolchain') or 'unknown'} (dependencies: {replay.get('dependencies') or 'unknown'})",
            f"- **Target declaration**: `{replay.get('target_declaration') or 'unknown'}`",
            f"- **Command / Pipeline**: `{replay.get('command') or 'unknown'}` (exit code `{replay.get('exit_code')}`)",
            f"- **Scope note**: {replay['scope_note']} (checked `{replay['checked_date']}`)",
        ]

    lines += [
        "",
        "## What remains uncertain",
        "",
        r["limitations"],
        "",
    ]
    if r["caveats"]:
        for c in r["caveats"]:
            lines.append(f"- {c}")
        lines.append("")

    lines += [
        "## Where to inspect the evidence",
        "",
        "| Assertion | Relationship | Sources |",
        "| --- | --- | --- |",
    ]
    used_sources: list[str] = []
    for a in r["assertions"]:
        links = []
        for sid in a["source_ids"]:
            if sid not in used_sources:
                used_sources.append(sid)
            src = sources_by_id[sid]
            links.append(f"[{md_escape(src['title'])}]({src['url']})")
        lines.append(f"| {md_escape(a['claim'])} | `{a['relationship']}` | {'; '.join(links)} |")

    lines += [
        "",
        "### Source locators",
        "",
    ]
    for sid in used_sources:
        src = sources_by_id[sid]
        meta_bits = [f"`{src['type']}`", f"`{src['independence']}`", f"checked `{src['checked_date']}`"]
        if src.get("doi"):
            meta_bits.append(f"DOI `{src['doi']}`")
        if src.get("arxiv_id"):
            meta_bits.append(f"arXiv `{src['arxiv_id']}`")
        if src.get("version_or_commit"):
            meta_bits.append(f"rev `{src['version_or_commit']}`")
        lines.append(
            f"- **[{src['title']}]({src['url']})** — {src['author_or_org']} ({', '.join(meta_bits)}). Locator: {src['locator']}."
        )

    if r["related_results"]:
        lines += ["", "### Related entries", ""]
        for rel in sorted(r["related_results"]):
            lines.append(f"- [`{rel}`]({rel}.md)")

    lines += [
        "",
        "## Dated revision history",
        "",
        "| Date | Field | Change | Reason |",
        "| --- | --- | --- | --- |",
    ]
    for h in r["history"]:
        old = h["old_value"] if h["old_value"] is not None else "—"
        lines.append(f"| `{h['date']}` | `{h['field']}` | `{md_escape(old)}` -> `{md_escape(h['new_value'])}` | {md_escape(h['reason'])} |")

    return "\n".join(lines) + "\n"


def render_readme(
    results: list[dict[str, Any]],
    problems: list[dict[str, Any]],
    sources_by_id: dict[str, dict[str, Any]],
    queue: list[dict[str, Any]],
    freshness: str,
) -> str:
    catalog = sort_results([r for r in results if r["evidence"]["editorial_location"] == "catalog"])
    picks = [r for r in catalog if r["evidence"]["editors_pick"]]
    queue_items = sort_results([r for r in results if r["evidence"]["editorial_location"] == "queue"])
    archived = sort_results([r for r in results if r["evidence"]["editorial_location"] == "archive"])
    refs = sort_results([r for r in results if r["evidence"]["editorial_location"] == "reference"])

    math_items = sort_results([r for r in catalog if r["domain"] == "mathematics"])
    math_proofs_conj = [
        r for r in math_items
        if r["kind"] in {"new-theorem", "new-proof", "counterexample", "conjecture", "formalization"}
    ]
    math_bounds_obs = [
        r for r in math_items
        if r not in math_proofs_conj
    ]
    algo_items = sort_results([r for r in catalog if r["domain"] == "algorithms"])
    integrity_items = sort_results([r for r in catalog if "Scientific Integrity" in r["subjects"]])
    sci_discovery_items = sort_results([
        r for r in catalog
        if r["domain"] == "science" and "Scientific Integrity" not in r["subjects"]
    ])

    math_count = len(math_items)
    algo_count = len(algo_items)
    sci_count = len(sci_discovery_items) + len(integrity_items)
    integrity_count = len(integrity_items)
    replayed_count = sum(1 for r in catalog if r["evidence"]["formal_evidence"] == "independently-replayed")
    source_count = len(sources_by_id)
    year_span_dates = [r["dates"]["first_disclosure"] for r in catalog if r["dates"]["first_disclosure"]]
    min_year = min(year_span_dates)[:4] if year_span_dates else "unknown"
    max_year = max(year_span_dates)[:4] if year_span_dates else "unknown"

    lines = [
        '<div align="center">',
        "",
        "# Awesome Singularity",
        "",
        "**What has AI helped us discover, and how do we know?**",
        "",
        "A primary-source-verified, machine-readable atlas of AI-assisted discoveries in mathematics, algorithms, science, and automated scientific-integrity auditing — with proof artifacts, exact quantifiers, and a living record of independent scrutiny.",
        "",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "[![CI](https://github.com/harvatechs/awesome-singularity/actions/workflows/ci.yml/badge.svg)](https://github.com/harvatechs/awesome-singularity/actions/workflows/ci.yml)",
        "[![Link Audit](https://github.com/harvatechs/awesome-singularity/actions/workflows/link-audit.yml/badge.svg)](https://github.com/harvatechs/awesome-singularity/actions/workflows/link-audit.yml)",
        f"[![Catalog](https://img.shields.io/badge/catalog-{len(catalog)}%20entries-0969da)](collections/browse-index.md)",
        f"[![Verified Sources](https://img.shields.io/badge/sources-{source_count}%20verified-2da44e)](collections/coverage-report.md)",
        "[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776ab)](scripts/build.py)",
        "[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)",
        "[![Citeable: CFF](https://img.shields.io/badge/citation-CFF%201.2-informational)](CITATION.cff)",
        "",
        "[Trends](#-macro-trajectory-open-math-problems--research-output) · [Editor's Picks](#-editors-picks) · [All Findings](#-complete-catalog-of-ai-findings) · [Commentary](#-public-discourse--commentary) · [Millennium Tracker](#-millennium-prize-tracker) · [Exports](#-machine-readable-exports) · [Methodology](docs/methodology.md) · [Contribute](#-contributing)",
        "",
        "</div>",
        "",
        "---",
        "",
        "> **Scope note:** Here, *Singularity* names the study of accelerating scientific discovery — not a claim that superintelligence has arrived, and distinct from a mathematical singularity in a differential equation. Every Markdown view and export in this repository is deterministically generated from structured JSON under `data/`.",
        "",
        "## Catalog Snapshot",
        "",
        f"Latest source check: **`{freshness}`** (UTC) · Coverage span: **`{min_year}–{max_year}`** · Queue, reference, and archived entries are **never** counted as discoveries.",
        "",
        "| Metric | Count | Notes |",
        "| --- | ---: | --- |",
        f"| **Cataloged Contributions** | **{len(catalog)}** | Distinct, primary-source-verified entries ([view full tables](#-complete-catalog-of-ai-findings)) |",
        f"| ↳ Mathematics | `{math_count}` | [Mathematics by Subject](collections/mathematics-by-subject.md) ({len(math_proofs_conj)} theorems/proofs/conjectures · {len(math_bounds_obs)} bounds/constructions/observations) |",
        f"| ↳ Algorithms & Computation | `{algo_count}` | [Algorithms & Computation](collections/algorithms-and-computation.md) |",
        f"| ↳ Scientific Discovery & Physics | `{len(sci_discovery_items)}` | [Scientific Discovery](collections/scientific-discovery.md) (biology, materials, M-theory, lattice QFT) |",
        f"| ↳ Scientific Integrity & Audits | `{integrity_count}` | [Scientific Integrity Audits](collections/scientific-integrity-audits.md) (automated PRNG, image & data audits) |",
        f"| Independently Replayed Proofs | `{replayed_count}` | Verified replay metadata (`exit_code == 0`, toolchain, scope) |",
        f"| Verified Sources | `{source_count}` | Primary artifacts, authority pages, and independent critiques |",
        f"| Review Queue Backlog | `{len(queue)}` | High-profile claims awaiting audit ([{len(queue_items)} with review pages](#-highlighted-items-in-review-queue)) |",
        f"| Reference Systems & Benchmarks | `{len(refs)}` | [Research Systems & Benchmarks](collections/systems-and-benchmarks.md) |",
        f"| Archived Cautionary Records | `{len(archived)}` | Rediscoveries & withdrawn claims ([Timeline & Corrections](collections/timeline-and-corrections.md)) |",
        "",
        "## Explore the Atlas",
        "",
        "| Thematic Views | Subject & Reference Views | Standards & Logs |",
        "| --- | --- | --- |",
        "| [Complete Catalog Tables](#-complete-catalog-of-ai-findings) | [Mathematics by Subject](collections/mathematics-by-subject.md) | [Editorial Methodology](docs/methodology.md) |",
        "| [Editor's Picks](collections/editors-picks.md) | [Algorithms & Computation](collections/algorithms-and-computation.md) | [Glossary](docs/glossary.md) |",
        "| [Millennium Prize Tracker](collections/millennium-prize-tracker.md) | [Scientific Discovery](collections/scientific-discovery.md) | [Research Log](docs/research-log.md) |",
        "| [Conjectures & Counterexamples](collections/conjectures-and-counterexamples.md) | [Scientific Integrity Audits](collections/scientific-integrity-audits.md) | [Coverage Report](collections/coverage-report.md) |",
        "| [Bounds & Constructions](collections/bounds-and-constructions.md) | [Research Systems & Benchmarks](collections/systems-and-benchmarks.md) | [Changelog](CHANGELOG.md) |",
        "| [Proofs & Formalization](collections/proofs-and-formalization.md) | [Browse by Year, Field & System](collections/browse-index.md) | [Contributing Guide](CONTRIBUTING.md) |",
        "| [Timeline & Corrections](collections/timeline-and-corrections.md) | [Propose a Result](.github/ISSUE_TEMPLATE/propose-result.yml) | [Report a Correction](.github/ISSUE_TEMPLATE/report-correction.yml) |",
        "",
        "## Evidence Model",
        "",
        "Instead of compressing scientific reality into a single *solved* badge, every entry tracks **five independent evidence dimensions** (plus `editorial_location` separating `catalog` from `queue`, `reference`, and `archive`).",
        "",
        "| Dimension | Controlled Values | What It Separates |",
        "| --- | --- | --- |",
        "| **Publication** | `announcement`, `manuscript`, `preprint`, `accepted`, `published` | Editorial venue vs. correctness |",
        "| **Scope** | `full`, `partial`, `special-case`, `conditional` | Restricted families or lower bounds vs. unrestricted claims |",
        "| **Formal evidence** | `none-reported`, `artifact-linked`, `author-checked`, `independently-replayed`, `not-applicable` | Bare proof links vs. audited independent replays |",
        "| **Independent assessment** | `unassessed`, `supportive`, `mixed`, `challenged`, `refuted` | Author announcements vs. external scrutiny |",
        "| **Lifecycle** | `current`, `corrected`, `superseded`, `withdrawn` | Active results vs. updated or retracted history |",
        "",
        "## Macro Trajectory: Open Math Problems & Research Output",
        "",
        "> **Context note:** The third-party charts below illustrate broader public tracking of open mathematical problems, preprint volume, and macro AI indicators. Because external trackers apply broader inclusion criteria than this repository, their counts differ from Awesome Singularity's strictly audited catalog totals.",
        "",
        "### Cumulative Major Open Math Problems Solved (1880–2026)",
        "",
        "![Cumulative Major Open Math Problems Solved (1880–2026)](assets/math-problems-solved-1880-2026.png)",
        "",
        "### AI-Resolved Math Problems Over Time (2025–2026)",
        "",
        "![Resolved problems solved with AI, over time (VibeMathed dataset snapshot 2026-08-06)](assets/ai-resolved-math-problems-2025-2026.jpg)",
        "*Source: VibeMathed dataset (CC BY 4.0), snapshot `2026-08-06` (`n = 373` resolved entries of 509: 185 AI-discovered, 124 AI co-developed, 63 AI-assisted).* ",
        "",
        "### arXiv Mathematics Papers per Month (1992–2026)",
        "",
        "![arXiv mathematics papers per month (1992–2026)](assets/arxiv-math-papers-per-month-1992-2026.jpg)",
        "",
        "### Broader Macro Indicators (Singularity Index)",
        "",
        "![Singularity Index macro indicator dashboard](assets/singularity-index-2026.jpg)",
        "",
        "## Public Discourse & Commentary",
        "",
        "> **Editorial note:** Social-media posts are archived here solely as historical context for public reaction to accelerating AI-assisted research — they are **never** treated as scientific evidence or independent proof verification.",
        "",
        "| Date | Post | Context |",
        "| --- | --- | --- |",
        '| `2026-12-04` | <img src="assets/tweet-elon-musk-welcome-to-singularity-dec4.png" alt="Elon Musk Dec 4 post quoting Jeff Tang: Welcome to the Singularity" width="420"> | **Elon Musk (`@elonmusk`)** quoting `@jefftangx` (*"Welcome to the Singularity"*), highlighting cyber-incident and post-2000 math-problem charts. |',
        '| `2026-12-14` | <img src="assets/tweet-elon-musk-we-are-in-singularity-dec14.png" alt="Elon Musk Dec 14 post quoting Peter Diamandis: We are in the Singularity" width="420"> | **Elon Musk (`@elonmusk`)** quoting `@PeterDiamandis` and `@marcportermagee` (*"We are in the Singularity"*), reacting to AI math progress. |',
        '| `2026-12-25` | <img src="assets/tweet-elon-musk-2027-dsi-dec25.jpg" alt="Elon Musk Dec 25 post on digital superintelligence in 2027" width="420"> | **Elon Musk (`@elonmusk`)** reacting to a Max Tegmark interview clip (`@0xqinshi`), predicting digital superintelligence in 2027. |',
        "",
        "## Editor's Picks",
        "",
        "A diverse selection of well-sourced contributions with clear baselines, explicit attribution, and documented scrutiny. Disputed, challenged, withdrawn, or queue entries are automatically excluded by schema validation.",
        "",
        "| Discovery | Subject & Date | Highlight | Primary Source |",
        "| --- | --- | --- | --- |",
    ]
    for r in picks:
        primary_sid = r["assertions"][0]["source_ids"][0]
        src = sources_by_id[primary_sid]
        date_val = r["dates"]["first_disclosure"] or "unknown"
        lines.append(
            f"| **[{md_escape(r['title'])}](entries/{r['slug']}.md)** | `{md_escape(r['subjects'][0])}`<br>`{date_val}` | {md_escape(r['evidence']['editors_pick_note'])} | [{md_escape(src['title'])}]({src['url']}) |"
        )

    lines += [
        "",
        "## Complete Catalog of AI Findings",
        "",
        f"All **{len(catalog)}** cataloged contributions, categorized by domain and type and sorted newest-first (`first_disclosure` descending, stable ID tie-break). Queue, reference, and archived records are tracked separately below.",
        "",
        f"Jump to: [Mathematics — Proofs & Conjectures ({len(math_proofs_conj)})](#mathematics--theorems-proofs-conjectures--counterexamples) · [Mathematics — Bounds & Constructions ({len(math_bounds_obs)})](#mathematics--bounds-constructions--numerical-observations) · [Algorithms & Computation ({len(algo_items)})](#algorithms--computation) · [Scientific Discovery & Physics ({len(sci_discovery_items)})](#scientific-discovery--theoretical-physics) · [Scientific Integrity & Audits ({len(integrity_items)})](#scientific-integrity--automated-literature-audits)",
        "",
        "### Mathematics — Theorems, Proofs, Conjectures & Counterexamples",
        "",
        *render_catalog_table(math_proofs_conj, sources_by_id),
        "",
        "### Mathematics — Bounds, Constructions & Numerical Observations",
        "",
        *render_catalog_table(math_bounds_obs, sources_by_id),
        "",
        "### Algorithms & Computation",
        "",
        *render_catalog_table(algo_items, sources_by_id),
        "",
        "### Scientific Discovery & Theoretical Physics",
        "",
        *render_catalog_table(sci_discovery_items, sources_by_id),
        "",
        "### Scientific Integrity & Automated Literature Audits",
        "",
        "> Automated anomaly reports identify reproducible data or image discrepancies as screening leads for human review; they do **not** establish author intent or misconduct.",
        "",
        *render_catalog_table(integrity_items, sources_by_id),
    ]

    lines += [
        "",
        "## Millennium Prize Tracker",
        "",
        "Official Clay Mathematics Institute status and prize awards are tracked separately from author announcements and require explicit CMI confirmation. See the [full seven-problem tracker](collections/millennium-prize-tracker.md).",
        "",
        "| Problem | Official Clay Status | Prize Status | AI Review Status |",
        "| --- | --- | --- | --- |",
    ]
    for p in sorted(problems, key=lambda x: x["title"]):
        ai_short = "No qualifying AI contribution" if "No qualifying AI contribution" in p["ai_contribution_summary"] else "Proposal(s) in review queue"
        lines.append(
            f"| [{md_escape(p['title'])}]({p['official_url']}) | `{p['official_status']}` | `{p['prize_status']}` | {ai_short} |"
        )

    lines += [
        "",
        "## Highlighted Items in Review Queue",
        "",
        "These high-profile claims are visibly tracked with primary sources and critiques, and are **excluded** from catalog discovery counts until independent scrutiny resolves open blockers.",
        "",
        "| Claim Under Review | Subjects | Status Summary | Primary Source |",
        "| --- | --- | --- | --- |",
    ]
    for r in queue_items:
        primary_sid = r["assertions"][0]["source_ids"][0]
        src = sources_by_id[primary_sid]
        lines.append(
            f"| **[{md_escape(r['title'])}](entries/{r['slug']}.md)** | {md_escape(', '.join(r['subjects']))} | {md_escape(r['plain_summary'])} | [Primary source]({src['url']}) |"
        )

    lines += [
        "",
        "## Bulk Repositories & Multi-Result Collections",
        "",
        "Large multi-paper drops and collaborative ecosystems are indexed separately below so individual claims can be audited without inflating discovery totals.",
        "",
        "| Collection | Scope / Contents | Verification Status | Link |",
        "| --- | --- | --- | --- |",
        "| **OpenAI `openai/math` Preprints** | 756 manuscripts across 381 families (commit `25d68c0`), incl. the 6-paper [Exotic Four-Spheres](entries/openai-exotic-four-spheres-2026.md) drop and [Family 382](entries/openai-arithmetic-tensor-geometry-2026.md) | Raw research data; ~42% formalized in Lean; audited per claim | [preprints](https://github.com/openai/math/tree/main/preprints) |",
        "| **OpenAI Astra — Ten Advances (`openai/ten-proofs`)** | 10 named problems: sphere packing (Cohn-Elkies LP), binary/spherical codes, non-sofic groups, Connes rigidity, permanent circuit complexity, quantum parallel repetition, CVP, Ehrhart conjecture, multicolor Ramsey, extremal graph degeneracy ([review page](entries/openai-ten-advances-2026.md)) | Lean 4 certificates linked; queued for per-problem statement-equivalence audit | [blog](https://openai.com/index/ten-advances-in-mathematics/) · [Lean](https://github.com/openai/ten-proofs) |",
        "| **Tencent Hunyuan `Hyra-results`** | 11 standalone open-math results already cataloged above plus HYM140 benchmark suite ([reference](entries/ref-hyra-benchmark-suite.md)) | Apache-2.0 repo (commit `c418ac7`); open math separated from benchmarks | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |",
        "| **Erdos Problems AI Contributions Wiki** | Community ledger of AI-assisted and collaborative Erdos problem resolutions and rediscoveries ([reference](entries/ref-erdos-problems-ecosystem.md)) | Mixed (`#728` replayed, `#729` cataloged, `#333` archived rediscovery, `#401` queued) | [wiki](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems) |",
    ]

    lines += [
        "",
        "## Research Queue Backlog",
        "",
        f"{len(queue)} leads awaiting further primary audit or independent verification (excluded from discovery counts).",
        "",
    ]
    for q in queue:
        detail = f" ([review page](entries/{q['related_result_id']}.md))" if q.get("related_result_id") else ""
        lines.append(f"- [{q['title']}]({q['url']}){detail} — {q['next']}")

    lines += [
        "",
        "## How This Repository Works",
        "",
        "Every Markdown view and data export is compiled offline from canonical JSON records under `data/`. No untrusted external proof code is ever executed.",
        "",
        "```mermaid",
        "flowchart LR",
        '    A["data/ JSON<br/>results · problems · sources · queue"] --> B["scripts/validate.py<br/>Schema & Guardrails"]',
        '    B --> C["scripts/generate.py<br/>Deterministic Builder"]',
        '    C --> D["README.md<br/>collections/ · entries/"]',
        '    C --> E["exports/<br/>JSON · CSV · BibTeX"]',
        '    B --> F["tests/ & CI<br/>Offline Verification"]',
        "```",
        "",
        "## Machine-Readable Exports",
        "",
        "| Export | Format | Contents |",
        "| --- | --- | --- |",
        "| [`exports/catalog.json`](exports/catalog.json) | JSON | Full structured records for all cataloged discoveries |",
        "| [`exports/problems.json`](exports/problems.json) | JSON | Clay Millennium Prize authority tracker records |",
        "| [`exports/catalog.csv`](exports/catalog.csv) | CSV | Flat spreadsheet-safe export (formula-injection protected) |",
        "| [`exports/catalog.bib`](exports/catalog.bib) | BibTeX | Ready-to-use bibliography entries linked to primary sources |",
        "",
        "## Quick Start (Offline Verification)",
        "",
        "Requires Python 3.11+ with zero external runtime dependencies for building and testing:",
        "",
        "```bash",
        "# Validate schemas, citations, dates, URLs & rebuild all views/exports",
        "python3 scripts/build.py",
        "",
        "# Non-writing freshness check (enforced in CI)",
        "python3 scripts/build.py --check",
        "",
        "# Validate the research queue independently",
        "python3 scripts/queue.py",
        "",
        "# Check URL syntax & SSRF safety offline",
        "python3 scripts/audit_links.py --dry-run",
        "",
        "# Run the offline unit and regression test suite",
        "python3 -m unittest discover -s tests -v",
        "```",
        "",
        "## Contributing",
        "",
        "Contributions are reviewed against primary artifacts following [`docs/methodology.md`](docs/methodology.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md):",
        "",
        "- **Propose a discovery:** open a [Propose a Result](.github/ISSUE_TEMPLATE/propose-result.yml) issue with exact quantifiers, prior baseline, and sourced AI/human roles.",
        "- **Report an error or status change:** open a [Report a Correction](.github/ISSUE_TEMPLATE/report-correction.yml) issue with primary evidence.",
        "- **Submit a PR:** edit records under `data/`, run `python3 scripts/build.py`, and confirm all CI checks pass.",
        "",
        "## Citation",
        "",
        "If you use this catalog or its structured exports in research or journalism, please cite both this repository ([`CITATION.cff`](CITATION.cff)) and the underlying primary sources.",
        "",
        "```bibtex",
        "@dataset{awesome_singularity_2026,",
        "  title        = {Awesome Singularity: A Curated Atlas of AI-Assisted Discoveries},",
        "  author       = {Awesome Singularity Contributors},",
        f"  year         = {{{freshness[:4] if freshness != 'unknown' else '2026'}}},",
        "  url          = {https://github.com/harvatechs/awesome-singularity},",
        f"  note         = {{Source check date: {freshness}}}",
        "}",
        "```",
        "",
        "## Governance & License",
        "",
        "[Code of Conduct](CODE_OF_CONDUCT.md) · [Security Policy](SECURITY.md) · [Changelog](CHANGELOG.md) · [Decisions](docs/decisions.md) · [MIT License](LICENSE)",
    ]
    return "\n".join(lines) + "\n"


def render_millennium_tracker(problems: list[dict[str, Any]], sources_by_id: dict[str, dict[str, Any]]) -> str:
    lines = [
        "# Millennium Prize Problems Tracker",
        "",
        "[Back to README](../README.md) · [Methodology](../docs/methodology.md)",
        "",
        "Official rules (Clay Mathematics Institute, revised 2018-09-26): CMI does not accept direct submissions. A proposed solution must be published in a refereed Qualifying Outlet, survive at least **two years** of scrutiny, achieve **general acceptance in the global mathematics community**, and pass a CMI advisory committee. Official problem status and prize decisions are recorded independently from author announcements.",
        "",
        "| Problem | Describer | Clay Status | Prize Status |",
        "| --- | --- | --- | --- |",
    ]
    for p in sorted(problems, key=lambda x: x["title"]):
        lines.append(
            f"| [{md_escape(p['title'])}](#{slug_anchor(p['title'])}) | {md_escape(', '.join(p['describers']))} | `{p['official_status']}` | `{p['prize_status']}` |"
        )
    lines.append("")
    for p in sorted(problems, key=lambda x: x["title"]):
        lines += [
            f"## {p['title']}",
            "",
            f"- **Official Clay page**: [{p['official_url']}]({p['official_url']}) (checked `{p['authority_checked_date']}`)",
            f"- **Official status wording**: {p['official_status_wording']}",
            f"- **Prize status**: `{p['prize_status']}` — {p['prize_award_note']}",
            f"- **Official statement summary**: {p['official_statement_summary']}",
            f"- **AI-assisted review status**: {p['ai_contribution_summary']}",
        ]
        if p["linked_results"]:
            links = ", ".join(f"[`{rid}`](../entries/{rid}.md)" for rid in p["linked_results"])
            lines.append(f"- **Linked review/catalog records**: {links}")
        lines.append("- **Dated history**:")
        for h in p["history"]:
            lines.append(f"  - `{h['date']}` — {h['note']}")
        lines.append("")
    return "\n".join(lines)


def render_collection_table(title: str, intro: str, items: list[dict[str, Any]], sources_by_id: dict[str, dict[str, Any]]) -> str:
    lines = [
        f"# {title}",
        "",
        "[Back to README](../README.md) · [Browse Index](browse-index.md)",
        "",
        intro,
        "",
        f"**Entries**: {len(items)}",
        "",
        "| Entry | Date | Subjects | Evidence |",
        "| --- | --- | --- | --- |",
    ]
    for r in items:
        d = r["dates"]["first_disclosure"] or "unknown"
        lines.append(
            f"| [{md_escape(r['title'])}](../entries/{r['slug']}.md) | `{d}` | {md_escape(', '.join(r['subjects']))} | {evidence_tag(r)} |"
        )
    return "\n".join(lines) + "\n"


def render_math_by_subject(catalog: list[dict[str, Any]]) -> str:
    math_items = [r for r in catalog if r["domain"] == "mathematics"]
    by_sub: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in math_items:
        for s in r["subjects"]:
            by_sub[s].append(r)
    lines = [
        "# Mathematics by Subject",
        "",
        "[Back to README](../README.md) · [Browse Index](browse-index.md)",
        "",
        f"Cataloged mathematical contributions ({len(math_items)} distinct entries) grouped by subject. Only populated subjects are rendered.",
        "",
    ]
    for sub in sorted(by_sub.keys()):
        lines.append(f"## {sub}")
        lines.append("")
        for r in sort_results(by_sub[sub]):
            d = r["dates"]["first_disclosure"] or "unknown"
            lines.append(f"- **[{r['title']}](../entries/{r['slug']}.md)** (`{d}`, `{r['kind']}`) — {r['plain_summary']}")
        lines.append("")
    return "\n".join(lines)


def render_timeline_and_corrections(results: list[dict[str, Any]]) -> str:
    events: list[tuple[str, str, str, str]] = []
    for r in results:
        for h in r["history"]:
            events.append((h["date"], r["slug"], r["title"], f"`{h['field']}` -> `{h['new_value']}`: {h['reason']}"))
    events.sort(key=lambda x: (x[0], x[1]), reverse=True)

    challenged_or_superseded = sort_results([
        r for r in results
        if r["evidence"]["independent_assessment"] in {"challenged", "refuted", "mixed"}
        or r["evidence"]["lifecycle"] in {"superseded", "corrected", "withdrawn"}
        or r["evidence"]["editorial_location"] == "archive"
    ])

    lines = [
        "# Timeline, Disputes and Corrections",
        "",
        "[Back to README](../README.md) · [Coverage Report](coverage-report.md)",
        "",
        "Living record of public disclosures, independent critiques, superseded bounds, cautionary rediscoveries, and status changes.",
        "",
        "## Disputed, challenged, superseded, or archived records",
        "",
        "| Record | Location | Assessment / Lifecycle | Note |",
        "| --- | --- | --- | --- |",
    ]
    for r in challenged_or_superseded:
        ev = r["evidence"]
        lines.append(
            f"| [{md_escape(r['title'])}](../entries/{r['slug']}.md) | `{ev['editorial_location']}` | `{ev['independent_assessment']}` / `{ev['lifecycle']}` | {md_escape(r['caveats'][0] if r['caveats'] else r['limitations'])} |"
        )

    lines += [
        "",
        "## Chronological event log",
        "",
        "| Date | Entry | Event |",
        "| --- | --- | --- |",
    ]
    for date_s, slug, title, desc in events:
        lines.append(f"| `{date_s}` | [{md_escape(title)}](../entries/{slug}.md) | {md_escape(desc)} |")
    return "\n".join(lines) + "\n"


def render_browse_index(catalog: list[dict[str, Any]]) -> str:
    by_year: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_system: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_inst: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_role: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_formal: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in catalog:
        yr = (r["dates"]["first_disclosure"] or "unknown")[:4]
        by_year[yr].append(r)
        by_system[r["system_name"]].append(r)
        for a in r["affiliations"]:
            by_inst[a].append(r)
        for role in r["ai_roles"]:
            by_role[role].append(r)
        by_formal[r["evidence"]["formal_evidence"]].append(r)

    lines = [
        "# Browse Catalog Index",
        "",
        "[Back to README](../README.md) · [Coverage Report](coverage-report.md)",
        "",
        f"Faceted index of all **{len(catalog)}** distinct cataloged contributions (excluding queue, archive, and reference entries).",
        "",
        "## By first disclosure year",
        "",
    ]
    for yr in sorted(by_year.keys(), reverse=True):
        links = ", ".join(f"[{r['title']}](../entries/{r['slug']}.md)" for r in sort_results(by_year[yr]))
        lines.append(f"- **{yr}** ({len(by_year[yr])}): {links}")

    lines += ["", "## By AI system", ""]
    for sys_name in sorted(by_system.keys()):
        links = ", ".join(f"[{r['title']}](../entries/{r['slug']}.md)" for r in sort_results(by_system[sys_name]))
        lines.append(f"- **{sys_name}** ({len(by_system[sys_name])}): {links}")

    lines += ["", "## By institution", ""]
    for inst in sorted(by_inst.keys()):
        links = ", ".join(f"[{r['title']}](../entries/{r['slug']}.md)" for r in sort_results(by_inst[inst]))
        lines.append(f"- **{inst}** ({len(by_inst[inst])}): {links}")

    lines += ["", "## By documented AI role", ""]
    for role in sorted(by_role.keys()):
        lines.append(f"- **`{role}`** ({len(by_role[role])}): " + ", ".join(f"[`{r['id']}`](../entries/{r['slug']}.md)" for r in sort_results(by_role[role])))

    lines += ["", "## By formal evidence level", ""]
    for fe in sorted(by_formal.keys()):
        lines.append(f"- **`{fe}`** ({len(by_formal[fe])}): " + ", ".join(f"[{r['title']}](../entries/{r['slug']}.md)" for r in sort_results(by_formal[fe])))

    return "\n".join(lines) + "\n"


def render_coverage_report(
    results: list[dict[str, Any]],
    problems: list[dict[str, Any]],
    sources: list[dict[str, Any]],
    queue: list[dict[str, Any]],
    freshness: str,
) -> str:
    by_loc: dict[str, int] = defaultdict(int)
    by_dom: dict[str, int] = defaultdict(int)
    by_sub: dict[str, int] = defaultdict(int)
    for r in results:
        loc = r["evidence"]["editorial_location"]
        by_loc[loc] += 1
        if loc == "catalog":
            by_dom[r["domain"]] += 1
            for s in r["subjects"]:
                by_sub[s] += 1

    lines = [
        "# Coverage Report & Search Boundaries",
        "",
        "[Back to README](../README.md) · [Research Log](../docs/research-log.md)",
        "",
        f"Latest recorded source check: `{freshness}` (UTC). This catalog is a curated, primary-source-verified sample and **does not imply exhaustive coverage** of all AI-assisted research.",
        "",
        "## Exact counts by editorial location",
        "",
        "| Editorial Location | Count | Included in Discovery Totals? |",
        "| --- | --- | --- |",
        f"| `catalog` | {by_loc['catalog']} | Yes |",
        f"| `queue` (review backlog) | {len(queue)} ({by_loc['queue']} with full review pages) | No |",
        f"| `reference` (systems & benchmarks) | {by_loc['reference']} | No |",
        f"| `archive` (rediscoveries / withdrawn) | {by_loc['archive']} | No |",
        f"| Authority problem records | {len(problems)} | Separate tracker |",
        f"| Registered primary & scrutiny sources | {len(sources)} | Source registry |",
        "",
        "## Catalog counts by domain",
        "",
    ]
    for dom in sorted(by_dom.keys()):
        lines.append(f"- **`{dom}`**: {by_dom[dom]}")

    lines += ["", "## Catalog counts by subject", ""]
    for sub in sorted(by_sub.keys()):
        lines.append(f"- **{sub}**: {by_sub[sub]}")

    lines += [
        "",
        "## Known search boundaries and backlog",
        "",
        "- **Bulk repositories**: `openai/math` (pinned commit `25d68c0`, 756 manuscripts / 381 families) has been inventoried at the collection level, with Family 382 (Arithmetic Tensor Geometry) inspected directly; remaining 380 families are queued for per-claim triage rather than bulk-imported.",
        "- **Direct HTTP limitations**: Automated browsing of `claymath.org` returned access denial on `2026-12-25`; Clay status wording was corroborated from live search snippets of official Clay pages and Wolfram MathWorld's December 2026 summary.",
        "- **Late-2026 Millennium proposals**: Secondary summaries mention late-2026 proposals for BSD (OpenAI Family 386), Riemann Hypothesis (Alpoge / Claude), and Yang-Mills Wightman axioms (OpenAI); all remain in `data/queue/leads.json` until primary manuscripts and independent Lean replays are audited directly.",
        "- **Local formal replay**: No untrusted external Lean or Python proof artifacts were executed on this host; `independently-replayed` is applied only where published or community-audited independent verification pipelines (LeanEval, teorth/equational_theories CI, teorth/erdosproblems, IJCAR DRAT) are explicitly documented.",
    ]
    return "\n".join(lines) + "\n"


def render_csv(catalog: list[dict[str, Any]]) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow([
        "id", "title", "domain", "kind", "subjects", "first_disclosure",
        "publication_date", "editorial_location", "publication_status",
        "scope", "formal_evidence", "independent_assessment", "lifecycle",
        "system_name", "affiliations", "last_checked"
    ])
    for r in catalog:
        ev = r["evidence"]
        d = r["dates"]
        writer.writerow([
            csv_safe(r["id"]),
            csv_safe(r["title"]),
            csv_safe(r["domain"]),
            csv_safe(r["kind"]),
            csv_safe("; ".join(r["subjects"])),
            csv_safe(d["first_disclosure"] or ""),
            csv_safe(d["publication"] or ""),
            csv_safe(ev["editorial_location"]),
            csv_safe(ev["publication"]),
            csv_safe(ev["scope"]),
            csv_safe(ev["formal_evidence"]),
            csv_safe(ev["independent_assessment"]),
            csv_safe(ev["lifecycle"]),
            csv_safe(r["system_name"]),
            csv_safe("; ".join(r["affiliations"])),
            csv_safe(d["last_checked"]),
        ])
    return buf.getvalue()


def render_bibtex(catalog: list[dict[str, Any]], sources_by_id: dict[str, dict[str, Any]]) -> str:
    entries = []
    for r in catalog:
        primary_sid = r["assertions"][0]["source_ids"][0]
        src = sources_by_id[primary_sid]
        year = (r["dates"]["publication"] or r["dates"]["first_disclosure"] or "unknown")[:4]
        key = r["id"].replace("-", "_")
        authors = " and ".join(r["people"])
        lines = [
            f"@misc{{{key},",
            f"  title = {{{r['title']}}},",
            f"  author = {{{authors}}},",
            f"  year = {{{year}}},",
            f"  url = {{{src['url']}}},",
        ]
        if src.get("doi"):
            lines.append(f"  doi = {{{src['doi']}}},")
        if src.get("arxiv_id"):
            lines.append(f"  eprint = {{{src['arxiv_id']}}},")
            lines.append("  archivePrefix = {arXiv},")
        lines.append(f"  note = {{Awesome Singularity ID: {r['id']}; checked {r['dates']['last_checked']}}}")
        lines.append("}")
        entries.append("\n".join(lines))
    return "\n\n".join(entries) + "\n"


def build_outputs(root: Path = ROOT) -> dict[Path, bytes]:
    results, problems, sources, queue = load_repository(root)
    validate_collection(results, problems, sources, queue)
    sources_by_id = {s["id"]: s for s in sources}
    freshness = derive_freshness(results, problems, sources, queue)

    catalog = sort_results([r for r in results if r["evidence"]["editorial_location"] == "catalog"])
    picks = [r for r in catalog if r["evidence"]["editors_pick"]]
    conjectures = [r for r in catalog if r["kind"] in {"conjecture", "counterexample"} or any(pid.startswith("erdos-") for pid in r["problem_ids"])]
    bounds = [r for r in catalog if r["kind"] in {"bound", "construction"}]
    proofs = [r for r in catalog if r["kind"] in {"new-theorem", "new-proof", "formalization"} or r["evidence"]["formal_evidence"] in {"artifact-linked", "author-checked", "independently-replayed"}]
    algos = [r for r in catalog if r["domain"] == "algorithms" or r["kind"] == "algorithm" or "Algorithms" in r["subjects"]]
    science = [r for r in catalog if r["domain"] == "science" and "Scientific Integrity" not in r["subjects"]]
    integrity_audits = [r for r in catalog if "Scientific Integrity" in r["subjects"]]
    refs = sort_results([r for r in results if r["evidence"]["editorial_location"] == "reference"])

    outputs: dict[Path, bytes] = {}
    outputs[root / "README.md"] = render_readme(results, problems, sources_by_id, queue, freshness).encode("utf-8")
    outputs[root / "collections/editors-picks.md"] = render_collection_table(
        "Editor's Picks",
        "Diverse, exceptionally well-sourced AI-assisted discoveries with clear provenance and independent scrutiny.",
        picks, sources_by_id
    ).encode("utf-8")
    outputs[root / "collections/millennium-prize-tracker.md"] = render_millennium_tracker(problems, sources_by_id).encode("utf-8")
    outputs[root / "collections/conjectures-and-counterexamples.md"] = render_collection_table(
        "Conjectures and Counterexamples",
        "Cataloged refutations, conjectures, and Erdos problem resolutions with explicit scope and remaining gaps.",
        conjectures, sources_by_id
    ).encode("utf-8")
    outputs[root / "collections/bounds-and-constructions.md"] = render_collection_table(
        "Bounds and Constructions",
        "Improved mathematical bounds and explicit finite or asymptotic constructions with comparable prior baselines.",
        bounds, sources_by_id
    ).encode("utf-8")
    outputs[root / "collections/proofs-and-formalization.md"] = render_collection_table(
        "Proofs and Formalization",
        "Theorems, new proofs, and formalizations with explicit separation between artifact links, author checks, and independent replays.",
        proofs, sources_by_id
    ).encode("utf-8")
    outputs[root / "collections/mathematics-by-subject.md"] = render_math_by_subject(catalog).encode("utf-8")
    outputs[root / "collections/algorithms-and-computation.md"] = render_collection_table(
        "Algorithms and Computation",
        "Algorithmic discoveries and certified computational tools with comparable cost models and evidence of correctness.",
        algos, sources_by_id
    ).encode("utf-8")
    outputs[root / "collections/scientific-discovery.md"] = render_collection_table(
        "Scientific Discovery",
        "Coverage of biology, chemistry, materials, and theoretical physics separating computational predictions from experimental validation.",
        science, sources_by_id
    ).encode("utf-8")
    outputs[root / "collections/scientific-integrity-audits.md"] = render_collection_table(
        "Scientific Integrity & Automated Literature Audits",
        "Open-source forensic pipelines and corpus-scale automated audits flagging PRNG fingerprints, image duplications, and data anomalies. Automated flags do not establish author intent or misconduct.",
        integrity_audits, sources_by_id
    ).encode("utf-8")
    outputs[root / "collections/systems-and-benchmarks.md"] = render_collection_table(
        "Research Systems and Benchmarks",
        "Reference catalog of research systems, Olympiad benchmarks, and bulk databases. Excluded from discovery counts.",
        refs, sources_by_id
    ).encode("utf-8")
    outputs[root / "collections/timeline-and-corrections.md"] = render_timeline_and_corrections(results).encode("utf-8")
    outputs[root / "collections/browse-index.md"] = render_browse_index(catalog).encode("utf-8")
    outputs[root / "collections/coverage-report.md"] = render_coverage_report(results, problems, sources, queue, freshness).encode("utf-8")

    for r in sort_results(results):
        outputs[root / f"entries/{r['slug']}.md"] = render_entry_page(r, sources_by_id).encode("utf-8")

    # Machine-readable exports
    outputs[root / "exports/catalog.json"] = (json.dumps(catalog, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    outputs[root / "exports/problems.json"] = (json.dumps(sorted(problems, key=lambda p: p["id"]), indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    outputs[root / "exports/catalog.csv"] = render_csv(catalog).encode("utf-8")
    outputs[root / "exports/catalog.bib"] = render_bibtex(catalog, sources_by_id).encode("utf-8")

    return outputs


def run(root: Path = ROOT, check: bool = False) -> int:
    outputs = build_outputs(root)
    if check:
        stale = []
        for path, expected in sorted(outputs.items()):
            if not path.exists() or path.read_bytes() != expected:
                stale.append(str(path.relative_to(root)))
        # Check for orphaned generated entry pages
        entries_dir = root / "entries"
        if entries_dir.exists():
            expected_entries = {p for p in outputs if p.parent == entries_dir}
            for actual in sorted(entries_dir.glob("*.md")):
                if actual not in expected_entries:
                    stale.append(f"ORPHAN:{actual.relative_to(root)}")
        if stale:
            print("STALE OR MISSING GENERATED FILES:", file=sys.stderr)
            for s in stale:
                print(f"  - {s}", file=sys.stderr)
            return 1
        print(f"Freshness check passed ({len(outputs)} generated files up to date).")
        return 0

    for path, content in sorted(outputs.items()):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    # Remove any orphaned entry pages
    entries_dir = root / "entries"
    expected_entries = {p for p in outputs if p.parent == entries_dir}
    for actual in sorted(entries_dir.glob("*.md")):
        if actual not in expected_entries:
            actual.unlink()
    print(f"Generated {len(outputs)} deterministic files.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Awesome Singularity views and exports.")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="Non-writing freshness check")
    args = parser.parse_args()
    return run(args.root, args.check)


if __name__ == "__main__":
    raise SystemExit(main())
