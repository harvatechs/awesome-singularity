<div align="center">

# Awesome Singularity

**What has AI helped us discover, and how do we know?**

A primary-source-verified, machine-readable atlas of AI-assisted discoveries in mathematics, algorithms, and science — with proof artifacts, exact quantifiers, and a living record of independent scrutiny.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![CI](https://github.com/harvatechs/awesome-singularity/actions/workflows/ci.yml/badge.svg)](https://github.com/harvatechs/awesome-singularity/actions/workflows/ci.yml)
[![Link Audit](https://github.com/harvatechs/awesome-singularity/actions/workflows/link-audit.yml/badge.svg)](https://github.com/harvatechs/awesome-singularity/actions/workflows/link-audit.yml)
[![Catalog](https://img.shields.io/badge/catalog-35%20entries-0969da)](collections/browse-index.md)
[![Verified Sources](https://img.shields.io/badge/sources-57%20verified-2da44e)](collections/coverage-report.md)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776ab)](scripts/build.py)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Citeable: CFF](https://img.shields.io/badge/citation-CFF%201.2-informational)](CITATION.cff)

[Editor's Picks](#-editors-picks) · [Millennium Tracker](#-millennium-prize-tracker) · [Browse Index](collections/browse-index.md) · [Exports](#-machine-readable-exports) · [Methodology](docs/methodology.md) · [Contribute](#-contributing)

</div>

---

> **Scope note:** Here, *Singularity* names the study of accelerating scientific discovery — not a claim that superintelligence has arrived, and distinct from a mathematical singularity in a differential equation. Every Markdown view and export in this repository is deterministically generated from structured JSON under `data/`.

## Catalog Snapshot

Latest source check: **`2026-12-25`** (UTC) · Coverage span: **`2019–2026`** · Queue, reference, and archived entries are **never** counted as discoveries.

| Metric | Count | Notes |
| --- | ---: | --- |
| **Cataloged Contributions** | **35** | Distinct, primary-source-verified entries ([browse all](collections/browse-index.md)) |
| ↳ Mathematics | `28` | [Mathematics by Subject](collections/mathematics-by-subject.md) |
| ↳ Algorithms & Computation | `2` | [Algorithms & Computation](collections/algorithms-and-computation.md) |
| ↳ Scientific Discovery | `5` | [Scientific Discovery](collections/scientific-discovery.md) |
| Independently Replayed Proofs | `4` | Verified replay metadata (`exit_code == 0`, toolchain, scope) |
| Verified Sources | `57` | Primary artifacts, authority pages, and independent critiques |
| Review Queue Backlog | `7` | High-profile claims awaiting audit ([2 with review pages](#-highlighted-items-in-review-queue)) |
| Reference Systems & Benchmarks | `5` | [Research Systems & Benchmarks](collections/systems-and-benchmarks.md) |
| Archived Cautionary Records | `1` | Rediscoveries & withdrawn claims ([Timeline & Corrections](collections/timeline-and-corrections.md)) |

## Explore the Atlas

| Thematic Views | Subject & Reference Views | Standards & Logs |
| --- | --- | --- |
| [Editor's Picks](collections/editors-picks.md) | [Mathematics by Subject](collections/mathematics-by-subject.md) | [Editorial Methodology](docs/methodology.md) |
| [Millennium Prize Tracker](collections/millennium-prize-tracker.md) | [Algorithms & Computation](collections/algorithms-and-computation.md) | [Glossary](docs/glossary.md) |
| [Conjectures & Counterexamples](collections/conjectures-and-counterexamples.md) | [Scientific Discovery](collections/scientific-discovery.md) | [Research Log](docs/research-log.md) |
| [Bounds & Constructions](collections/bounds-and-constructions.md) | [Research Systems & Benchmarks](collections/systems-and-benchmarks.md) | [Coverage Report](collections/coverage-report.md) |
| [Proofs & Formalization](collections/proofs-and-formalization.md) | [Browse by Year, Field & System](collections/browse-index.md) | [Changelog](CHANGELOG.md) |
| [Timeline & Corrections](collections/timeline-and-corrections.md) | [Propose a Result](.github/ISSUE_TEMPLATE/propose-result.yml) | [Contributing Guide](CONTRIBUTING.md) |

## Evidence Model

Instead of compressing scientific reality into a single *solved* badge, every entry tracks **five independent evidence dimensions** (plus `editorial_location` separating `catalog` from `queue`, `reference`, and `archive`).

| Dimension | Controlled Values | What It Separates |
| --- | --- | --- |
| **Publication** | `announcement`, `manuscript`, `preprint`, `accepted`, `published` | Editorial venue vs. correctness |
| **Scope** | `full`, `partial`, `special-case`, `conditional` | Restricted families or lower bounds vs. unrestricted claims |
| **Formal evidence** | `none-reported`, `artifact-linked`, `author-checked`, `independently-replayed`, `not-applicable` | Bare proof links vs. audited independent replays |
| **Independent assessment** | `unassessed`, `supportive`, `mixed`, `challenged`, `refuted` | Author announcements vs. external scrutiny |
| **Lifecycle** | `current`, `corrected`, `superseded`, `withdrawn` | Active results vs. updated or retracted history |

## Editor's Picks

A diverse selection of well-sourced contributions with clear baselines, explicit attribution, and documented scrutiny. Disputed, challenged, withdrawn, or queue entries are automatically excluded by schema validation.

| Discovery | Subject & Date | Highlight | Primary Source |
| --- | --- | --- | --- |
| **[Disproof of Erdos's Planar Unit Distance Conjecture](entries/openai-unit-distance-disproof-2026.md)** | `Discrete Geometry`<br>`2026-05-19` | Refutes an 80-year-old Erdos discrete geometry conjecture using class-field towers and has multiple independent community Lean 4 formalizations. | [Planar Point Sets with Many Unit Distances](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf) |
| **[Erdos Problem #728: Logarithmic-Gap Factorial Divisibility](entries/erdos-728-factorial-divisibility-2026.md)** | `Number Theory`<br>`2026-01-04` | Landmark Lean-4-verified resolution of an open Erdos problem, paired with candid prior-method contextualization by Terence Tao. | [A Solution to Erdos Problem #728](https://arxiv.org/abs/2601.07421) |
| **[4x4 Complex Matrix Multiplication in 48 Scalar Multiplications](entries/alphaevolve-4x4-complex-matmul-2025.md)** | `Algebra`<br>`2025-05-14` | Beats Strassen's 56-year-old 4x4 matrix multiplication bound over characteristic 0 using an explicitly verifiable rank-48 complex scheme. | [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) |
| **[Complete Lean-Verified Classification of 22 Million Magma Equational Implications](entries/equational-theories-project-2024.md)** | `Algebra`<br>`2024-09-25` | Decides and formally verifies all 22 million implications among 4,694 magma equations in open-source Lean 4 with continuous integration. | [The Equational Theories Project: Advancing Collaborative Mathematical Research at Scale](https://arxiv.org/abs/2512.07087) |
| **[Cap Set of Size 512 in F_3^8 and Admissible Set Lower Bound (FunSearch)](entries/funsearch-cap-set-f3-8-2023.md)** | `Combinatorics`<br>`2023-12-14` | Peer-reviewed Nature construction of a 512-element cap set in F_3^8 via interpretable evolved programs, balanced by independent scrutiny of the AI's role. | [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) |
| **[Murmurations in Elliptic Curve Frobenius Traces](entries/murmurations-elliptic-curves-2022.md)** | `Number Theory`<br>`2022-04-21` | ML rank classifiers revealed a completely unexpected oscillation law in number theory that has since been replicated and proved analytically. | [Murmurations of Elliptic Curves](https://arxiv.org/abs/2204.10140) |
| **[Hyperbolic-Algebraic Knot Signature Theorem Guided by AI Saliency](entries/davies-knot-signature-slope-2021.md)** | `Topology`<br>`2021-12-01` | Clean, peer-reviewed proof of a new bridge between hyperbolic geometry and algebraic knot invariants discovered through ML feature attribution. | [Advancing mathematics by guiding human intuition with AI](https://doi.org/10.1038/s41586-021-04086-x) |
| **[Halicin: Deep-Learning-Guided Broad-Spectrum Antibiotic Discovery](entries/halicin-antibiotic-discovery-2020.md)** | `Biology`<br>`2020-02-20` | End-to-end experimental validation (in vitro and in vivo mouse models) of an AI-identified structurally distinct antibiotic. | [A Deep Learning Approach to Antibiotic Discovery](https://doi.org/10.1016/j.cell.2020.01.021) |
| **[Resolution of Keller's Conjecture in Dimension 7 via SAT and DRAT Proofs](entries/keller-conjecture-dim7-sat-2020.md)** | `Discrete Geometry`<br>`2019-10` | Closes the final open dimension of a 90-year-old discrete geometry conjecture with machine-checkable DRAT unsatisfiability certificates. | [The Resolution of Keller's Conjecture](https://arxiv.org/abs/1910.03740) |

## Millennium Prize Tracker

Official Clay Mathematics Institute status and prize awards are tracked separately from author announcements and require explicit CMI confirmation. See the [full seven-problem tracker](collections/millennium-prize-tracker.md).

| Problem | Official Clay Status | Prize Status | AI Review Status |
| --- | --- | --- | --- |
| [Birch and Swinnerton-Dyer Conjecture](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/) | `active` | `unclaimed` | Proposal(s) in review queue |
| [Hodge Conjecture](https://www.claymath.org/millennium/hodge-conjecture/) | `unsolved` | `unclaimed` | No qualifying AI contribution |
| [Navier-Stokes Existence and Smoothness](https://www.claymath.org/millennium/navier-stokes-equation/) | `active` | `unclaimed` | Proposal(s) in review queue |
| [P versus NP Problem](https://www.claymath.org/millennium/p-vs-np/) | `unsolved` | `unclaimed` | No qualifying AI contribution |
| [Poincare Conjecture](https://www.claymath.org/millennium/poincare-conjecture/) | `solved` | `awarded-declined` | No qualifying AI contribution |
| [Riemann Hypothesis](https://www.claymath.org/millennium/riemann-hypothesis/) | `active` | `unclaimed` | Proposal(s) in review queue |
| [Yang-Mills Existence and Mass Gap](https://www.claymath.org/millennium/yang-mills-the-maths-gap/) | `unsolved` | `unclaimed` | Proposal(s) in review queue |

## Highlighted Items in Review Queue

These high-profile claims are visibly tracked with primary sources and critiques, and are **excluded** from catalog discovery counts until independent scrutiny resolves open blockers.

| Claim Under Review | Subjects | Status Summary | Primary Source |
| --- | --- | --- | --- |
| **[Arithmetic Tensor Geometry (OpenAI Family 382 Anchor Preprint)](entries/openai-arithmetic-tensor-geometry-2026.md)** | Number Theory, Algebra | Anchor preprint of OpenAI Family 382 extending planar spectral functionals to simultaneous Archimedean and 2-adic tensor approximations; kept in review because general tensor bounds are excluded from the Lean Comparator. | [Primary source](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) |
| **[OpenAI Forced 3D Navier-Stokes Finite-Time Blowup Claim (Alternatives C & D)](entries/openai-navier-stokes-2026.md)** | PDEs, Analysis | OpenAI reports finite-time blowup for the forced 3D incompressible Navier-Stokes equations (Clay alternatives C and D) with a Lean 4 artifact; kept in review pending refereeing and resolution of documented NL-to-Lean mismatches. | [Primary source](https://openai.com/index/navier-stokes-solution/) |

## Research Queue Backlog

7 leads awaiting further primary audit or independent verification (excluded from discovery counts).

- [OpenAI mathematics repository (openai/math, commit 25d68c0)](https://github.com/openai/math) — Triage top high-impact families (e.g. 001, 002, 017, 087, 382, 385, 386) individually against prior literature and Comparator scope.
- [OpenAI Forced 3D Navier-Stokes Blowup Claim (Alternatives C & D)](https://openai.com/index/navier-stokes-solution/) ([review page](entries/openai-navier-stokes-2026.md)) — Track peer-review outcome, independent Lean replay of commit f9e8bc5, and resolution of Lemma 8.6 / 10.5 correspondence.
- [Arithmetic tensor geometry (OpenAI Family 382)](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) ([review page](entries/openai-arithmetic-tensor-geometry-2026.md)) — Audit the 7 companion Family 382 papers, verify primary Andrew Sutherland / Michael Rubinstein Lean replay logs, and compare against Tokuhiro Eto (arXiv:2612.39031).
- [Erdos Problem #401 Collaborative Human + AI Solution](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems) — Read the primary Lean file and erdosproblems.com/401 statement to confirm scope and attribution before promoting to catalog.
- [OpenAI Birch and Swinnerton-Dyer Rank Equality Claim (Family 386)](https://github.com/openai/math) — Inspect Family 386 manuscript and Lean files at commit 25d68c0 and verify independent replay logs.
- [Alpoge / Claude Riemann Hypothesis Lean Proof Claim (Nov 2026)](https://mathworld.wolfram.com/MillenniumPrizeProblems.html) — Locate and inspect primary Alpoge repository, statement equivalence, axioms used, and Mathlib verification logs.
- [OpenAI Yang-Mills Wightman Construction Assessment (Nov 2026)](https://mathworld.wolfram.com/MillenniumPrizeProblems.html) — Locate primary Yang-Mills Group report and OpenAI Lean submission to verify exact axioms and scope.

## How This Repository Works

Every Markdown view and data export is compiled offline from canonical JSON records under `data/`. No untrusted external proof code is ever executed.

```mermaid
flowchart LR
    A["data/ JSON<br/>results · problems · sources · queue"] --> B["scripts/validate.py<br/>Schema & Guardrails"]
    B --> C["scripts/generate.py<br/>Deterministic Builder"]
    C --> D["README.md<br/>collections/ · entries/"]
    C --> E["exports/<br/>JSON · CSV · BibTeX"]
    B --> F["tests/ & CI<br/>Offline Verification"]
```

## Machine-Readable Exports

| Export | Format | Contents |
| --- | --- | --- |
| [`exports/catalog.json`](exports/catalog.json) | JSON | Full structured records for all cataloged discoveries |
| [`exports/problems.json`](exports/problems.json) | JSON | Clay Millennium Prize authority tracker records |
| [`exports/catalog.csv`](exports/catalog.csv) | CSV | Flat spreadsheet-safe export (formula-injection protected) |
| [`exports/catalog.bib`](exports/catalog.bib) | BibTeX | Ready-to-use bibliography entries linked to primary sources |

## Quick Start (Offline Verification)

Requires Python 3.11+ with zero external runtime dependencies for building and testing:

```bash
# Validate schemas, citations, dates, URLs & rebuild all views/exports
python3 scripts/build.py

# Non-writing freshness check (enforced in CI)
python3 scripts/build.py --check

# Validate the research queue independently
python3 scripts/queue.py

# Check URL syntax & SSRF safety offline
python3 scripts/audit_links.py --dry-run

# Run the offline unit and regression test suite
python3 -m unittest discover -s tests -v
```

## Contributing

Contributions are reviewed against primary artifacts following [`docs/methodology.md`](docs/methodology.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md):

- **Propose a discovery:** open a [Propose a Result](.github/ISSUE_TEMPLATE/propose-result.yml) issue with exact quantifiers, prior baseline, and sourced AI/human roles.
- **Report an error or status change:** open a [Report a Correction](.github/ISSUE_TEMPLATE/report-correction.yml) issue with primary evidence.
- **Submit a PR:** edit records under `data/`, run `python3 scripts/build.py`, and confirm all CI checks pass.

## Citation

If you use this catalog or its structured exports in research or journalism, please cite both this repository ([`CITATION.cff`](CITATION.cff)) and the underlying primary sources.

```bibtex
@dataset{awesome_singularity_2026,
  title        = {Awesome Singularity: A Curated Atlas of AI-Assisted Discoveries},
  author       = {Awesome Singularity Contributors},
  year         = {2026},
  url          = {https://github.com/harvatechs/awesome-singularity},
  note         = {Source check date: 2026-12-25}
}
```

## Governance & License

[Code of Conduct](CODE_OF_CONDUCT.md) · [Security Policy](SECURITY.md) · [Changelog](CHANGELOG.md) · [Decisions](docs/decisions.md) · [MIT License](LICENSE)
