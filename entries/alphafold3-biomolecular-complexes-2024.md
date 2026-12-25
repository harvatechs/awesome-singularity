# AlphaFold 3 Joint Biomolecular Complex Structure Prediction

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `alphafold3-biomolecular-complexes-2024`
- **Editorial location**: `catalog`
- **Kind / Domain**: `scientific-prediction` · `science` (Structural Biology, Chemistry)
- **Evidence**: `published` · `partial` · `not-applicable` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2024-05-08` · publication `2024-05-08` · last checked `2026-12-25`

## What changed

Diffusion-based architecture predicting joint 3D structures of complexes containing proteins, nucleic acids, small-molecule ligands, and ions.

Extends AI structure prediction from single proteins to multi-modal biomolecular interactions.

## What was known

AlphaFold 2 / AlphaFold-Multimer and classical molecular docking tools.

## Precise result

Unified Pairformer and diffusion-module architecture predicting joint atomic coordinates of biomolecular complexes (protein-ligand, protein-nucleic acid, antibody-antigen) with substantially higher accuracy than specialized docking baselines.

**Novelty**: Single unified diffusion model covering proteins, DNA, RNA, ligands, and post-translational modifications.

## What AI did

- **System**: AlphaFold 3 (version: `Nature 2024 release`)
- **Documented AI roles**: joint-complex-structure-prediction

## What humans did

- **People**: Josh Abramson, Jonas Adler, Jack Dunger, Richard Evans, John Jumper, Demis Hassabis
- **Affiliations**: Google DeepMind, Isomorphic Labs
- **Documented human roles**: architecture-design, benchmark-evaluation

## What has been checked

- **Publication status**: `published`
- **Scope**: `partial`
- **Formal evidence**: `not-applicable`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

Computational prediction subject to stereochemical hallucinations in disordered regions; initial publication lacked open code/weights, drawing scientific reproducibility criticism.

- Prediction model only; subject to hallucinations and initial open-code/weights restrictions.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Predicts joint 3D structures of protein, nucleic acid, and small-molecule complexes. | `supports` | [Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w) |

### Source locators

- **[Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w)** — Josh Abramson et al. (Google DeepMind and Isomorphic Labs) (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1038/s41586-024-07487-w`, rev `Nature 630(8016):493-500`). Locator: Joint biomolecular complex structure prediction.

### Related entries

- [`alphafold2-protein-structure-2021`](alphafold2-protein-structure-2021.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2024-05-08` | `publication` | `—` -> `published` | Published in Nature 630:493-500. |
