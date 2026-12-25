# AGENTS.md — Update Protocol for Awesome Singularity

This repository (`harvatechs/awesome-singularity`) is maintained using structured JSON records under `data/` as the sole editorial source. All Markdown views (`README.md`, `collections/*.md`, `entries/*.md`) and machine-readable exports (`exports/*`) are deterministically generated.

## Mandatory Research & Editorial Protocol

1. Read `docs/methodology.md`, `skills/singularity-research/SKILL.md`, `schemas/*.schema.json`, and `CHANGELOG.md` before modifying data.
2. Follow `skills/singularity-research/SKILL.md` for every new lead, status reassessment, or correction:
   - Define a one-sentence testable claim with exact quantifiers, dimensions, assumptions, and candidate baseline.
   - Verify primary sources directly (PDFs, arXiv, DOIs, pinned GitHub commits). Never derive theorems, dates, or authors from folder names or secondary summaries.
   - Search independently for errata, gaps, counterexamples, prior art, formalizations, and competing claims.
   - Keep `editorial_location`, `publication`, `scope`, `formal_evidence`, `independent_assessment`, and `lifecycle` as independent dimensions.
   - Never convert a bare formalization link into `independently-replayed` without verified replay metadata.
   - Never infer Clay Millennium Prize status or award decisions from author announcements.
   - Never execute untrusted research artifacts or submitted code on the host machine.
3. Preserve immutable IDs (`id` / `slug`) and append-only `history` entries on all status changes.

## Exact Commands (Offline-Capable, Python 3.11+)

```bash
# 1. Validate all schemas, citations, dates, URLs, and editorial guardrails
python3 scripts/validate.py

# 2. Validate and regenerate README.md, collections/, entries/, and exports/
python3 scripts/build.py

# 3. Non-writing freshness check (used in CI)
python3 scripts/build.py --check

# 4. Run offline unit and regression test suite
python3 -m unittest discover -s tests -v

# 5. Validate the research queue independently
python3 scripts/queue.py

# 6. Check URL syntax/safety offline (dry run) or run polite live link audit separately
python3 scripts/audit_links.py --dry-run
python3 scripts/audit_links.py
```

## Repeatable Update Checklist

- Review changes since the last recorded `checked_date` across `data/queue/leads.json` and `data/results/*.json`.
- Prioritize challenges, corrections, prior art, and independent replays.
- Update `docs/research-log.md` and `CHANGELOG.md` with UTC check dates.
- Regenerate twice and confirm byte-identical output before opening a pull request.
- Work locally unless explicitly authorized to push, publish, or contact external parties.
