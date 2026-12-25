# 4x4 Complex Matrix Multiplication in 48 Scalar Multiplications

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `alphaevolve-4x4-complex-matmul-2025`
- **Editorial location**: `catalog`
- **Kind / Domain**: `algorithm` · `mathematics` (Algebra, Algorithms)
- **Evidence**: `preprint` · `special-case` · `artifact-linked` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2025-05-14` · publication `2025-06-16` · last checked `2026-12-25`

## What changed

Discovers a rank-48 decomposition to multiply two 4x4 complex-valued matrices, improving on Strassen's 1969 recursive bound of 49 over characteristic 0.

First improvement over Strassen's 1969 4x4 matrix multiplication count in characteristic 0 in 56 years.

## What was known

Volker Strassen (1969): 49 multiplications for 4x4 matrices over characteristic 0 (AlphaTensor's 47 applied only to GF(2)).

## Precise result

Constructs an explicit tensor decomposition of rank 48 for multiplying two 4x4 matrices over the complex numbers C (characteristic 0), beating Strassen's 1969 bound of 7^2 = 49 scalar multiplications. Part of 14 improved matrix multiplication tensor rank schemes reported in arXiv:2506.13131.

**Novelty**: Lowers 4x4 characteristic-0 tensor rank from 49 to 48.

## What AI did

- **System**: AlphaEvolve (version: `Gemini 2.0 Flash + Gemini 2.0 Pro ensemble`)
- **Documented AI roles**: evolutionary-code-mutation, tensor-decomposition-search

## What humans did

- **People**: Alexander Novikov, Google DeepMind AlphaEvolve Team
- **Affiliations**: Google DeepMind
- **Documented human roles**: evaluator-design, problem-framing, mathematical-verification

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `special-case`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

Uses complex-valued coefficients; does not improve the asymptotic matrix multiplication exponent omega below current theoretical bounds.

- Applies to 4x4 matrices over C; does not improve asymptotic omega.
- Preprint status (arXiv:2506.13131).

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| AlphaEvolve discovered a 48-multiplication algorithm for 4x4 complex matrix multiplication, beating Strassen's 49. | `supports` | [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131); [AlphaEvolve: A Gemini-powered coding agent for designing advanced algorithms](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) |
| Independently discussed and contextualized in Kauers & Wood (2025) meta flip-graph research. | `supports` | [Exploring the Meta Flip Graph for Matrix Multiplication](https://arxiv.org/abs/2510.19787) |

### Source locators

- **[AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)** — Alexander Novikov et al. (Google DeepMind) (`preprint`, `primary-originator`, checked `2026-12-25`, DOI `10.48550/arXiv.2506.13131`, arXiv `2506.13131`, rev `v1`). Locator: Main paper and Appendix B (4x4 complex matmul, 11D kissing number, Erdos minimum overlap).
- **[AlphaEvolve: A Gemini-powered coding agent for designing advanced algorithms](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)** — Google DeepMind (`announcement`, `primary-originator`, checked `2026-12-25`). Locator: Announcement post.
- **[Exploring the Meta Flip Graph for Matrix Multiplication](https://arxiv.org/abs/2510.19787)** — Manuel Kauers and Jakob Wood (`preprint`, `independent-scrutiny`, checked `2026-12-25`, arXiv `2510.19787`, rev `v1`). Locator: Discussion of AlphaTensor and AlphaEvolve matrix multiplication schemes.

### Related entries

- [`alphatensor-matmul-gf2-4x4-2022`](alphatensor-matmul-gf2-4x4-2022.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2025-05-14` | `first_disclosure` | `—` -> `2025-05-14` | Disclosed in DeepMind blog post. |
| `2025-06-16` | `publication` | `announcement` -> `preprint` | Full technical paper posted as arXiv:2506.13131. |
