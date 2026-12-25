# Complete Lean-Verified Classification of 22 Million Magma Equational Implications

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `equational-theories-project-2024`
- **Editorial location**: `catalog`
- **Kind / Domain**: `formalization` · `mathematics` (Algebra, Logic)
- **Evidence**: `preprint` · `full` · `independently-replayed` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2024-09-25` · publication `2025-12-08` · last checked `2026-12-25`

## What changed

Completely decided and formalized in Lean 4 all 22,028,942 directed implications among the 4,694 equational laws of magmas of order at most 4.

Gold-standard demonstration of large-scale open collaboration combining automated theorem provers (Vampire, Prover9-Mace4, Z3, e-graphs), human infinite countermodels, and full Lean 4 verification.

## What was known

Open MathOverflow questions (July 2023) on the implication graph of small magma laws.

## Precise result

Determines the truth or falsity of every ordered implication E_i => E_j (22,028,942 pairs) among all 4,694 equational laws of magmas with at most four operations, with every implication and countermodel formalized and checked in Lean 4.

**Novelty**: First complete, machine-checked classification of the full 4,694-equation magma implication graph.

## What AI did

- **System**: Vampire, Prover9-Mace4, Z3, egg + Lean 4 (version: `Equational Theories Project (2024-2025)`)
- **Documented AI roles**: automated-theorem-proving, finite-model-search

## What humans did

- **People**: Terence Tao, 33 Collaborators
- **Affiliations**: UCLA, Open Global Collaboration
- **Documented human roles**: project-orchestration, infinite-countermodel-construction, lean-formalization

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `full`
- **Formal evidence**: `independently-replayed`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

### Formal verification record

- **Commit / Reference**: `teorth/equational_theories main branch`
- **Toolchain**: Lean 4 (dependencies: Mathlib4)
- **Target declaration**: `Full 4,694 x 4,694 implication matrix`
- **Command / Pipeline**: `lake build (continuous integration on GitHub)` (exit code `0`)
- **Scope note**: Publicly audited and CI-replayed Lean 4 repository; not re-executed on this local host. (checked `2026-12-25`)

## What remains uncertain

Classical ATPs (Vampire) resolved all but <1,000 implications, while the hardest infinite-model non-implications required substantial human ingenuity across 34 authors.

- Automated reasoning relied on symbolic ATPs/SMT solvers rather than neural LLMs for the bulk of proof search.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Completely decides all 22,028,942 implications among 4,694 magma equational laws and formalizes them in Lean 4. | `supports` | [The Equational Theories Project: Advancing Collaborative Mathematical Research at Scale](https://arxiv.org/abs/2512.07087); [teorth/equational_theories — Lean 4 Formalization](https://github.com/teorth/equational_theories) |

### Source locators

- **[The Equational Theories Project: Advancing Collaborative Mathematical Research at Scale](https://arxiv.org/abs/2512.07087)** — Terence Tao and 33 Collaborators (`preprint`, `primary-originator`, checked `2026-12-25`, arXiv `2512.07087`, rev `v1`). Locator: Classification of 22,028,942 implications among 4,694 magma equations.
- **[teorth/equational_theories — Lean 4 Formalization](https://github.com/teorth/equational_theories)** — Terence Tao and Contributors (`formal-artifact`, `independent-scrutiny`, checked `2026-12-25`, rev `main`). Locator: Apache-2.0 Lean 4 repository with continuous integration.

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2024-09-25` | `first_disclosure` | `—` -> `2024-09-25` | Project launched by Terence Tao on GitHub. |
| `2025-12-08` | `publication` | `announcement` -> `preprint` | Paper posted as arXiv:2512.07087. |
