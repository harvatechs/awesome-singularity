# Cap Set of Size 512 in F_3^8 and Admissible Set Lower Bound (FunSearch)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `funsearch-cap-set-f3-8-2023`
- **Editorial location**: `catalog`
- **Kind / Domain**: `construction` · `mathematics` (Combinatorics, Extremal Combinatorics)
- **Evidence**: `published` · `partial` · `artifact-linked` · `mixed` · lifecycle `current`
- **Dates**: first disclosed `2023-12-14` · publication `2023-12-14` · last checked `2026-12-25`

## What changed

Discovers a 512-element cap set in F_3^8 (beating 496) and improves the admissible-set asymptotic constant lower bound via LLM-guided program evolution.

Peer-reviewed Nature demonstration that evolving short, human-readable Python priority functions with an LLM can uncover new finite extremal combinatorial constructions.

## What was known

Previous best cap set in F_3^8 had size 496; prior admissible-set constant lower bound was gamma >= 2.2180.

## Precise result

Constructs an explicit cap set (no three points collinear) of size 512 in F_3^8, establishing c_8 >= 512 (previous best 496), and improves the lower bound on the admissible-set constant from gamma >= 2.2180 to gamma >= 2.2184 (best known upper bound remains gamma <= 2.756).

**Novelty**: Largest known cap set in F_3^8 (512) and improved admissible-set bound, expressed as inspectable priority-function programs.

## What AI did

- **System**: FunSearch (version: `Codey / PaLM 2-based evolutionary loop`)
- **Documented AI roles**: program-mutation-generation, heuristic-search

## What humans did

- **People**: Bernardino Romera-Paredes, Jordan S. Ellenberg, Omar Fawzi, Alhussein Fawzi, Pushmeet Kohli
- **Affiliations**: Google DeepMind, University of Wisconsin-Madison, Inria / ENS Lyon
- **Documented human roles**: problem-skeleton-design, evaluator-design, mathematical-analysis

## What has been checked

- **Publication status**: `published`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `mixed`
- **Lifecycle**: `current`

## What remains uncertain

Finite-dimension lower bound only; Ernest Davis (NYU, Jan 2024) confirmed the combinatorial validity while arguing the results reflect evolutionary genetic programming within human-engineered skeletons rather than autonomous LLM mathematical reasoning.

- Lower bound in dimension 8; does not settle the asymptotic cap-set constant.
- Independent assessment is mixed regarding how much credit belongs to the LLM versus genetic programming and human problem framing.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Establishes c_8 >= 512 in F_3^8 (beating 496) and admissible-set constant gamma >= 2.2184. | `supports` | [Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6) |
| Ernest Davis (NYU) confirms the combinatorial constructions are valid while critiquing overstated claims of autonomous LLM discovery. | `challenges` | [Critique of FunSearch claims on LLM mathematical discovery](https://cs.nyu.edu/~davise/papers/FunSearch.pdf) |

### Source locators

- **[Mathematical discoveries from program search with large language models](https://doi.org/10.1038/s41586-023-06924-6)** — Bernardino Romera-Paredes, Jordan S. Ellenberg, Omar Fawzi, Alhussein Fawzi et al. (`journal-paper`, `primary-originator`, checked `2026-12-25`, DOI `10.1038/s41586-023-06924-6`, rev `Nature 625(7995):468-475`). Locator: Cap set in F_3^8 (size 512), admissible sets (gamma >= 2.2184), online bin packing.
- **[Critique of FunSearch claims on LLM mathematical discovery](https://cs.nyu.edu/~davise/papers/FunSearch.pdf)** — Ernest Davis (New York University) (`critique`, `independent-scrutiny`, checked `2026-12-25`, rev `2024-01-07`). Locator: Full commentary confirming combinatorial validity while questioning LLM-discovery framing.

### Related entries

- [`funsearch-online-bin-packing-2023`](funsearch-online-bin-packing-2023.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2023-12-14` | `publication` | `—` -> `published` | Published online in Nature (print Jan 2024). |
| `2024-01-07` | `independent_assessment` | `unassessed` -> `mixed` | Added Ernest Davis independent commentary. |
