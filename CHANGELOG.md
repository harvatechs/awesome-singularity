# Changelog

All notable data, schema, and editorial policy changes to `harvatechs/awesome-singularity` are recorded in this file.

## [0.1.0] - 2026-12-25

### Added
- Initial structured database (`data/results/`, `data/problems/`, `data/sources/`, `data/queue/`) and JSON Schema 2020-12 contracts (`schemas/`).
- Populated **35** distinct substantiated catalog entries (**28** mathematics, **2** dedicated algorithms/computation, **5** scientific discovery), **7** Clay Millennium Prize authority records, **5** reference systems/benchmarks, **2** high-profile review queue detail pages, **1** archived cautionary rediscovery, and **57** verified sources.
- Audited all 6 mandatory first-pass leads: `openai/math` (pinned commit `25d68c0`), OpenAI forced Navier-Stokes claim (kept in review queue with Bastounis-Circelli-Hansen `arXiv:2610.08144` critique), Arithmetic Tensor Geometry (pinned commit `25d68c0`, date discrepancy and Comparator scope exclusion recorded), Planar Point Sets with Many Unit Distances (promoted to catalog with exact infinitely-many-n quantifier and LeanEval independent formalizations), Tencent Hunyuan `Hyra-results` (pinned commit `c418ac7`, open math separated from benchmark suites), and all 7 Clay Millennium Prize Problems.
- Reproducible Python 3.11+ offline toolchain (`scripts/build.py`, `scripts/validate.py`, `scripts/generate.py`, `scripts/audit_links.py`, `scripts/diff_catalog.py`, `scripts/queue.py`) with CSV formula-injection protection and deterministic byte-identical output.
- Comprehensive offline regression test suite (`tests/test_catalog.py`, `tests/test_queue.py`) and manual semantic review fixtures (`tests/manual-review-fixtures.md`).
- GitHub Issue Forms (`propose-result.yml`, `report-correction.yml`), PR template, and read-only CI / weekly link-audit workflows.
