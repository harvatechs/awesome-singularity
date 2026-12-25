# 11-Dimensional Kissing Number Lower Bound K(11) >= 593

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `alphaevolve-kissing-number-11d-2025`
- **Editorial location**: `catalog`
- **Kind / Domain**: `construction` · `mathematics` (Discrete Geometry, Optimization)
- **Evidence**: `preprint` · `partial` · `artifact-linked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2025-05-14` · publication `2025-06-16` · last checked `2026-12-25`

## What changed

Constructs a valid configuration of 593 non-overlapping unit spheres touching a central unit sphere in R^11, improving the lower bound from 592.

Improves a longstanding discrete-geometry lower bound in dimension 11 via automated code evolution.

## What was known

K(11) >= 592 (previous best known lower bound in R^11).

## Precise result

Exhibits an explicit configuration of 593 non-overlapping unit spheres tangent to a central unit sphere in R^11, proving K(11) >= 593.

**Novelty**: Raises K(11) lower bound by 1 (592 -> 593).

## What AI did

- **System**: AlphaEvolve (version: `Gemini 2.0 Flash + Gemini 2.0 Pro ensemble`)
- **Documented AI roles**: evolutionary-code-mutation, geometric-packing-search

## What humans did

- **People**: Alexander Novikov, Google DeepMind AlphaEvolve Team
- **Affiliations**: Google DeepMind
- **Documented human roles**: evaluator-design, verification

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `unassessed`
- **Lifecycle**: `current`

## What remains uncertain

Lower bound only; does not determine the exact kissing number K(11).

- Lower bound only; exact K(11) remains open.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Establishes K(11) >= 593, improving the previous lower bound of 592. | `supports` | [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) |

### Source locators

- **[AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)** — Alexander Novikov et al. (Google DeepMind) (`preprint`, `primary-originator`, checked `2026-12-25`, DOI `10.48550/arXiv.2506.13131`, arXiv `2506.13131`, rev `v1`). Locator: Main paper and Appendix B (4x4 complex matmul, 11D kissing number, Erdos minimum overlap).

### Related entries

- [`alphaevolve-4x4-complex-matmul-2025`](alphaevolve-4x4-complex-matmul-2025.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2025-06-16` | `publication` | `announcement` -> `preprint` | Documented in arXiv:2506.13131. |
