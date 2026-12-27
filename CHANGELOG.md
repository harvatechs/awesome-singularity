# Changelog

All notable data, schema, and editorial policy changes to `harvatechs/awesome-singularity` are recorded in this file.

## [0.2.0] - 2026-12-27

### Added
- Added **5** new cataloged entries and **6** verified source records (now **40** catalog entries, **63** verified sources):
  - `audit-science-literature-auditor-2026` — Audit Science open-source Rust + AI forensic auditing platform (`https://audit.science/`, `https://github.com/marcusbuffett/science-audit`).
  - `blacklight-rng-data-audit-2026` — Blacklight Science automated PRNG screening report (`https://blacklight.science/posts/papers-report-rng-data/`).
  - `rtrd-duped-image-audit-2026` — Duped low-cost automated image-duplication audit (`https://rtrd.dev/duped/`).
  - `openai-frontier-de-sitter-m-theory-2026` — *A Frontier de Sitter model in M theory* (`arXiv:2612.30255`, De Luca, Silverstein & Torroba).
  - `openai-chiral-lattice-gauge-2026` — *Hamiltonian Formulation of Chiral Lattice Gauge Theories* (`arXiv:2612.33953`, Nathaniel Craig).
- Generated dedicated `collections/scientific-integrity-audits.md` view for automated scientific-integrity audits.
- Upgraded `README.md` generator (`scripts/generate.py`) with a complete, categorized, newest-first sorted **Complete Catalog of AI Findings** section listing every single catalog entry with subject, date, kind, AI system, compact 4-dimension evidence badges, and primary source link.
- Added **Bulk Repositories & Multi-Result Collections** overview table in `README.md` and two new highlighted review-queue records:
  - `openai-ten-advances-2026` — OpenAI Astra *Ten advances in mathematics and theoretical computer science* (`openai/ten-proofs`).
  - `openai-exotic-four-spheres-2026` — OpenAI Dec 4, 2026 6-paper *Exotic four-spheres detected by Khovanov homology* cluster (smooth 4D Poincaré conjecture claim).
- Added regression test verifying that every catalog entry is linked inside `README.md`.

## [0.1.0] - 2026-12-25

### Added
- Initial structured database (`data/results/`, `data/problems/`, `data/sources/`, `data/queue/`) and JSON Schema 2020-12 contracts (`schemas/`).
- Populated **35** distinct substantiated catalog entries (**28** mathematics, **2** dedicated algorithms/computation, **5** scientific discovery), **7** Clay Millennium Prize authority records, **5** reference systems/benchmarks, **2** high-profile review queue detail pages, **1** archived cautionary rediscovery, and **57** verified sources.
- Audited all 6 mandatory first-pass leads: `openai/math` (pinned commit `25d68c0`), OpenAI forced Navier-Stokes claim (kept in review queue with Bastounis-Circelli-Hansen `arXiv:2610.08144` critique), Arithmetic Tensor Geometry (pinned commit `25d68c0`, date discrepancy and Comparator scope exclusion recorded), Planar Point Sets with Many Unit Distances (promoted to catalog with exact infinitely-many-n quantifier and LeanEval independent formalizations), Tencent Hunyuan `Hyra-results` (pinned commit `c418ac7`, open math separated from benchmark suites), and all 7 Clay Millennium Prize Problems.
- Reproducible Python 3.11+ offline toolchain (`scripts/build.py`, `scripts/validate.py`, `scripts/generate.py`, `scripts/audit_links.py`, `scripts/diff_catalog.py`, `scripts/queue.py`) with CSV formula-injection protection and deterministic byte-identical output.
- Comprehensive offline regression test suite (`tests/test_catalog.py`, `tests/test_queue.py`) and manual semantic review fixtures (`tests/manual-review-fixtures.md`).
- GitHub Issue Forms (`propose-result.yml`, `report-correction.yml`), PR template, and read-only CI / weekly link-audit workflows.
