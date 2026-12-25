# Arithmetic Tensor Geometry (OpenAI Family 382 Anchor Preprint)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `openai-arithmetic-tensor-geometry-2026`
- **Editorial location**: `queue`
- **Kind / Domain**: `new-theorem` · `mathematics` (Number Theory, Algebra)
- **Evidence**: `preprint` · `full` · `artifact-linked` · `mixed` · lifecycle `current`
- **Dates**: first disclosed `2026-12-12` · publication `2026-12-12` · last checked `2026-12-25`

## What changed

Anchor preprint of OpenAI Family 382 extending planar spectral functionals to simultaneous Archimedean and 2-adic tensor approximations; kept in review because general tensor bounds are excluded from the Lean Comparator.

Serves as the foundation framework for 8 companion Family 382 manuscripts (including Schanuel, odd zeta values, Mumford-Tate, and Leopoldt claims) and Family 385.

## What was known

OpenAI's Nov 24, 2026 preprint on exact Euclidean tensor asymptotic spectra; concurrent independent work by Levent Alpoge discussed in Eto (arXiv:2612.39031).

## Precise result

Theorem thm:geometric-cost (build/main.tex): For compatible planar spectral functionals H on finite S in R^2 and any decomposition Y = Z + G + L with Z in 2^(-b) Z and G in 2^q Z (b >= 0, q >= 1), whenever alpha + beta < 1, (1 - alpha - beta)(P(Y) - P(Z)) <= (alpha + beta) diam(S) log D_Y + Delta(S) log 3, where alpha = log(1 + 3||L||_F / ||Y||_F) and beta = b/(b+q).

**Novelty**: Extends exact tensor-network spectral lower bounds to simultaneous Archimedean and 2-adic approximations.

## What AI did

- **System**: Unnamed internal OpenAI model (version: `unknown`)
- **Documented AI roles**: framework-extension, proof-generation

## What humans did

- **People**: OpenAI
- **Affiliations**: OpenAI
- **Documented human roles**: repository-curation

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `full`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `mixed`
- **Lifecycle**: `current`

## What remains uncertain

Kept in review queue: (1) unrefereed; (2) lean/docs/382.md explicitly states that Comparator formalizations do NOT cover the general tensor bounds, adelic comparison, monodromy, or Mumford-Tate conjecture; (3) date discrepancy across folder (Dec 11), main.tex (Dec 9), and commit (Dec 12).

- Date discrepancy recorded: directory name December-11-2026, main.tex \date{December 9, 2026}, git commit 0a7d702 on 2026-12-12.
- lean/docs/382.md explicitly excludes general tensor bounds from Lean Comparator coverage.
- NOT counted in catalog discovery totals while in review queue.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Accessible at pinned commit 25d68c071b4859f800ddbe07a3d51f37830104d2 with thm:geometric-cost in build/main.tex; lean/docs/382.md excludes general tensor bounds from Comparator. | `supports` | [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026); [openai/math — Mathematics Preprints and Lean Formalizations](https://github.com/openai/math) |
| Tokuhiro Eto (arXiv:2612.39031, Dec 23, 2026) compares ATG across the proofs of Alpoge and OpenAI. | `context` | [The Integers We Thought We Knew: Arithmetic Tensor Geometry through the Proofs of Alpoge and OpenAI](https://arxiv.org/abs/2612.39031) |

### Source locators

- **[Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)** — OpenAI (`preprint`, `primary-originator`, checked `2026-12-25`, rev `25d68c071b4859f800ddbe07a3d51f37830104d2`). Locator: build/main.tex (thm:geometric-cost) and lean/docs/382.md.
- **[openai/math — Mathematics Preprints and Lean Formalizations](https://github.com/openai/math)** — OpenAI (`repository`, `primary-originator`, checked `2026-12-25`, rev `25d68c071b4859f800ddbe07a3d51f37830104d2`). Locator: README.md, CONTENTS.md (756 manuscripts, 381 families), history.md at commit 25d68c0 (2026-12-20).
- **[The Integers We Thought We Knew: Arithmetic Tensor Geometry through the Proofs of Alpoge and OpenAI](https://arxiv.org/abs/2612.39031)** — Tokuhiro Eto (`critique`, `independent-scrutiny`, checked `2026-12-25`, arXiv `2612.39031`, rev `v1`). Locator: Comparative analysis of OpenAI and Alpoge ATG frameworks.

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-12-12` | `first_disclosure` | `—` -> `2026-12-12` | Added in openai/math PR #8 (commit 0a7d702). |
| `2026-12-23` | `independent_assessment` | `unassessed` -> `mixed` | Comparative analysis posted by Tokuhiro Eto (arXiv:2612.39031). |
