# Heilbronn Triangle Problem Lower Bound for n = 11 Points

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `alphaevolve-heilbronn-triangle-n11-2025`
- **Editorial location**: `catalog`
- **Kind / Domain**: `construction` · `mathematics` (Discrete Geometry)
- **Evidence**: `preprint` · `special-case` · `artifact-linked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2025-05-14` · publication `2025-06-16` · last checked `2026-12-25`

## What changed

Places 11 points in a unit-area triangle such that every triangle formed by three points has area at least 0.0365.

Improves a classic finite-n discrete geometry packing/area-avoidance benchmark.

## What was known

Prior best known lower bound for n = 11 in Heilbronn's triangle problem (exact prior figure requires Appendix B check of arXiv:2506.13131).

## Precise result

Constructs an explicit configuration of n = 11 points inside a unit-area triangle whose minimum triangle area among all triples is >= 0.0365 (arXiv:2506.13131).

**Novelty**: New explicit lower-bound configuration for n = 11.

## What AI did

- **System**: AlphaEvolve (version: `Gemini 2.0 Flash + Gemini 2.0 Pro ensemble`)
- **Documented AI roles**: evolutionary-code-mutation, point-configuration-search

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

Fixed finite size n = 11; does not change asymptotic Heilbronn exponents.

- Exact prior baseline constant from Appendix B.9 was not extracted verbatim in this pass.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Places 11 points in a unit-area triangle with minimum triple area >= 0.0365. | `supports` | [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) |

### Source locators

- **[AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)** — Alexander Novikov et al. (Google DeepMind) (`preprint`, `primary-originator`, checked `2026-12-25`, DOI `10.48550/arXiv.2506.13131`, arXiv `2506.13131`, rev `v1`). Locator: Main paper and Appendix B (4x4 complex matmul, 11D kissing number, Erdos minimum overlap).

### Related entries

- [`alphaevolve-kissing-number-11d-2025`](alphaevolve-kissing-number-11d-2025.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2025-06-16` | `publication` | `—` -> `preprint` | Reported in arXiv:2506.13131. |
