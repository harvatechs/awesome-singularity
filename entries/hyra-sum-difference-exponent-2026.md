# Sum-Difference Exponent Supremum Settled at 2 (Hyra)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `hyra-sum-difference-exponent-2026`
- **Editorial location**: `catalog`
- **Kind / Domain**: `new-theorem` · `mathematics` (Combinatorics, Additive Combinatorics)
- **Evidence**: `preprint` · `full` · `artifact-linked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2026-07-29` · publication `2026-07-29` · last checked `2026-12-25`

## What changed

Settles the optimal sum-versus-difference exponent problem comparing |A+A| and |A-A|, proving the supremum is exactly 2 and is never attained.

Resolves an open additive combinatorics extremum question previously tracked through incremental lower-bound records (e.g., SimpleTES 1.14489, Hyra finite construction 1.21079).

## What was known

Open problem; prior computational search benchmarks tracked finite-set lower bounds up to 1.14489 (SimpleTES, arXiv:2604.19341).

## Precise result

For finite sets A, the sum-versus-difference exponent C(A) = log(|A+A|/|A|) / log(|A-A|/|A|) has supremum equal to 2, and this supremum is never attained by any finite set.

**Novelty**: Moves from finite-set lower-bound search to an exact asymptotic theorem determining the supremum (2) and non-attainment.

## What AI did

- **System**: Hyra (version: `Hyra 1.0`)
- **Documented AI roles**: autonomous-proof-search, conjecture-resolution

## What humans did

- **People**: Hyra Team
- **Affiliations**: Tencent Hunyuan
- **Documented human roles**: agent-framework-design, repository-curation

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `full`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `unassessed`
- **Lifecycle**: `current`

## What remains uncertain

First-party manuscript and proof artifact in Tencent-Hunyuan/Hyra-results; independent peer review is not yet documented.

- First-party originator artifact; independent mathematical refereeing has not been verified in this pass.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Hyra-results reports settling the sum-difference exponent problem with supremum exactly 2, never attained, with linked proof and arXiv artifact. | `supports` | [Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results); [Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md) |

### Source locators

- **[Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results)** — Tencent Hunyuan (Hyra Team) (`repository`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: README.md and docs/RESULTS.md at commit c418ac7.
- **[Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md)** — Tencent Hunyuan (Hyra Team) (`manuscript`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: Previous-best footnotes (a)-(n) and metric definitions.

### Related entries

- [`ref-hyra-benchmark-suite`](ref-hyra-benchmark-suite.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-07-29` | `first_disclosure` | `—` -> `2026-07-29` | Announced and published in Tencent-Hunyuan/Hyra-results. |
