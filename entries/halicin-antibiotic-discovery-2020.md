# Halicin: Deep-Learning-Guided Broad-Spectrum Antibiotic Discovery

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `halicin-antibiotic-discovery-2020`
- **Editorial location**: `catalog`
- **Kind / Domain**: `experimental-discovery` · `science` (Biology, Chemistry)
- **Evidence**: `published` · `full` · `not-applicable` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2020-02-20` · publication `2020-02-20` · last checked `2026-12-25`

## What changed

A graph neural network screened chemical libraries and identified halicin (SU-3327), a structurally distinct molecule experimentally confirmed to kill drug-resistant bacteria in vitro and in mice.

Milestone experimental scientific discovery where AI prediction was paired directly with wet-lab and in vivo validation.

## What was known

Conventional similarity-based chemical screening limited to known antibiotic scaffolds.

## Precise result

Trained a message-passing neural network on E. coli growth-inhibition data and screened the Drug Repurposing Hub, identifying halicin (SU-3327), which was experimentally validated in vitro against broad-spectrum pathogens (including M. tuberculosis and carbapenem-resistant Enterobacteriaceae) and in mouse infection models (C. difficile and pan-resistant A. baumannii).

**Novelty**: Identified a repurposed kinase inhibitor (SU-3327) with a structurally distinct antibacterial mechanism (proton motive force disruption).

## What AI did

- **System**: Chemprop (directed message-passing neural network) (version: `Stokes et al. (Cell 2020)`)
- **Documented AI roles**: virtual-screening, activity-prediction

## What humans did

- **People**: Jonathan M. Stokes, Kevin Yang, Kyle Swanson, Wengong Jin, James J. Collins
- **Affiliations**: MIT, Broad Institute, McMaster University
- **Documented human roles**: assay-generation, wet-lab-validation, animal-model-testing, mechanism-elucidation

## What has been checked

- **Publication status**: `published`
- **Scope**: `full`
- **Formal evidence**: `not-applicable`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

Preclinical (in vitro and mouse models), not an approved human clinical drug; repurposed existing compound rather than de novo synthesis.

- Preclinical experimental validation; not an approved clinical therapeutic.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Identified halicin via deep learning screening and validated antibacterial efficacy in vitro and in mouse models. | `supports` | [A Deep Learning Approach to Antibiotic Discovery](https://doi.org/10.1016/j.cell.2020.01.021) |

### Source locators

- **[A Deep Learning Approach to Antibiotic Discovery](https://doi.org/10.1016/j.cell.2020.01.021)** — Jonathan M. Stokes, Kevin Yang, Kyle Swanson, Wengong Jin, James J. Collins et al. (MIT / Broad Institute) (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1016/j.cell.2020.01.021`, rev `Cell 180(4):688-702.e13`). Locator: Discovery and in vitro / mouse validation of halicin (SU-3327).

### Related entries

- [`abaucin-antibiotic-discovery-2023`](abaucin-antibiotic-discovery-2023.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2020-02-20` | `publication` | `—` -> `published` | Published in Cell 180(4):688-702.e13. |
