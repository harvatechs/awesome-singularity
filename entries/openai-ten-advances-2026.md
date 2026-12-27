# OpenAI Astra: Ten Advances in Mathematics and Theoretical Computer Science

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `openai-ten-advances-2026`
- **Editorial location**: `queue`
- **Kind / Domain**: `bulk-catalog` · `mathematics` (Combinatorics, Geometry, Algebra, Theoretical Computer Science)
- **Evidence**: `announcement` · `partial` · `artifact-linked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2026` · publication `2026` · last checked `2026-12-27`

## What changed

OpenAI released a curated package of 10 claimed advances in mathematics and theoretical computer science produced by its internal Astra model, paired with Lean 4 formalizations at openai/ten-proofs. Kept in review queue pending per-problem statement-equivalence checks, prior-art audits, and independent replay logs.

Represents a concentrated multi-domain release pairing natural-language claims with machine-checkable Lean 4 formalizations rather than benchmark scores.

## What was known

Each of the 10 problems carries its own distinct literature baseline (e.g., Cohn-Elkies LP, Gromov-Weiss soficity question 1999, Connes 1980/1982 rigidity conjecture, Valiant permanent complexity).

## Precise result

Covers 10 named problems across mathematics and TCS: (1) high-dimensional sphere packing / asymptotic strength of the Cohn-Elkies linear program, (2) binary and spherical codes, (3) non-sofic groups, (4) Connes's Rigidity Conjecture (von Neumann algebras / property (T) groups), (5) arithmetic circuit complexity of the permanent, (6) quantum parallel repetition, (7) closest vector problem (lattices), (8) Ehrhart's volume conjecture, (9) multicolor Ramsey numbers, and (10) compactness and degeneracy in extremal graph theory. Accompanied by Lean 4 proofs in github.com/openai/ten-proofs.

**Novelty**: First public OpenAI package bundling 10 standalone named open-problem claims with dedicated zero-sorry Lean 4 proof repositories.

## What AI did

- **System**: Astra (internal OpenAI model) (version: `unknown`)
- **Documented AI roles**: proof-discovery, lean4-formalization

## What humans did

- **People**: OpenAI Mathematics Team
- **Affiliations**: OpenAI
- **Documented human roles**: problem-selection, release-curation

## What has been checked

- **Publication status**: `announcement`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `unassessed`
- **Lifecycle**: `current`

## What remains uncertain

Bulk collection; individual theorems have not yet been split into separate catalog entries, checked for exact statement equivalence against published formulations, or independently replayed in this repository's CI.

- Bulk release kept in review queue; do NOT count as 10 verified catalog discoveries until each proof is individually audited and statement equivalence is verified.
- Linked Lean 4 repository (openai/ten-proofs) was not locally replayed on this host.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Announces 10 open-problem advances spanning sphere packing, codes, non-sofic groups, Connes rigidity, permanent complexity, quantum parallel repetition, CVP, Ehrhart, Ramsey, and extremal graph theory with linked Lean 4 proofs. | `supports` | [Ten advances in mathematics and theoretical computer science](https://openai.com/index/ten-advances-in-mathematics/); [openai/ten-proofs — Lean 4 Formalizations for Ten Advances](https://github.com/openai/ten-proofs) |

### Source locators

- **[Ten advances in mathematics and theoretical computer science](https://openai.com/index/ten-advances-in-mathematics/)** — OpenAI (`announcement`, `primary-originator`, checked `2026-12-27`, rev `2026 release`). Locator: Announcement of 10 open problems addressed by internal model Astra (sphere packing, codes, non-sofic groups, Connes rigidity, permanent, quantum parallel repetition, CVP, Ehrhart, Ramsey, extremal graphs).
- **[openai/ten-proofs — Lean 4 Formalizations for Ten Advances](https://github.com/openai/ten-proofs)** — OpenAI (`formal-artifact`, `primary-originator`, checked `2026-12-27`, rev `main`). Locator: Machine-checkable Lean 4 formalizations accompanying the ten-advances release.

### Related entries

- [`openai-exotic-four-spheres-2026`](openai-exotic-four-spheres-2026.md)
- [`openai-unit-distance-disproof-2026`](openai-unit-distance-disproof-2026.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-12-27` | `editorial_location` | `—` -> `queue` | Added to highlighted review queue from user-provided primary announcement and HN lead. |
