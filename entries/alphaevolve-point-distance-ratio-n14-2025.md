# Planar Point-Distance Ratio Bound for n = 14 Points

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `alphaevolve-point-distance-ratio-n14-2025`
- **Editorial location**: `catalog`
- **Kind / Domain**: `construction` · `mathematics` (Discrete Geometry)
- **Evidence**: `preprint` · `special-case` · `artifact-linked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2025-05-14` · publication `2025-06-16` · last checked `2026-12-25`

## What changed

Improves the minimum ratio of maximum to minimum pairwise distance for 14 points in the plane from sqrt(4.168) to approximately sqrt(4.165849767).

Refines a finite geometric optimization constant via evolutionary program search.

## What was known

sqrt(4.168) for n = 14 planar points.

## Precise result

Constructs a 14-point planar configuration achieving max-to-min pairwise distance ratio approximately sqrt(4.165849767), improving on the prior bound sqrt(4.168) (arXiv:2506.13131).

**Novelty**: Lowers the upper bound on the optimal ratio for n = 14.

## What AI did

- **System**: AlphaEvolve (version: `Gemini 2.0 Flash + Gemini 2.0 Pro ensemble`)
- **Documented AI roles**: evolutionary-code-mutation, geometric-optimization

## What humans did

- **People**: Alexander Novikov, Google DeepMind AlphaEvolve Team
- **Affiliations**: Google DeepMind
- **Documented human roles**: evaluator-design, verification

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `special-case`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `unassessed`
- **Lifecycle**: `current`

## What remains uncertain

Applies only to n = 14; preprint status.

- Finite special case n = 14.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Achieves distance ratio ~sqrt(4.165849767) for n = 14 points, improving on sqrt(4.168). | `supports` | [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) |

### Source locators

- **[AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)** — Alexander Novikov et al. (Google DeepMind) (`preprint`, `primary-originator`, checked `2026-12-25`, DOI `10.48550/arXiv.2506.13131`, arXiv `2506.13131`, rev `v1`). Locator: Main paper and Appendix B (4x4 complex matmul, 11D kissing number, Erdos minimum overlap).

### Related entries

- [`alphaevolve-heilbronn-triangle-n11-2025`](alphaevolve-heilbronn-triangle-n11-2025.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2025-06-16` | `publication` | `—` -> `preprint` | Reported in arXiv:2506.13131. |
