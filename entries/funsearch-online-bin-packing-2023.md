# Interpretable Online Bin Packing Priority Heuristics (FunSearch)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `funsearch-online-bin-packing-2023`
- **Editorial location**: `catalog`
- **Kind / Domain**: `algorithm` · `algorithms` (Algorithms, Optimization)
- **Evidence**: `published` · `partial` · `artifact-linked` · `mixed` · lifecycle `current`
- **Dates**: first disclosed `2023-12-14` · publication `2023-12-14` · last checked `2026-12-25`

## What changed

Evolved compact, human-readable priority functions for online bin packing that outperformed classical human-designed heuristics across standard benchmark distributions.

Demonstrates automated discovery of inspectable, generalizable algorithmic heuristics rather than opaque black-box policies.

## What was known

Classical First Fit and Best Fit online bin packing heuristics.

## Precise result

Discovers short Python priority scoring functions for online 1D bin packing that achieve lower excess-bin ratios than classical First Fit and Best Fit heuristics on OR-Library and Weibull distributions.

**Novelty**: Compact evolved priority functions outperforming classical baselines on tested distributions.

## What AI did

- **System**: FunSearch (version: `Codey / PaLM 2-based evolutionary loop`)
- **Documented AI roles**: program-mutation-generation

## What humans did

- **People**: Bernardino Romera-Paredes, Alhussein Fawzi, Pushmeet Kohli
- **Affiliations**: Google DeepMind
- **Documented human roles**: benchmark-evaluation, skeleton-design

## What has been checked

- **Publication status**: `published`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `mixed`
- **Lifecycle**: `current`

## What remains uncertain

Distribution-dependent empirical heuristic performance rather than improved worst-case competitive ratio proofs.

- Empirical heuristic benchmark improvement; does not improve worst-case competitive ratio.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Outperformed classical online bin packing heuristics across benchmark distributions via short evolved programs. | `supports` | [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) |
| Ernest Davis (NYU) notes the result is valid genetic programming within a human-engineered setup. | `challenges` | [Critique of FunSearch claims on LLM mathematical discovery](https://cs.nyu.edu/~davise/papers/FunSearch.pdf) |

### Source locators

- **[Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6)** — Bernardino Romera-Paredes, Jordan S. Ellenberg, Omar Fawzi, Alhussein Fawzi et al. (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1038/s41586-023-06924-6`, rev `Nature 625(7995):468-475`). Locator: Cap set in F_3^8 (size 512), admissible sets (gamma >= 2.2184), online bin packing.
- **[Critique of FunSearch claims on LLM mathematical discovery](https://cs.nyu.edu/~davise/papers/FunSearch.pdf)** — Ernest Davis (New York University) (`critique`, `independent-scrutiny`, checked `2026-12-25`, rev `2024-01-07`). Locator: Full commentary confirming combinatorial validity while questioning LLM-discovery framing.

### Related entries

- [`funsearch-cap-set-f3-8-2023`](funsearch-cap-set-f3-8-2023.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2023-12-14` | `publication` | `—` -> `published` | Published in Nature. |
