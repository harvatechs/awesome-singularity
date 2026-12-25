# AlphaProof (IMO 2024 Formal Reasoning Benchmark)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `ref-alphaproof`
- **Editorial location**: `reference`
- **Kind / Domain**: `system-benchmark` · `systems` (Automated Reasoning, Formal Verification)
- **Evidence**: `published` · `context` · `author-checked` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2024-07-25` · publication `2025-11-12` · last checked `2026-12-25`

## What changed

Reinforcement-learning formal prover in Lean that solved 3 of 5 non-geometry IMO 2024 problems (combined 28/42 silver-medal level with AlphaGeometry 2). Reference benchmark only.

Demonstrated test-time RL scaling for formal competition mathematics in Lean.

## What was known

Prior automated formal provers solved few or no IMO-level non-geometry problems.

## Precise result

AlphaZero-inspired RL prover in Lean trained on auto-formalized statements with test-time RL; solved IMO 2024 P1, P2, and P6 (combined 28/42 with AlphaGeometry 2's P4, one point below the 29-point gold cutoff).

**Novelty**: First formal prover to reach silver-medal standard on IMO competition problems.

## What AI did

- **System**: AlphaProof (version: `Nature 2025/2026`)
- **Documented AI roles**: formal-proof-search, test-time-rl

## What humans did

- **People**: Google DeepMind AlphaProof Team
- **Affiliations**: Google DeepMind
- **Documented human roles**: statement-formalization, system-design

## What has been checked

- **Publication status**: `published`
- **Scope**: `context`
- **Formal evidence**: `author-checked`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

Competition benchmark only (not counted as open research discovery); required human formalization of IMO problem statements and 2-3 days of compute.

- Benchmark score only; excluded from discovery counts.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Solved 3 of 5 non-geometry IMO 2024 problems in Lean for a combined 28/42 silver-medal-level score. | `supports` | [Olympiad-level formal mathematical reasoning with reinforcement learning (AlphaProof)](https://doi.org/10.1038/s41586-025-09833-y) |

### Source locators

- **[Olympiad-level formal mathematical reasoning with reinforcement learning (AlphaProof)](https://doi.org/10.1038/s41586-025-09833-y)** — Google DeepMind (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1038/s41586-025-09833-y`, rev `Nature 651(8106):607-613`). Locator: IMO 2024 formal reasoning benchmark (28/42 silver-medal level combined with AlphaGeometry 2).

### Related entries

- [`ref-alphageometry`](ref-alphageometry.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2024-07-25` | `first_disclosure` | `—` -> `2024-07-25` | IMO 2024 result announced. |
| `2025-11-12` | `publication` | `announcement` -> `published` | Published online in Nature. |
