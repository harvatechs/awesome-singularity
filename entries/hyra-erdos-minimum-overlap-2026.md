# Erdos Minimum Overlap Constant Upper Bound C_5 <= 0.380859 (Hyra)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `hyra-erdos-minimum-overlap-2026`
- **Editorial location**: `catalog`
- **Kind / Domain**: `bound` · `mathematics` (Combinatorics, Analysis)
- **Evidence**: `manuscript` · `partial` · `artifact-linked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2026-07-21` · publication `2026-07-21` · last checked `2026-12-25`

## What changed

Lowers the upper bound on Erdos's minimum overlap constant C_5 to 0.380859, improving on SimpleTES (0.380868), TTT-Discover (0.380876), and AlphaEvolve (0.380924).

Current strongest documented upper bound in this catalog for Erdos's 1955 minimum overlap problem.

## What was known

SimpleTES (Apr 2026, arXiv:2604.19341): 0.380868; TTT-Discover (Jan 2026): 0.380876; AlphaEvolve (2025): 0.380924.

## Precise result

Constructs explicit step functions proving C_5 <= 0.380859 in Erdos's minimum overlap problem, improving on SimpleTES's 0.380868 (arXiv:2604.19341).

**Novelty**: Tightens C_5 upper bound by 0.000009.

## What AI did

- **System**: Hyra (version: `Hyra 1.0`)
- **Documented AI roles**: autonomous-function-optimization

## What humans did

- **People**: Hyra Team
- **Affiliations**: Tencent Hunyuan
- **Documented human roles**: artifact-release

## What has been checked

- **Publication status**: `manuscript`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `unassessed`
- **Lifecycle**: `current`

## What remains uncertain

Upper bound only (lower bound remains 0.379005 by White 2022); subject to further leaderboard updates.

- Active benchmark; certificate not independently replayed on this host.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Lowers Erdos minimum overlap constant C_5 to 0.380859, beating SimpleTES (0.380868). | `supports` | [Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results); [Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md); [SimpleTES: Evaluation-driven Scaling for Scientific Discovery](https://arxiv.org/abs/2604.19341) |

### Source locators

- **[Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results)** — Tencent Hunyuan (Hyra Team) (`repository`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: README.md and docs/RESULTS.md at commit c418ac7.
- **[Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md)** — Tencent Hunyuan (Hyra Team) (`manuscript`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: Previous-best footnotes (a)-(n) and metric definitions.
- **[SimpleTES: Evaluation-driven Scaling for Scientific Discovery](https://arxiv.org/abs/2604.19341)** — Ye et al. (`preprint`, `independent-scrutiny`, checked `2026-12-25`, arXiv `2604.19341`, rev `v1`). Locator: Erdos minimum overlap C_5 <= 0.380868.

### Related entries

- [`alphaevolve-erdos-minimum-overlap-2025`](alphaevolve-erdos-minimum-overlap-2025.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-07-21` | `first_disclosure` | `—` -> `2026-07-21` | Published in Hyra-results. |
