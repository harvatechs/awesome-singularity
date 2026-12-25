# Erdos Minimum Overlap Constant Upper Bound C_5 <= 0.380924 (Superseded)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `alphaevolve-erdos-minimum-overlap-2025`
- **Editorial location**: `catalog`
- **Kind / Domain**: `bound` · `mathematics` (Combinatorics, Analysis)
- **Evidence**: `preprint` · `partial` · `artifact-linked` · `supportive` · lifecycle `superseded`
- **Dates**: first disclosed `2025-05-14` · publication `2025-06-16` · last checked `2026-12-25`

## What changed

Constructed step functions lowering the upper bound on Erdos's minimum overlap constant to 0.380924; subsequently superseded in 2026 by TTT-Discover, SimpleTES, and Hyra.

Catalyzed a rapid 2025-2026 sequence of automated improvements on a classic 1955 Erdos problem, illustrating how evolutionary search bounds are quickly superseded.

## What was known

Haugland (2016, arXiv:1609.08000): 0.380927; lower bound 0.379005 (White, 2022).

## Precise result

Constructs explicit step functions proving the asymptotic constant C_5 in Erdos's minimum overlap problem satisfies C_5 <= 0.380924, improving on the prior 0.380927 (Haugland 2016). Subsequently tightened to 0.380876 (TTT-Discover, Jan 2026), 0.380868 (SimpleTES, Apr 2026), and 0.380859 (Hyra, 2026).

**Novelty**: First AI-evolved improvement on C_5, later improved three times in 2026.

## What AI did

- **System**: AlphaEvolve (version: `Gemini 2.0 Flash + Gemini 2.0 Pro ensemble`)
- **Documented AI roles**: evolutionary-code-mutation, step-function-optimization

## What humans did

- **People**: Alexander Novikov, Google DeepMind AlphaEvolve Team
- **Affiliations**: Google DeepMind
- **Documented human roles**: evaluator-design, verification

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `supportive`
- **Lifecycle**: `superseded`

## What remains uncertain

Superseded by newer upper bounds (down to 0.380859 in Hyra-results); exact constant remains open.

- Lifecycle is superseded; current best known upper bound in this catalog is 0.380859 (Hyra).

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Lowered Erdos minimum overlap upper bound to 0.380924. | `supports` | [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) |
| Superseded in 2026 by TTT-Discover (0.380876), SimpleTES (0.380868), and Hyra (0.380859). | `context` | [TTT-Discover: Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175); [SimpleTES: Evaluation-driven Scaling for Scientific Discovery](https://arxiv.org/abs/2604.19341); [Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md) |

### Source locators

- **[AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)** — Alexander Novikov et al. (Google DeepMind) (`preprint`, `primary-originator`, checked `2026-12-25`, DOI `10.48550/arXiv.2506.13131`, arXiv `2506.13131`, rev `v1`). Locator: Main paper and Appendix B (4x4 complex matmul, 11D kissing number, Erdos minimum overlap).
- **[TTT-Discover: Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175)** — Mert Yuksekgonul et al. (`preprint`, `independent-scrutiny`, checked `2026-12-25`, arXiv `2601.16175`, rev `v1`). Locator: Erdos minimum overlap C_5 <= 0.380876.
- **[SimpleTES: Evaluation-driven Scaling for Scientific Discovery](https://arxiv.org/abs/2604.19341)** — Ye et al. (`preprint`, `independent-scrutiny`, checked `2026-12-25`, arXiv `2604.19341`, rev `v1`). Locator: Erdos minimum overlap C_5 <= 0.380868.
- **[Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md)** — Tencent Hunyuan (Hyra Team) (`manuscript`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: Previous-best footnotes (a)-(n) and metric definitions.

### Related entries

- [`ref-hyra-benchmark-suite`](ref-hyra-benchmark-suite.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2025-06-16` | `publication` | `—` -> `preprint` | Published bound 0.380924. |
| `2026-01` | `lifecycle` | `current` -> `superseded` | Superseded by TTT-Discover (0.380876), SimpleTES (0.380868), and Hyra (0.380859). |
