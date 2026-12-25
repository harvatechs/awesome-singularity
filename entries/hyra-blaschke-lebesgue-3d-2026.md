# Improved Certified Lower Bound for the 3D Blaschke-Lebesgue Problem

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `hyra-blaschke-lebesgue-3d-2026`
- **Editorial location**: `catalog`
- **Kind / Domain**: `bound` · `mathematics` (Geometry, Convex Geometry)
- **Evidence**: `manuscript` · `partial` · `artifact-linked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2026-08-17` · publication `2026-08-17` · last checked `2026-12-25`

## What changed

Raises the certified lower bound on Vol/w^3 for 3D bodies of constant width from 0.380799 to over 0.411040.

Reportedly closes 77.4% of the remaining gap toward the conjectured minimum volume (Meissner bodies) in the 3D Blaschke-Lebesgue problem.

## What was known

Nishioka (arXiv:2606.01754, 2026), lower bound 4*pi/33 ~ 0.380799.

## Precise result

Establishes a certified lower bound on the normalized volume Vol/w^3 of three-dimensional bodies of constant width w of (130838246407123 / 10^15) * pi > 0.411040473721188, improving on 4*pi/33 ~ 0.380799109526 (Nishioka, 2026).

**Novelty**: Raises the certified lower bound by ~0.03024.

## What AI did

- **System**: Hyra (version: `Hyra 1.0`)
- **Documented AI roles**: autonomous-bound-discovery, certificate-generation

## What humans did

- **People**: Hyra Team
- **Affiliations**: Tencent Hunyuan
- **Documented human roles**: agent-framework-design, artifact-release

## What has been checked

- **Publication status**: `manuscript`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `unassessed`
- **Lifecycle**: `current`

## What remains uncertain

Does not prove that Meissner bodies uniquely minimize volume; first-party unrefereed manuscript.

- Lower bound only; exact minimizer remains open.
- Certificate not independently replayed here.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Establishes certified lower bound (130838246407123/10^15)*pi > 0.411040 for 3D Blaschke-Lebesgue, improving Nishioka's 4*pi/33. | `supports` | [Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results); [Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md) |

### Source locators

- **[Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results)** — Tencent Hunyuan (Hyra Team) (`repository`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: README.md and docs/RESULTS.md at commit c418ac7.
- **[Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md)** — Tencent Hunyuan (Hyra Team) (`manuscript`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: Previous-best footnotes (a)-(n) and metric definitions.

### Related entries

- [`ref-hyra-benchmark-suite`](ref-hyra-benchmark-suite.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-08-17` | `first_disclosure` | `—` -> `2026-08-17` | Published in Tencent-Hunyuan/Hyra-results. |
