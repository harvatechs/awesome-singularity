# Murmurations in Elliptic Curve Frobenius Traces

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `murmurations-elliptic-curves-2022`
- **Editorial location**: `catalog`
- **Kind / Domain**: `computational-observation` · `mathematics` (Number Theory)
- **Evidence**: `published` · `full` · `none-reported` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2022-04-21` · publication `2024` · last checked `2026-12-25`

## What changed

Machine learning classifiers predicting elliptic curve rank uncovered unexpected rank-parity-dependent oscillations ('murmurations') in averaged Frobenius traces, sparking analytic proofs.

One of the clearest cases where supervised ML uncovered a genuinely unexpected phenomenon in pure number theory, subsequently proved analytically in the modular-form setting by Nina Zubrilina (2023) and extended by Sawin and Sutherland (2025).

## What was known

Classical Birch and Swinnerton-Dyer and Sato-Tate heuristics did not predict oscillations as a function of p/N(E).

## Precise result

Empirical discovery that for elliptic curves E/Q grouped by conductor N(E) in [X, 2X] and fixed algebraic rank (or root number +/-1), the average Frobenius trace E[a_p(E)] plotted against p/N(E) displays continuous, rank-parity-dependent oscillations ('murmurations').

**Novelty**: Identified an entirely new arithmetic oscillation phenomenon across L-functions and elliptic curves.

## What AI did

- **System**: Supervised ML rank classifiers (version: `unknown`)
- **Documented AI roles**: empirical-pattern-discovery, feature-importance-probing

## What humans did

- **People**: Yang-Hui He, Kyu-Hwan Lee, Thomas Oliver, Alexey Pozdnyakov
- **Affiliations**: London Institute for Mathematical Sciences, University of Connecticut, University of Westminster
- **Documented human roles**: dataset-curation, phenomenon-identification, subsequent-analytic-proofs

## What has been checked

- **Publication status**: `published`
- **Scope**: `full`
- **Formal evidence**: `none-reported`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

The 2022 paper was an empirical computational observation; rigorous analytic proofs were supplied later by human number theorists (Zubrilina 2023; Sawin & Sutherland 2025).

- Original 2022 discovery was empirical; analytic proofs were developed later by independent mathematicians.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| ML classifiers uncovered rank-dependent oscillations in averaged Frobenius traces a_p(E) across elliptic curves. | `supports` | [Murmurations of Elliptic Curves](https://arxiv.org/abs/2204.10140) |
| Independently replicated and analytically extended (citing Zubrilina arXiv:2310.07681) by Sawin and Sutherland (2025). | `supports` | [Murmurations for elliptic curves ordered by height](https://arxiv.org/abs/2504.12295) |

### Source locators

- **[Murmurations of Elliptic Curves](https://arxiv.org/abs/2204.10140)** — Yang-Hui He, Kyu-Hwan Lee, Thomas Oliver, and Alexey Pozdnyakov (`journal-paper`, `primary-originator`, checked `2026-12-25`, arXiv `2204.10140`, rev `Experimental Mathematics 2024`). Locator: Empirical ML discovery of Frobenius trace oscillations.
- **[Murmurations for elliptic curves ordered by height](https://arxiv.org/abs/2504.12295)** — Will Sawin and Andrew V. Sutherland (`preprint`, `independent-scrutiny`, checked `2026-12-25`, arXiv `2504.12295`, rev `v1`). Locator: Independent replication and analytic extension (also citing Zubrilina arXiv:2310.07681).

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2022-04-21` | `first_disclosure` | `—` -> `2022-04-21` | Posted as arXiv:2204.10140 (published in Experimental Mathematics, 2024). |
| `2025-04` | `independent_assessment` | `unassessed` -> `supportive` | Confirmed via independent analytic extensions (Zubrilina 2023; Sawin & Sutherland 2025). |
