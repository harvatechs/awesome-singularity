# AlphaFold 2 Atomic-Accuracy Monomer Protein Structure Prediction

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `alphafold2-protein-structure-2021`
- **Editorial location**: `catalog`
- **Kind / Domain**: `scientific-prediction` · `science` (Structural Biology, Physics)
- **Evidence**: `published` · `full` · `not-applicable` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2020-11-30` · publication `2021-07-15` · last checked `2026-12-25`

## What changed

Achieved near-experimental atomic accuracy for single-chain protein 3D structure prediction on CASP14 blind targets.

Transformed structural biology by enabling accurate in silico structure prediction across proteomes; widely replicated and experimentally corroborated.

## What was known

Pre-2020 homology modeling and template-free folding methods with substantially lower CASP accuracy.

## Precise result

Neural architecture integrating multiple sequence alignments, pairwise evolutionary representations, and equivariant geometric attention (Evoformer + Structure Module) achieving atomic-scale accuracy on CASP14 monomer protein structure prediction.

**Novelty**: First computational method regularly approaching experimental X-ray/cryo-EM accuracy on blind monomer targets.

## What AI did

- **System**: AlphaFold 2 (version: `Nature 2021 release`)
- **Documented AI roles**: 3d-structure-prediction

## What humans did

- **People**: John Jumper, Richard Evans, Alexander Pritzel, Tim Green, Demis Hassabis
- **Affiliations**: DeepMind, Seoul National University
- **Documented human roles**: architecture-design, casp14-blind-evaluation, experimental-benchmarking

## What has been checked

- **Publication status**: `published`
- **Scope**: `full`
- **Formal evidence**: `not-applicable`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

Computational prediction (not experimental determination); limited on intrinsically disordered regions, conformational dynamics, and multi-molecule complexes (later addressed by AlphaFold 3).

- Computational prediction; does not replace experimental structural determination for dynamics or complexes.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Achieved atomic-accuracy single-chain protein structure prediction validated on blind CASP14 targets. | `supports` | [Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) |

### Source locators

- **[Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2)** — John Jumper et al. (DeepMind) (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1038/s41586-021-03819-2`, rev `Nature 596(7873):583-589`). Locator: CASP14 monomer protein structure prediction.

### Related entries

- [`alphafold3-biomolecular-complexes-2024`](alphafold3-biomolecular-complexes-2024.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2021-07-15` | `publication` | `—` -> `published` | Published in Nature 596:583-589. |
