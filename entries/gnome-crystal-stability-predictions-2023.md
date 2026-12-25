# GNoME Large-Scale DFT Inorganic Crystal Stability Predictions

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `gnome-crystal-stability-predictions-2023`
- **Editorial location**: `catalog`
- **Kind / Domain**: `scientific-prediction` · `science` (Materials Science, Chemistry)
- **Evidence**: `published` · `partial` · `not-applicable` · `challenged` · lifecycle `current`
- **Dates**: first disclosed `2023-11-29` · publication `2023-11-29` · last checked `2026-12-25`

## What changed

Graph-network active learning paired with DFT generated a massive catalog of predicted thermodynamically stable inorganic crystals, later challenged on experimental novelty and synthesizability.

Illustrates the crucial scientific boundary between large-scale DFT computational predictions and verified experimental materials discovery.

## What was known

Existing inorganic crystal databases (e.g., ICSD, Materials Project).

## Precise result

Uses graph neural networks in an active-learning loop with density functional theory (DFT) to predict large numbers of inorganic crystal structures lying below the convex hull of thermodynamic stability.

**Novelty**: Order-of-magnitude expansion in DFT-screened candidate crystal structures.

## What AI did

- **System**: GNoME (version: `Nature 2023`)
- **Documented AI roles**: crystal-candidate-generation, active-learning-filtering

## What humans did

- **People**: Amil Merchant, Simon Batzner, Samuel S. Schoenholz, Muratahan Aykol, Gowoon Cheon, Ekin Dogus Cubuk
- **Affiliations**: Google DeepMind, Google Research
- **Documented human roles**: dft-pipeline-design, independent-critical-appraisal

## What has been checked

- **Publication status**: `published`
- **Scope**: `partial`
- **Formal evidence**: `not-applicable`
- **Independent assessment**: `challenged`
- **Lifecycle**: `current`

## What remains uncertain

Strictly computational DFT stability predictions, NOT experimental synthesis; Cheetham & Seshadri (Chemistry of Materials, 2024) challenged the novelty, phase-transition treatment, and real-world utility of bulk DFT predictions.

- Computational DFT predictions, not experimentally synthesized materials.
- Challenged by independent materials chemists (Cheetham & Seshadri, Chem. Mater. 2024).

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Predicted a large-scale catalog of DFT-stable inorganic crystal structures via GNN active learning. | `supports` | [Scaling deep learning for materials discovery](https://doi.org/10.1038/s41586-023-06735-9) |
| Cheetham & Seshadri (2024) challenged the novelty, low-temperature phase-transition assumptions, and experimental synthesizability of bulk GNoME entries. | `challenges` | [Artificial Intelligence Driving Materials Discovery? Perspective on the Article: Scaling Deep Learning for Materials Discovery](https://doi.org/10.1021/acs.chemmater.4c00643) |

### Source locators

- **[Scaling deep learning for materials discovery](https://doi.org/10.1038/s41586-023-06735-9)** — Amil Merchant, Simon Batzner, Samuel S. Schoenholz, Muratahan Aykol, Gowoon Cheon, Ekin Dogus Cubuk (Google DeepMind) (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1038/s41586-023-06735-9`, rev `Nature 624(7990):80-85`). Locator: GNoME active-learning DFT crystal stability catalog.
- **[Artificial Intelligence Driving Materials Discovery? Perspective on the Article: Scaling Deep Learning for Materials Discovery](https://doi.org/10.1021/acs.chemmater.4c00643)** — Anthony K. Cheetham and Ram Seshadri (UC Santa Barbara / NUS) (`critique`, `independent-scrutiny`, checked `2026-12-25`, DOI `10.1021/acs.chemmater.4c00643`, rev `Chem. Mater. 36(8):3490-3495`). Locator: Evaluation of credibility, novelty, and experimental synthesizability of GNoME DFT predictions.

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2023-11-29` | `publication` | `—` -> `published` | Published in Nature 624:80-85. |
| `2024-04-08` | `independent_assessment` | `unassessed` -> `challenged` | Cheetham & Seshadri published critical perspective in Chemistry of Materials. |
