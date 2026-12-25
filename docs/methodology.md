# Editorial Methodology

[Back to README](../README.md) · [Glossary](glossary.md) · [Research Log](research-log.md)

## 1. Unit of inclusion

Every record in `data/results/` represents a **distinct, testable contribution** rather than a lab press release, model launch, or benchmark leaderboard score. Inclusion in the `catalog` requires:
- A public primary artifact (journal paper, preprint, manuscript, repository, or formal proof file).
- A precise, checkable claim preserving exact quantifiers, dimensions, domain, assumptions, and constants.
- An identifiable, sourced AI role separated from human roles.
- A documented comparison against prior work and remaining limitations.
- A dated source check in UTC (`YYYY-MM-DD`).

## 2. Independent evidence dimensions

Awesome Singularity never compresses scientific status into a single "solved" flag or confidence percentage. Every result records six independent dimensions:

| Dimension | Controlled Values | Rule |
| --- | --- | --- |
| `editorial_location` | `queue`, `catalog`, `archive`, `reference` | Only `catalog` counts toward discovery totals. |
| `publication` | `announcement`, `manuscript`, `preprint`, `accepted`, `published`, `unknown` | Tracks editorial venue separately from mathematical correctness. |
| `scope` | `full`, `partial`, `special-case`, `conditional`, `context`, `unknown` | A restricted family or lower bound cannot be labeled `full` for an unrestricted problem. |
| `formal_evidence` | `unknown`, `none-reported`, `artifact-linked`, `author-checked`, `independently-replayed`, `not-applicable` | `independently-replayed` requires documented replay metadata (`exit_code == 0`, toolchain, target, scope). |
| `independent_assessment` | `unassessed`, `supportive`, `mixed`, `challenged`, `refuted` | A second AI reading never counts as independent scientific evidence. |
| `lifecycle` | `current`, `corrected`, `superseded`, `withdrawn` | Disputed or withdrawn records stay visible with warnings and are barred from Editor's Picks. |

## 3. Deduplication & attribution

- Deduplicate by normalized DOI, versionless arXiv ID, stable problem ID, theorem scope, provenance family, and normalized aliases.
- Preprints and their published journal versions belong to one record with dated lifecycle updates in `history`.
- Bulk repositories (`openai/math`, `Hyra-results`) are inventoried by pinned commit and split into distinct testable contributions rather than equating manuscript count with discovery count.
- Never assign authorship to a model from institutional affiliation alone, and keep `system_version` set to `"unknown"` when unsourced.

## 4. Formal verification & safety

- Never execute untrusted submitted code or external research artifacts on the maintainer host.
- Statement equivalence (whether the formalized Lean/Coq statement matches the natural-language theorem) is tracked separately from kernel type-checking acceptance.
- Clay Millennium Prize status and prize awards are tracked strictly from official Clay Mathematics Institute authority records.
