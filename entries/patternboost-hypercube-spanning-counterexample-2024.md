# PatternBoost Counterexample to 30-Year Hypercube Spanning Subgraph Conjecture

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `patternboost-hypercube-spanning-counterexample-2024`
- **Editorial location**: `catalog`
- **Kind / Domain**: `counterexample` · `mathematics` (Graph Theory, Combinatorics)
- **Evidence**: `preprint` · `full` · `none-reported` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2024-11-01` · publication `2024-11-01` · last checked `2026-12-25`

## What changed

Alternating classical local search with a small transformer refuted a 30-year-old conjecture on minimum-edge diameter-d spanning subgraphs of the d-cube and improved no-squares bounds.

Shows that small, single-GPU transformers coupled with classical local search can systematically produce new extremal constructions without frontier-scale compute.

## What was known

30-year-old d-cube diameter-d spanning subgraph conjecture and prior n = 33 no-squares records.

## Precise result

Using the PatternBoost local-search + makemore-transformer loop, constructs a counterexample to a 30-year-old conjecture on the minimum number of edges in a spanning subgraph of the d-dimensional hypercube having diameter d, and constructs a 160-edge n = 33 graph for the no-squares problem.

**Novelty**: Refutes the hypercube spanning subgraph conjecture and improves finite extremal graph bounds.

## What AI did

- **System**: PatternBoost (version: `makemore-based small transformer + local search`)
- **Documented AI roles**: elite-construction-generation, search-seeding

## What humans did

- **People**: Francois Charton, Jordan S. Ellenberg, Adam Zsolt Wagner, Geordie Williamson
- **Affiliations**: Meta FAIR, University of Wisconsin-Madison, University of Sydney
- **Documented human roles**: local-search-design, problem-selection, verification

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `full`
- **Formal evidence**: `none-reported`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

Produces finite constructions; general asymptotic theorems still require human mathematical extraction.

- Preprint status; finite constructions without formal proof assistant scripts.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Refutes a 30-year-old d-cube spanning subgraph conjecture and finds a 160-edge n=33 no-squares graph. | `supports` | [PatternBoost: Constructions in Mathematics with a Little Help from AI](https://arxiv.org/abs/2411.00566) |

### Source locators

- **[PatternBoost: Constructions in Mathematics with a Little Help from AI](https://arxiv.org/abs/2411.00566)** — Francois Charton, Jordan S. Ellenberg, Adam Zsolt Wagner, and Geordie Williamson (`preprint`, `primary-originator`, checked `2026-12-25`, DOI `10.48550/arXiv.2411.00566`, arXiv `2411.00566`, rev `v1`). Locator: Counterexample to 30-year d-cube spanning subgraph conjecture and no-squares n=33 (160 edges).

### Related entries

- [`wagner-combinatorial-counterexamples-2021`](wagner-combinatorial-counterexamples-2021.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2024-11-01` | `publication` | `—` -> `preprint` | Posted as arXiv:2411.00566. |
