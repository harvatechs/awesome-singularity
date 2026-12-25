# AlphaGeometry and AlphaGeometry 2 (Olympiad Geometry Benchmarks)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `ref-alphageometry`
- **Editorial location**: `reference`
- **Kind / Domain**: `system-benchmark` · `systems` (Geometry, Automated Reasoning)
- **Evidence**: `published` · `context` · `author-checked` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2024-01-17` · publication `2024-01-17` · last checked `2026-12-25`

## What changed

Neuro-symbolic Euclidean geometry provers trained on synthetic proofs, reaching 83% on historical IMO geometry problems (AG2). Reference benchmark only.

Demonstrates synthetic-data neuro-symbolic theorem proving at Olympiad gold-medalist level.

## What was known

Wu's method solved 10/30 on IMO-AG-30; AG1 reached 53% on the broader 25-year set.

## Precise result

AlphaGeometry (Nature 2024) solved 25/30 IMO-AG-30 problems without human demonstrations; AlphaGeometry 2 (arXiv:2502.03544) solved 83% of the past 25 years of IMO geometry problems and solved IMO 2024 P4 in 19 seconds post-formalization.

**Novelty**: Synthetic proof generation paired with fast symbolic deduction engines.

## What AI did

- **System**: AlphaGeometry / AlphaGeometry 2 (version: `AG1 (2024) / AG2 v3 (2025)`)
- **Documented AI roles**: auxiliary-construction-generation, symbolic-deduction

## What humans did

- **People**: Trieu H. Trinh, Yuri Chervonyi, Google DeepMind Team
- **Affiliations**: Google DeepMind, New York University
- **Documented human roles**: symbolic-engine-design, benchmark-formalization

## What has been checked

- **Publication status**: `published`
- **Scope**: `context`
- **Formal evidence**: `author-checked`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

Olympiad benchmark only (excluded from discovery counts); relies on formalization interface.

- Benchmark system only; excluded from discovery counts.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| AlphaGeometry solved 25/30 IMO-AG-30 problems; AlphaGeometry 2 reached 83% on 25 years of IMO geometry. | `supports` | [Solving olympiad geometry without human demonstrations](https://doi.org/10.1038/s41586-023-06747-5); [Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2](https://arxiv.org/abs/2502.03544) |

### Source locators

- **[Solving olympiad geometry without human demonstrations](https://doi.org/10.1038/s41586-023-06747-5)** — Trieu H. Trinh et al. (Google DeepMind and NYU) (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1038/s41586-023-06747-5`, rev `Nature 625(7995):476-482`). Locator: 25/30 IMO-AG-30 benchmark problems.
- **[Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2](https://arxiv.org/abs/2502.03544)** — Yuri Chervonyi et al. (Google DeepMind) (`preprint`, `primary-originator`, checked `2026-12-25`, arXiv `2502.03544`, rev `v3 (2025-12-08)`). Locator: 83% historical IMO geometry benchmark; IMO 2024 P4 solved in 19s.

### Related entries

- [`ref-alphaproof`](ref-alphaproof.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2024-01-17` | `publication` | `—` -> `published` | AlphaGeometry published in Nature. |
| `2025-02-05` | `last_revised` | `—` -> `2025-12-08` | AlphaGeometry 2 posted (v3 Dec 8, 2025). |
