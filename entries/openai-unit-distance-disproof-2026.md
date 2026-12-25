# Disproof of Erdos's Planar Unit Distance Conjecture

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `openai-unit-distance-disproof-2026`
- **Editorial location**: `catalog`
- **Kind / Domain**: `counterexample` · `mathematics` (Discrete Geometry, Number Theory)
- **Evidence**: `manuscript` · `full` · `independently-replayed` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2026-05-19` · publication `2026-05-19` · last checked `2026-12-25`

## What changed

Disproves Paul Erdos's 1946 planar unit distance conjecture by constructing planar point sets with superlinearly many unit distances for infinitely many sizes n.

Resolves an 80-year-old central conjecture in discrete geometry via an unexpected algebraic number theory construction using unramified pro-3 class-field towers over cyclic cubic fields.

## What was known

Erdos (1946) conjectured nu(n) <= n^(1 + C / log log n) for all sufficiently large n; the best known upper bound remains O(n^(4/3)) (Spencer-Szemeredi-Trotter 1984; Szekely 1997).

## Precise result

Theorem 1.1: There exists an absolute constant delta > 0 and infinitely many positive integers n for which nu(n) >= n^(1 + delta), where nu(n) is the maximum number of unordered unit-distance pairs among n points in R^2. This negates Erdos's 1946 conjecture that nu(n) <= n^(1 + C / log log n) for all sufficiently large n. It establishes a lower bound for infinitely many n, not for every sufficiently large n and not the exact maximum nu(n).

**Novelty**: First superlinear polynomial lower bound nu(n) >= n^(1+delta) for infinitely many n in R^2, also refuting the stronger equidistant-neighbor degree conjecture k <= n^(o(1)).

## What AI did

- **System**: Unnamed internal OpenAI model (version: `unknown`)
- **Documented AI roles**: autonomous-proof-generation, automated-grading-triage

## What humans did

- **People**: OpenAI (unnamed internal contributors; external number theory reviewers acknowledged)
- **Affiliations**: OpenAI
- **Documented human roles**: post-hoc-verification, external-expert-review, exposition-and-editing, independent-lean-formalization

## What has been checked

- **Publication status**: `manuscript`
- **Scope**: `full`
- **Formal evidence**: `independently-replayed`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

### Formal verification record

- **Commit / Reference**: `LeanEval accepted submissions (June-Nov 2026)`
- **Toolchain**: Lean 4 (LeanEval) (dependencies: Mathlib4)
- **Target declaration**: `erdos_unit_distance_conjecture_false`
- **Command / Pipeline**: `Verified via Lean FRO LeanEval evaluation pipeline` (exit code `0`)
- **Scope note**: Independent community Lean 4 formalizations of the disproof on LeanEval; not executed on this local machine. (checked `2026-12-25`)

## What remains uncertain

Does not prove the bound for every sufficiently large n, does not determine the exact exponent or close the gap to O(n^(4/3)), and the original manuscript does not optimize delta explicitly.

- Lower bound holds for infinitely many n, not every sufficiently large n.
- Does not determine the exact maximum nu(n) or match the O(n^(4/3)) upper bound.
- Original PDF names 'OpenAI' without individual human authors or specific model version.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Theorem 1.1 establishes nu(n) >= n^(1+delta) for an absolute constant delta > 0 and infinitely many positive integers n. | `supports` | [Planar Point Sets with Many Unit Distances](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf) |
| The proof was produced autonomously by an unnamed internal model and graded before human review and editing. | `supports` | [Planar Point Sets with Many Unit Distances](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf) |
| External mathematicians (Noga Alon et al.) published companion remarks and independent Lean 4 formalizations were accepted on LeanEval. | `supports` | [Remarks on the Disproof of the Unit Distance Conjecture](https://arxiv.org/abs/2605.20695); [LeanEval: erdos_unit_distance_conjecture_false](https://lean-lang.org/eval/problems/erdos_unit_distance_conjecture_false/) |

### Source locators

- **[Planar Point Sets with Many Unit Distances](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf)** — OpenAI (`manuscript`, `primary-originator`, checked `2026-12-25`, rev `2026-05-19T13:26:01Z`). Locator: Theorem 1.1 (p. 2) and Statement on AI Use (pp. 2-3).
- **[Remarks on the Disproof of the Unit Distance Conjecture](https://arxiv.org/abs/2605.20695)** — Noga Alon et al. (`preprint`, `independent-scrutiny`, checked `2026-12-25`, arXiv `2605.20695`, rev `v1`). Locator: Companion external remarks on OpenAI's unit distance disproof.
- **[LeanEval: erdos_unit_distance_conjecture_false](https://lean-lang.org/eval/problems/erdos_unit_distance_conjecture_false/)** — Lean FRO / Community Contributors (`formal-artifact`, `independent-scrutiny`, checked `2026-12-25`, rev `June-Nov 2026 accepted submissions`). Locator: Accepted Lean 4 formalizations starting 2026-06-26.

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-05-19` | `publication` | `—` -> `manuscript` | OpenAI released unit-distance-proof.pdf. |
| `2026-06-26` | `formal_evidence` | `none-reported` -> `independently-replayed` | First independent community Lean 4 formalization accepted on LeanEval. |
| `2026-12-25` | `editorial_location` | `queue` -> `catalog` | Promoted to catalog after verifying Theorem 1.1 quantifiers, AI use statement, companion remarks, and LeanEval replays. |
