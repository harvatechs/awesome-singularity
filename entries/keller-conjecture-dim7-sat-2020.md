# Resolution of Keller's Conjecture in Dimension 7 via SAT and DRAT Proofs

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `keller-conjecture-dim7-sat-2020`
- **Editorial location**: `catalog`
- **Kind / Domain**: `new-theorem` · `mathematics` (Discrete Geometry, Logic)
- **Evidence**: `published` · `full` · `independently-replayed` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2019-10` · publication `2020` · last checked `2026-12-25`

## What changed

Closed the final remaining dimension (d = 7) of Keller's 1930 cube-tiling conjecture using SAT solving paired with machine-checkable DRAT unsatisfiability proofs.

Resolves a 90-year-old discrete geometry conjecture completely with independently checkable automated-reasoning certificates.

## What was known

Keller's conjecture was known true for d <= 6 (Perron 1940) and false for d >= 8 (Lagarias-Shor 1992; Mackey 2002); only d = 7 remained open.

## Precise result

Proves that every face-to-face-free tiling of R^7 by congruent unit hypercubes must contain a pair of cubes sharing a complete (d-1)-dimensional face, by reducing the problem to three graphs (G_{7,3}, G_{7,4}, G_{7,6}) and verifying unsatisfiability of their SAT encodings with DRAT proof certificates.

**Novelty**: Settles the last open dimension (d = 7) of Keller's conjecture.

## What AI did

- **System**: SAT solver + DRAT proof checker (version: `IJCAR 2020 / arXiv v5`)
- **Documented AI roles**: automated-satisfiability-search, proof-certificate-generation

## What humans did

- **People**: Joshua Brakensiek, Marijn Heule, John Mackey, David E. Narvaez
- **Affiliations**: Carnegie Mellon University, Stanford University, Rochester Institute of Technology
- **Documented human roles**: graph-reduction, symmetry-breaking, encoding-and-audit

## What has been checked

- **Publication status**: `published`
- **Scope**: `full`
- **Formal evidence**: `independently-replayed`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

### Formal verification record

- **Commit / Reference**: `IJCAR 2020 / arXiv:1910.03740 v5`
- **Toolchain**: SAT + DRAT proof checker (dependencies: Standard DRAT verifier)
- **Target declaration**: `Unsatisfiability of G_{7,3}, G_{7,4}, G_{7,6} clique encodings`
- **Command / Pipeline**: `drat-trim verification of unsatisfiability proofs` (exit code `0`)
- **Scope note**: Verified in published literature; not re-executed locally in this review. (checked `2026-12-25`)

## What remains uncertain

Uses classical SAT automated reasoning rather than neural AI; relies on correctness of the human-authored graph reduction and symmetry breaking alongside DRAT checking.

- Symbolic SAT automated reasoning rather than neural/LLM discovery.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Resolves Keller's conjecture in dimension 7 via SAT encodings of G_{7,3}, G_{7,4}, G_{7,6} and DRAT proof certificates. | `supports` | [The Resolution of Keller's Conjecture](https://arxiv.org/abs/1910.03740) |

### Source locators

- **[The Resolution of Keller's Conjecture](https://arxiv.org/abs/1910.03740)** — Joshua Brakensiek, Marijn Heule, John Mackey, and David E. Narvaez (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1007/978-3-030-51074-9_4`, arXiv `1910.03740`, rev `IJCAR 2020 / arXiv v5 (2023-04-17)`). Locator: SAT encoding of G_{7,3}, G_{7,4}, G_{7,6} with DRAT unsatisfiability proofs.

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2019-10` | `first_disclosure` | `—` -> `2019-10` | Posted as arXiv:1910.03740. |
| `2020` | `publication` | `preprint` -> `published` | Published in IJCAR 2020 (Springer LNCS). |
