# Tightened Bounds for First and Second Autocorrelation Inequalities (Hyra)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `hyra-autocorrelation-inequalities-2026`
- **Editorial location**: `catalog`
- **Kind / Domain**: `bound` · `mathematics` (Analysis, Optimization)
- **Evidence**: `manuscript` · `partial` · `artifact-linked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2026-07-21` · publication `2026-07-21` · last checked `2026-12-25`

## What changed

Improves the numerical bounds on both the first autocorrelation constant C_1 (to 1.502850) and second autocorrelation ratio R (to 0.962901).

Advances two closely tracked continuous-analysis optimization benchmarks with checkable explicit function constructions.

## What was known

C_1 <= 1.502870 (TTT-Discover, Jan 2026) and R >= 0.962694 (SimpleTES, Apr 2026).

## Precise result

Lowers the upper bound on the first autocorrelation constant C_1 = max(f*f)/(int f)^2 from 1.502870 (TTT-Discover, arXiv:2601.16175) to 1.502850, and raises the lower bound on the second autocorrelation ratio R = ||f*f||_2^2 / (||f*f||_1 ||f*f||_inf) from 0.962694 (SimpleTES, arXiv:2604.19341) to 0.962901.

**Novelty**: Tightens both constants with explicit verifiable step/function artifacts.

## What AI did

- **System**: Hyra (version: `Hyra 1.0 / 2.0`)
- **Documented AI roles**: autonomous-function-optimization

## What humans did

- **People**: Hyra Team
- **Affiliations**: Tencent Hunyuan
- **Documented human roles**: metric-definition, artifact-release

## What has been checked

- **Publication status**: `manuscript`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `unassessed`
- **Lifecycle**: `current`

## What remains uncertain

Active public leaderboard bounds; later automated runs may supersede these constants.

- Active benchmark constants; exact extremal values remain open.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Improves C_1 from 1.502870 to 1.502850 and R from 0.962694 to 0.962901. | `supports` | [Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results); [Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md) |

### Source locators

- **[Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results)** — Tencent Hunyuan (Hyra Team) (`repository`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: README.md and docs/RESULTS.md at commit c418ac7.
- **[Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md)** — Tencent Hunyuan (Hyra Team) (`manuscript`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: Previous-best footnotes (a)-(n) and metric definitions.

### Related entries

- [`alphaevolve-erdos-minimum-overlap-2025`](alphaevolve-erdos-minimum-overlap-2025.md)
- [`ref-hyra-benchmark-suite`](ref-hyra-benchmark-suite.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-07-21` | `first_disclosure` | `—` -> `2026-07-21` | Published in Hyra-results. |
