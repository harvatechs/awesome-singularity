<div align="center">

# Awesome Singularity

**What has AI helped us discover, and how do we know?**

A primary-source-verified, machine-readable atlas of AI-assisted discoveries in mathematics, algorithms, science, and automated scientific-integrity auditing — with proof artifacts, exact quantifiers, and a living record of independent scrutiny.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![CI](https://github.com/harvatechs/awesome-singularity/actions/workflows/ci.yml/badge.svg)](https://github.com/harvatechs/awesome-singularity/actions/workflows/ci.yml)
[![Link Audit](https://github.com/harvatechs/awesome-singularity/actions/workflows/link-audit.yml/badge.svg)](https://github.com/harvatechs/awesome-singularity/actions/workflows/link-audit.yml)
[![Catalog](https://img.shields.io/badge/catalog-40%20entries-0969da)](collections/browse-index.md)
[![Verified Sources](https://img.shields.io/badge/sources-66%20verified-2da44e)](collections/coverage-report.md)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776ab)](scripts/build.py)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Citeable: CFF](https://img.shields.io/badge/citation-CFF%201.2-informational)](CITATION.cff)

[Trends](#-macro-trajectory-open-math-problems--research-output) · [Editor's Picks](#-editors-picks) · [All Findings](#-complete-catalog-of-ai-findings) · [Commentary](#-public-discourse--commentary) · [Millennium Tracker](#-millennium-prize-tracker) · [Exports](#-machine-readable-exports) · [Methodology](docs/methodology.md) · [Contribute](#-contributing)

</div>

---

> **Scope note:** Here, *Singularity* names the study of accelerating scientific discovery — not a claim that superintelligence has arrived, and distinct from a mathematical singularity in a differential equation. Every Markdown view and export in this repository is deterministically generated from structured JSON under `data/`.

## Catalog Snapshot

Latest source check: **`2026-12-27`** (UTC) · Coverage span: **`2019–2026`** · Queue, reference, and archived entries are **never** counted as discoveries.

| Metric | Count | Notes |
| --- | ---: | --- |
| **Cataloged Contributions** | **40** | Distinct, primary-source-verified entries ([view full tables](#-complete-catalog-of-ai-findings)) |
| ↳ Mathematics | `28` | [Mathematics by Subject](collections/mathematics-by-subject.md) (12 theorems/proofs/conjectures · 16 bounds/constructions/observations) |
| ↳ Algorithms & Computation | `2` | [Algorithms & Computation](collections/algorithms-and-computation.md) |
| ↳ Scientific Discovery & Physics | `7` | [Scientific Discovery](collections/scientific-discovery.md) (biology, materials, M-theory, lattice QFT) |
| ↳ Scientific Integrity & Audits | `3` | [Scientific Integrity Audits](collections/scientific-integrity-audits.md) (automated PRNG, image & data audits) |
| Independently Replayed Proofs | `4` | Verified replay metadata (`exit_code == 0`, toolchain, scope) |
| Verified Sources | `66` | Primary artifacts, authority pages, and independent critiques |
| Review Queue Backlog | `9` | High-profile claims awaiting audit ([4 with review pages](#-highlighted-items-in-review-queue)) |
| Reference Systems & Benchmarks | `5` | [Research Systems & Benchmarks](collections/systems-and-benchmarks.md) |
| Archived Cautionary Records | `1` | Rediscoveries & withdrawn claims ([Timeline & Corrections](collections/timeline-and-corrections.md)) |

## Explore the Atlas

| Thematic Views | Subject & Reference Views | Standards & Logs |
| --- | --- | --- |
| [Complete Catalog Tables](#-complete-catalog-of-ai-findings) | [Mathematics by Subject](collections/mathematics-by-subject.md) | [Editorial Methodology](docs/methodology.md) |
| [Editor's Picks](collections/editors-picks.md) | [Algorithms & Computation](collections/algorithms-and-computation.md) | [Glossary](docs/glossary.md) |
| [Millennium Prize Tracker](collections/millennium-prize-tracker.md) | [Scientific Discovery](collections/scientific-discovery.md) | [Research Log](docs/research-log.md) |
| [Conjectures & Counterexamples](collections/conjectures-and-counterexamples.md) | [Scientific Integrity Audits](collections/scientific-integrity-audits.md) | [Coverage Report](collections/coverage-report.md) |
| [Bounds & Constructions](collections/bounds-and-constructions.md) | [Research Systems & Benchmarks](collections/systems-and-benchmarks.md) | [Changelog](CHANGELOG.md) |
| [Proofs & Formalization](collections/proofs-and-formalization.md) | [Browse by Year, Field & System](collections/browse-index.md) | [Contributing Guide](CONTRIBUTING.md) |
| [Timeline & Corrections](collections/timeline-and-corrections.md) | [Propose a Result](.github/ISSUE_TEMPLATE/propose-result.yml) | [Report a Correction](.github/ISSUE_TEMPLATE/report-correction.yml) |

## Evidence Model

Instead of compressing scientific reality into a single *solved* badge, every entry tracks **five independent evidence dimensions** (plus `editorial_location` separating `catalog` from `queue`, `reference`, and `archive`).

| Dimension | Controlled Values | What It Separates |
| --- | --- | --- |
| **Publication** | `announcement`, `manuscript`, `preprint`, `accepted`, `published` | Editorial venue vs. correctness |
| **Scope** | `full`, `partial`, `special-case`, `conditional` | Restricted families or lower bounds vs. unrestricted claims |
| **Formal evidence** | `none-reported`, `artifact-linked`, `author-checked`, `independently-replayed`, `not-applicable` | Bare proof links vs. audited independent replays |
| **Independent assessment** | `unassessed`, `supportive`, `mixed`, `challenged`, `refuted` | Author announcements vs. external scrutiny |
| **Lifecycle** | `current`, `corrected`, `superseded`, `withdrawn` | Active results vs. updated or retracted history |

## Macro Trajectory: Open Math Problems & Research Output

> **Context note:** The third-party charts below illustrate broader public tracking of open mathematical problems, preprint volume, and macro AI indicators. Because external trackers apply broader inclusion criteria than this repository, their counts differ from Awesome Singularity's strictly audited catalog totals.

### Cumulative Major Open Math Problems Solved (1880–2026)

![Cumulative Major Open Math Problems Solved (1880–2026)](assets/math-problems-solved-1880-2026.png)

### AI-Resolved Math Problems Over Time (2025–2026)

![Resolved problems solved with AI, over time (VibeMathed dataset snapshot 2026-08-06)](assets/ai-resolved-math-problems-2025-2026.jpg)
*Source: VibeMathed dataset (CC BY 4.0), snapshot `2026-08-06` (`n = 373` resolved entries of 509: 185 AI-discovered, 124 AI co-developed, 63 AI-assisted).* 

### arXiv Mathematics Papers per Month (1992–2026)

![arXiv mathematics papers per month (1992–2026)](assets/arxiv-math-papers-per-month-1992-2026.jpg)

### Broader Macro Indicators (Singularity Index)

![Singularity Index macro indicator dashboard](assets/singularity-index-2026.jpg)

## Public Discourse & Commentary

> **Editorial note:** Social-media posts are archived here solely as historical context for public reaction to accelerating AI-assisted research — they are **never** treated as scientific evidence or independent proof verification.

| Date | Post | Context |
| --- | --- | --- |
| `2026-12-04` | <img src="assets/tweet-elon-musk-welcome-to-singularity-dec4.png" alt="Elon Musk Dec 4 post quoting Jeff Tang: Welcome to the Singularity" width="420"> | **Elon Musk (`@elonmusk`)** quoting `@jefftangx` (*"Welcome to the Singularity"*), highlighting cyber-incident and post-2000 math-problem charts. |
| `2026-12-14` | <img src="assets/tweet-elon-musk-we-are-in-singularity-dec14.png" alt="Elon Musk Dec 14 post quoting Peter Diamandis: We are in the Singularity" width="420"> | **Elon Musk (`@elonmusk`)** quoting `@PeterDiamandis` and `@marcportermagee` (*"We are in the Singularity"*), reacting to AI math progress. |
| `2026-12-25` | <img src="assets/tweet-elon-musk-2027-dsi-dec25.jpg" alt="Elon Musk Dec 25 post on digital superintelligence in 2027" width="420"> | **Elon Musk (`@elonmusk`)** reacting to a Max Tegmark interview clip (`@0xqinshi`), predicting digital superintelligence in 2027. |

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

## Complete Catalog of AI Findings

All **40** cataloged contributions, categorized by domain and type and sorted newest-first (`first_disclosure` descending, stable ID tie-break). Queue, reference, and archived records are tracked separately below.

Jump to: [Mathematics — Proofs & Conjectures (12)](#mathematics--theorems-proofs-conjectures--counterexamples) · [Mathematics — Bounds & Constructions (16)](#mathematics--bounds-constructions--numerical-observations) · [Algorithms & Computation (2)](#algorithms--computation) · [Scientific Discovery & Physics (7)](#scientific-discovery--theoretical-physics) · [Scientific Integrity & Audits (3)](#scientific-integrity--automated-literature-audits)

### Mathematics — Theorems, Proofs, Conjectures & Counterexamples

| # | Finding | Subject | Date | Type | AI System | Evidence (`pub · scope · formal · review`) | Source |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 1 | **[Petty's Equilateral-Set Conjecture Settled in Dimension 5](entries/hyra-petty-equilateral-dim5-2026.md)** | `Discrete Geometry` | `2026-11-02` | `new-theorem` | Hyra | `manuscript` · `special-case` · `none` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 2 | **[Counterexample to Unrestricted Yau Circle-Action Conjecture in Dimension 7](entries/hyra-yau-circle-action-dim7-2026.md)** | `Geometry` | `2026-11-02` | `counterexample` | Hyra | `manuscript` · `partial` · `none` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 3 | **[Sum-Difference Exponent Supremum Settled at 2 (Hyra)](entries/hyra-sum-difference-exponent-2026.md)** | `Combinatorics` | `2026-07-29` | `new-theorem` | Hyra | `preprint` · `full` · `artifact` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 4 | **[Disproof of Erdos's Planar Unit Distance Conjecture](entries/openai-unit-distance-disproof-2026.md)** | `Discrete Geometry` | `2026-05-19` | `counterexample` | Unnamed internal OpenAI model | `manuscript` · `full` · `replayed ✓` · `supportive` | [manuscript](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf) |
| 5 | **[Erdos Problem #729: Factorial Divisibility Ignoring Small Primes](entries/erdos-729-factorial-divisibility-variant-2026.md)** | `Number Theory` | `2026-01-08` | `new-proof` | GPT-5.2 Pro + Aristotle | `announcement` · `full` · `author-chk` · `supportive` | [database](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems) |
| 6 | **[Erdos Problem #728: Logarithmic-Gap Factorial Divisibility](entries/erdos-728-factorial-divisibility-2026.md)** | `Number Theory` | `2026-01-04` | `new-proof` | GPT-5.2 Pro + Aristotle | `preprint` · `full` · `replayed ✓` · `supportive` | [preprint](https://arxiv.org/abs/2601.07421) |
| 7 | **[PatternBoost Counterexample to 30-Year Hypercube Spanning Subgraph Conjecture](entries/patternboost-hypercube-spanning-counterexample-2024.md)** | `Graph Theory` | `2024-11-01` | `counterexample` | PatternBoost | `preprint` · `full` · `none` · `supportive` | [preprint](https://arxiv.org/abs/2411.00566) |
| 8 | **[Complete Lean-Verified Classification of 22 Million Magma Equational Implications](entries/equational-theories-project-2024.md)** | `Algebra` | `2024-09-25` | `formalization` | Vampire, Prover9-Mace4, Z3, e... | `preprint` · `full` · `replayed ✓` · `supportive` | [preprint](https://arxiv.org/abs/2512.07087) |
| 9 | **[Hypercube Decompositions for Kazhdan-Lusztig Combinatorial Invariance](entries/davies-kazhdan-lusztig-hypercube-2021.md)** | `Algebra` | `2021-12-01` | `conjecture` | Graph Neural Network + attrib... | `published` · `partial` · `none` · `supportive` | [journal](https://doi.org/10.1038/s41586-021-04086-x) |
| 10 | **[Hyperbolic-Algebraic Knot Signature Theorem Guided by AI Saliency](entries/davies-knot-signature-slope-2021.md)** | `Topology` | `2021-12-01` | `new-theorem` | Supervised neural network + g... | `published` · `full` · `none` · `supportive` | [journal](https://doi.org/10.1038/s41586-021-04086-x) |
| 11 | **[Neural-Network Counterexamples to Five Combinatorial and Graph Conjectures](entries/wagner-combinatorial-counterexamples-2021.md)** | `Graph Theory` | `2021-04-29` | `counterexample` | Deep Cross-Entropy Method RL | `preprint` · `full` · `none` · `supportive` | [preprint](https://arxiv.org/abs/2104.14516) |
| 12 | **[Resolution of Keller's Conjecture in Dimension 7 via SAT and DRAT Proofs](entries/keller-conjecture-dim7-sat-2020.md)** | `Discrete Geometry` | `2019-10` | `new-theorem` | SAT solver + DRAT proof checker | `published` · `full` · `replayed ✓` · `supportive` | [journal](https://arxiv.org/abs/1910.03740) |

### Mathematics — Bounds, Constructions & Numerical Observations

| # | Finding | Subject | Date | Type | AI System | Evidence (`pub · scope · formal · review`) | Source |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 1 | **[Improved Uniform L^p Coefficient for the Beurling-Ahlfors Transform](entries/hyra-beurling-ahlfors-lp-2026.md)** | `Analysis` | `2026-08-19` | `bound` | Hyra | `manuscript` · `partial` · `none` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 2 | **[Improved Logarithmic Exponent for Commutators Close to the Identity](entries/hyra-commutators-near-identity-2026.md)** | `Algebra` | `2026-08-19` | `bound` | Hyra | `manuscript` · `partial` · `none` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 3 | **[Reduced Critical Counting Exponent for Partial Hadamard Matrices](entries/hyra-partial-hadamard-exponent-2026.md)** | `Combinatorics` | `2026-08-19` | `bound` | Hyra | `manuscript` · `partial` · `none` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 4 | **[Improved Certified Lower Bound for the 3D Blaschke-Lebesgue Problem](entries/hyra-blaschke-lebesgue-3d-2026.md)** | `Geometry` | `2026-08-17` | `bound` | Hyra | `manuscript` · `partial` · `artifact` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 5 | **[Tightened Bounds for First and Second Autocorrelation Inequalities (Hyra)](entries/hyra-autocorrelation-inequalities-2026.md)** | `Analysis` | `2026-07-21` | `bound` | Hyra | `manuscript` · `partial` · `artifact` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 6 | **[Erdos Minimum Overlap Constant Upper Bound C_5 <= 0.380859 (Hyra)](entries/hyra-erdos-minimum-overlap-2026.md)** | `Combinatorics` | `2026-07-21` | `bound` | Hyra | `manuscript` · `partial` · `artifact` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 7 | **[100 Geometric Shape-in-Shape Packing Records (Erich Friedman's Packing Center)](entries/hyra-packing-center-records-2026.md)** | `Discrete Geometry` | `2026-07-21` | `construction` | Hyra | `announcement` · `partial` · `artifact` · `supportive` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 8 | **[High-Precision Numerical Discovery of Unstable Self-Similar Fluid Singularities](entries/pinn-unstable-fluid-singularities-2025.md)** | `PDEs` | `2025-09-17` | `computational-observation` | Multi-stage Physics-Informed... | `preprint` · `partial` · `none` · `supportive` | [preprint](https://arxiv.org/abs/2509.14185) |
| 9 | **[4x4 Complex Matrix Multiplication in 48 Scalar Multiplications](entries/alphaevolve-4x4-complex-matmul-2025.md)** | `Algebra` | `2025-05-14` | `algorithm` | AlphaEvolve | `preprint` · `special-case` · `artifact` · `supportive` | [preprint](https://arxiv.org/abs/2506.13131) |
| 10 | **[Erdos Minimum Overlap Constant Upper Bound C_5 <= 0.380924 (Superseded)](entries/alphaevolve-erdos-minimum-overlap-2025.md)** | `Combinatorics` | `2025-05-14` | `bound` | AlphaEvolve | `preprint` · `partial` · `artifact` · `supportive` | [preprint](https://arxiv.org/abs/2506.13131) |
| 11 | **[Heilbronn Triangle Problem Lower Bound for n = 11 Points](entries/alphaevolve-heilbronn-triangle-n11-2025.md)** | `Discrete Geometry` | `2025-05-14` | `construction` | AlphaEvolve | `preprint` · `special-case` · `artifact` · `unassessed` | [preprint](https://arxiv.org/abs/2506.13131) |
| 12 | **[11-Dimensional Kissing Number Lower Bound K(11) >= 593](entries/alphaevolve-kissing-number-11d-2025.md)** | `Discrete Geometry` | `2025-05-14` | `construction` | AlphaEvolve | `preprint` · `partial` · `artifact` · `unassessed` | [preprint](https://arxiv.org/abs/2506.13131) |
| 13 | **[Planar Point-Distance Ratio Bound for n = 14 Points](entries/alphaevolve-point-distance-ratio-n14-2025.md)** | `Discrete Geometry` | `2025-05-14` | `construction` | AlphaEvolve | `preprint` · `special-case` · `artifact` · `unassessed` | [preprint](https://arxiv.org/abs/2506.13131) |
| 14 | **[Cap Set of Size 512 in F_3^8 and Admissible Set Lower Bound (FunSearch)](entries/funsearch-cap-set-f3-8-2023.md)** | `Combinatorics` | `2023-12-14` | `construction` | FunSearch | `published` · `partial` · `artifact` · `mixed` | [journal](https://doi.org/10.1038/s41586-023-06924-6) |
| 15 | **[AlphaTensor Matrix Multiplication Schemes (4x4 over GF(2) in 47; 5x5 in 96)](entries/alphatensor-matmul-gf2-4x4-2022.md)** | `Algebra` | `2022-10-05` | `algorithm` | AlphaTensor | `published` · `special-case` · `artifact` · `supportive` | [journal](https://doi.org/10.1038/s41586-022-05172-4) |
| 16 | **[Murmurations in Elliptic Curve Frobenius Traces](entries/murmurations-elliptic-curves-2022.md)** | `Number Theory` | `2022-04-21` | `computational-observation` | Supervised ML rank classifiers | `published` · `full` · `none` · `supportive` | [journal](https://arxiv.org/abs/2204.10140) |

### Algorithms & Computation

| # | Finding | Subject | Date | Type | AI System | Evidence (`pub · scope · formal · review`) | Source |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 1 | **[Exact Distance Certification for 165 Non-CSS Quantum Stabilizer Codes (hyqec)](entries/hyqec-non-css-stabilizer-distances-2026.md)** | `Quantum Computing` | `2026-11-03` | `algorithm` | Hyra 2.0 -> hyqec | `manuscript` · `partial` · `author-chk` · `unassessed` | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| 2 | **[Interpretable Online Bin Packing Priority Heuristics (FunSearch)](entries/funsearch-online-bin-packing-2023.md)** | `Algorithms` | `2023-12-14` | `algorithm` | FunSearch | `published` · `partial` · `artifact` · `mixed` | [journal](https://doi.org/10.1038/s41586-023-06924-6) |

### Scientific Discovery & Theoretical Physics

| # | Finding | Subject | Date | Type | AI System | Evidence (`pub · scope · formal · review`) | Source |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 1 | **[Hamiltonian Formulation of Chiral Lattice Gauge Theories](entries/openai-chiral-lattice-gauge-2026.md)** | `Theoretical Physics` | `2026-12-21` | `new-theorem` | OpenAI Frontier Model | `preprint` · `partial` · `none` · `unassessed` | [preprint](https://arxiv.org/abs/2612.33953) |
| 2 | **[A Frontier de Sitter Model in M Theory](entries/openai-frontier-de-sitter-m-theory-2026.md)** | `Theoretical Physics` | `2026-12-18` | `scientific-prediction` | OpenAI Frontier Model | `preprint` · `conditional` · `artifact` · `mixed` | [preprint](https://arxiv.org/abs/2612.30255) |
| 3 | **[AlphaFold 3 Joint Biomolecular Complex Structure Prediction](entries/alphafold3-biomolecular-complexes-2024.md)** | `Structural Biology` | `2024-05-08` | `scientific-prediction` | AlphaFold 3 | `published` · `partial` · `n/a` · `supportive` | [journal](https://doi.org/10.1038/s41586-024-07487-w) |
| 4 | **[GNoME Large-Scale DFT Inorganic Crystal Stability Predictions](entries/gnome-crystal-stability-predictions-2023.md)** | `Materials Science` | `2023-11-29` | `scientific-prediction` | GNoME | `published` · `partial` · `n/a` · `challenged` | [journal](https://doi.org/10.1038/s41586-023-06735-9) |
| 5 | **[Abaucin: Narrow-Spectrum Antibiotic Targeting Acinetobacter baumannii](entries/abaucin-antibiotic-discovery-2023.md)** | `Biology` | `2023-05-25` | `experimental-discovery` | Message-passing neural network | `published` · `full` · `n/a` · `supportive` | [journal](https://doi.org/10.1038/s41589-023-01349-8) |
| 6 | **[AlphaFold 2 Atomic-Accuracy Monomer Protein Structure Prediction](entries/alphafold2-protein-structure-2021.md)** | `Structural Biology` | `2020-11-30` | `scientific-prediction` | AlphaFold 2 | `published` · `full` · `n/a` · `supportive` | [journal](https://doi.org/10.1038/s41586-021-03819-2) |
| 7 | **[Halicin: Deep-Learning-Guided Broad-Spectrum Antibiotic Discovery](entries/halicin-antibiotic-discovery-2020.md)** | `Biology` | `2020-02-20` | `experimental-discovery` | Chemprop | `published` · `full` · `n/a` · `supportive` | [journal](https://doi.org/10.1016/j.cell.2020.01.021) |

### Scientific Integrity & Automated Literature Audits

> Automated anomaly reports identify reproducible data or image discrepancies as screening leads for human review; they do **not** establish author intent or misconduct.

| # | Finding | Subject | Date | Type | AI System | Evidence (`pub · scope · formal · review`) | Source |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 1 | **[Automated Detection of Seeded PRNG Data in 500 Published Papers (Blacklight Science)](entries/blacklight-rng-data-audit-2026.md)** | `Scientific Integrity` | `2026-12-10` | `computational-observation` | Blacklight Automated PRNG Scr... | `announcement` · `partial` · `none` · `mixed` | [critique](https://blacklight.science/posts/papers-report-rng-data/) |
| 2 | **[Audit Science: Automated Forensic & Adversarial Auditing of Scientific Literature](entries/audit-science-literature-auditor-2026.md)** | `Scientific Integrity` | `2026` | `algorithm` | Audit Science | `manuscript` · `partial` · `artifact` · `unassessed` | [database](https://audit.science/) |
| 3 | **[Duped: Low-Cost Automated Detection of Reused & Transformed Scientific Images](entries/rtrd-duped-image-audit-2026.md)** | `Scientific Integrity` | `2026` | `computational-observation` | Duped Automated Image Auditor | `announcement` · `partial` · `none` · `unassessed` | [announcement](https://rtrd.dev/duped/) |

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
| **[OpenAI Exotic Four-Spheres / Smooth 4D Poincare Conjecture Disproof Claim](entries/openai-exotic-four-spheres-2026.md)** | Topology, Geometry | Six-paper preprint release in openai/math (anchored by the 177-page 'Exotic four-spheres detected by Khovanov homology') claiming to construct smooth homotopy 4-spheres not diffeomorphic to S^4, which would refute the smooth 4D Poincare conjecture. Kept in review queue pending expert refereeing and independent Lean verification. | [Primary source](https://github.com/openai/math/tree/main/preprints) |
| **[OpenAI Forced 3D Navier-Stokes Finite-Time Blowup Claim (Alternatives C & D)](entries/openai-navier-stokes-2026.md)** | PDEs, Analysis | OpenAI reports finite-time blowup for the forced 3D incompressible Navier-Stokes equations (Clay alternatives C and D) with a Lean 4 artifact; kept in review pending refereeing and resolution of documented NL-to-Lean mismatches. | [Primary source](https://openai.com/index/navier-stokes-solution/) |
| **[OpenAI Astra: Ten Advances in Mathematics and Theoretical Computer Science](entries/openai-ten-advances-2026.md)** | Combinatorics, Geometry, Algebra, Theoretical Computer Science | OpenAI released a curated package of 10 claimed advances in mathematics and theoretical computer science produced by its internal Astra model, paired with Lean 4 formalizations at openai/ten-proofs. Kept in review queue pending per-problem statement-equivalence checks, prior-art audits, and independent replay logs. | [Primary source](https://openai.com/index/ten-advances-in-mathematics/) |

## Bulk Repositories & Multi-Result Collections

Large multi-paper drops and collaborative ecosystems are indexed separately below so individual claims can be audited without inflating discovery totals.

| Collection | Scope / Contents | Verification Status | Link |
| --- | --- | --- | --- |
| **OpenAI `openai/math` Preprints** | 756 manuscripts across 381 families (commit `25d68c0`), incl. the 6-paper [Exotic Four-Spheres](entries/openai-exotic-four-spheres-2026.md) drop and [Family 382](entries/openai-arithmetic-tensor-geometry-2026.md) | Raw research data; ~42% formalized in Lean; audited per claim | [preprints](https://github.com/openai/math/tree/main/preprints) |
| **OpenAI Astra — Ten Advances (`openai/ten-proofs`)** | 10 named problems: sphere packing (Cohn-Elkies LP), binary/spherical codes, non-sofic groups, Connes rigidity, permanent circuit complexity, quantum parallel repetition, CVP, Ehrhart conjecture, multicolor Ramsey, extremal graph degeneracy ([review page](entries/openai-ten-advances-2026.md)) | Lean 4 certificates linked; queued for per-problem statement-equivalence audit | [blog](https://openai.com/index/ten-advances-in-mathematics/) · [Lean](https://github.com/openai/ten-proofs) |
| **Tencent Hunyuan `Hyra-results`** | 11 standalone open-math results already cataloged above plus HYM140 benchmark suite ([reference](entries/ref-hyra-benchmark-suite.md)) | Apache-2.0 repo (commit `c418ac7`); open math separated from benchmarks | [repository](https://github.com/Tencent-Hunyuan/Hyra-results) |
| **Erdos Problems AI Contributions Wiki** | Community ledger of AI-assisted and collaborative Erdos problem resolutions and rediscoveries ([reference](entries/ref-erdos-problems-ecosystem.md)) | Mixed (`#728` replayed, `#729` cataloged, `#333` archived rediscovery, `#401` queued) | [wiki](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems) |

## Research Queue Backlog

9 leads awaiting further primary audit or independent verification (excluded from discovery counts).

- [OpenAI mathematics repository (openai/math, commit 25d68c0)](https://github.com/openai/math) — Triage top high-impact families (e.g. 001, 002, 017, 087, 382, 385, 386) individually against prior literature and Comparator scope.
- [OpenAI Forced 3D Navier-Stokes Blowup Claim (Alternatives C & D)](https://openai.com/index/navier-stokes-solution/) ([review page](entries/openai-navier-stokes-2026.md)) — Track peer-review outcome, independent Lean replay of commit f9e8bc5, and resolution of Lemma 8.6 / 10.5 correspondence.
- [Arithmetic tensor geometry (OpenAI Family 382)](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) ([review page](entries/openai-arithmetic-tensor-geometry-2026.md)) — Audit the 7 companion Family 382 papers, verify primary Andrew Sutherland / Michael Rubinstein Lean replay logs, and compare against Tokuhiro Eto (arXiv:2612.39031).
- [Erdos Problem #401 Collaborative Human + AI Solution](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems) — Read the primary Lean file and erdosproblems.com/401 statement to confirm scope and attribution before promoting to catalog.
- [OpenAI Birch and Swinnerton-Dyer Rank Equality Claim (Family 386)](https://github.com/openai/math) — Inspect Family 386 manuscript and Lean files at commit 25d68c0 and verify independent replay logs.
- [Alpoge / Claude Riemann Hypothesis Lean Proof Claim (Nov 2026)](https://mathworld.wolfram.com/MillenniumPrizeProblems.html) — Locate and inspect primary Alpoge repository, statement equivalence, axioms used, and Mathlib verification logs.
- [OpenAI Yang-Mills Wightman Construction Assessment (Nov 2026)](https://mathworld.wolfram.com/MillenniumPrizeProblems.html) — Locate primary Yang-Mills Group report and OpenAI Lean submission to verify exact axioms and scope.
- [OpenAI Astra: Ten Advances in Mathematics & TCS (openai/ten-proofs)](https://openai.com/index/ten-advances-in-mathematics/) ([review page](entries/openai-ten-advances-2026.md)) — Split and audit the 10 individual proofs in github.com/openai/ten-proofs (sphere packing, codes, non-sofic groups, Connes rigidity, permanent, quantum parallel repetition, CVP, Ehrhart, Ramsey, extremal graphs).
- [OpenAI Exotic Four-Spheres / Smooth 4D Poincare Claim (6-paper cluster)](https://github.com/openai/math/tree/main/preprints) ([review page](entries/openai-exotic-four-spheres-2026.md)) — Track independent topologist reviews, Khovanov/skein lasagna module checks, and Lean 4 formalization verification logs.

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
  note         = {Source check date: 2026-12-27}
}
```

## Governance & License

[Code of Conduct](CODE_OF_CONDUCT.md) · [Security Policy](SECURITY.md) · [Changelog](CHANGELOG.md) · [Decisions](docs/decisions.md) · [MIT License](LICENSE)
