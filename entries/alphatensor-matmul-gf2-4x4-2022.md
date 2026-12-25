# AlphaTensor Matrix Multiplication Schemes (4x4 over GF(2) in 47; 5x5 in 96)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `alphatensor-matmul-gf2-4x4-2022`
- **Editorial location**: `catalog`
- **Kind / Domain**: `algorithm` · `mathematics` (Algebra, Algorithms)
- **Evidence**: `published` · `special-case` · `artifact-linked` · `supportive` · lifecycle `superseded`
- **Dates**: first disclosed `2022-10-05` · publication `2022-10-05` · last checked `2026-12-25`

## What changed

Used deep reinforcement learning to discover a 47-multiplication 4x4 algorithm over GF(2) and a 96-multiplication 5x5 algorithm over arbitrary fields (the 5x5 bound was later beaten by symbolic flip graphs).

Demonstrated that RL game-playing agents can find verifiable algebraic algorithms; also sparked classical symbolic methods (Kauers-Moosbauer flip graphs) that rapidly improved on several AlphaTensor bounds.

## What was known

Strassen (1969): 49 multiplications for 4x4; prior best for 5x5 over arbitrary fields was 98.

## Precise result

Discovers explicit tensor decompositions achieving 47 scalar multiplications for 4x4 matrix multiplication over GF(2) (vs Strassen 49) and 96 multiplications for 5x5 over arbitrary ground fields (vs prior best 98), alongside improved schemes across >70 matrix formats.

**Novelty**: First improvement on 4x4 over GF(2) since Strassen (1969) and new 5x5 record at publication.

## What AI did

- **System**: AlphaTensor (version: `AlphaTensor (Nature 2022)`)
- **Documented AI roles**: reinforcement-learning-search, tensor-factorization

## What humans did

- **People**: Alhussein Fawzi, Matej Balog, Aja Huang, Thomas Hubert, Bernardino Romera-Paredes, David Silver, Demis Hassabis, Pushmeet Kohli
- **Affiliations**: DeepMind
- **Documented human roles**: game-formulation, training-pipeline, verification

## What has been checked

- **Publication status**: `published`
- **Scope**: `special-case`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `supportive`
- **Lifecycle**: `superseded`

## What remains uncertain

4x4 bound of 47 holds over GF(2), not characteristic 0; the 5x5 arbitrary-field bound (96) was superseded within two months by Kauers & Moosbauer (arXiv:2212.01175) reaching 95 without deep RL.

- 47-multiplication 4x4 result applies to GF(2) only.
- 5x5 and (4,4,5) records were superseded by Kauers & Moosbauer (arXiv:2212.01175).

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Achieved 47 multiplications for 4x4 over GF(2) and 96 for 5x5 over arbitrary fields. | `supports` | [Discovering faster matrix multiplication algorithms with reinforcement learning](https://doi.org/10.1038/s41586-022-05172-4) |
| Kauers & Moosbauer (Dec 2022) introduced symbolic flip graphs that lowered 5x5 to 95 multiplications without deep RL. | `context` | [Flip Graphs for Matrix Multiplication](https://arxiv.org/abs/2212.01175) |

### Source locators

- **[Discovering faster matrix multiplication algorithms with reinforcement learning](https://doi.org/10.1038/s41586-022-05172-4)** — Alhussein Fawzi et al. (DeepMind) (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1038/s41586-022-05172-4`, rev `Nature 610(7930):47-53`). Locator: Table 1 (4x4 mod 2 in 47; 5x5 arbitrary field in 96).
- **[Flip Graphs for Matrix Multiplication](https://arxiv.org/abs/2212.01175)** — Manuel Kauers and Jakob Moosbauer (`preprint`, `independent-scrutiny`, checked `2026-12-25`, arXiv `2212.01175`, rev `v1`). Locator: Symbolic flip-graph reduction of 5x5 matrix multiplication to 95 multiplications.

### Related entries

- [`alphaevolve-4x4-complex-matmul-2025`](alphaevolve-4x4-complex-matmul-2025.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2022-10-05` | `publication` | `—` -> `published` | Published in Nature. |
| `2022-12-02` | `lifecycle` | `current` -> `superseded` | 5x5 bound (96) superseded by Kauers & Moosbauer symbolic flip graph (95). |
