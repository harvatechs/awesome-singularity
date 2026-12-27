# Coverage Report & Search Boundaries

[Back to README](../README.md) · [Research Log](../docs/research-log.md)

Latest recorded source check: `2026-12-27` (UTC). This catalog is a curated, primary-source-verified sample and **does not imply exhaustive coverage** of all AI-assisted research.

## Exact counts by editorial location

| Editorial Location | Count | Included in Discovery Totals? |
| --- | --- | --- |
| `catalog` | 40 | Yes |
| `queue` (review backlog) | 9 (4 with full review pages) | No |
| `reference` (systems & benchmarks) | 5 | No |
| `archive` (rediscoveries / withdrawn) | 1 | No |
| Authority problem records | 7 | Separate tracker |
| Registered primary & scrutiny sources | 66 | Source registry |

## Catalog counts by domain

- **`algorithms`**: 2
- **`mathematics`**: 28
- **`science`**: 10

## Catalog counts by subject

- **Additive Combinatorics**: 1
- **Algebra**: 5
- **Algorithms**: 4
- **Analysis**: 5
- **Automated Reasoning**: 1
- **Biology**: 2
- **Chemistry**: 4
- **Combinatorics**: 9
- **Convex Geometry**: 2
- **Cosmology**: 1
- **Discrete Geometry**: 7
- **Extremal Combinatorics**: 1
- **Geometry**: 3
- **Graph Theory**: 2
- **Group Theory**: 1
- **Harmonic Analysis**: 1
- **Linear Algebra**: 1
- **Logic**: 2
- **Materials Science**: 1
- **Metascience**: 3
- **Number Theory**: 4
- **Optimization**: 4
- **PDEs**: 1
- **Physics**: 1
- **Quantum Computing**: 1
- **Quantum Field Theory**: 1
- **Representation Theory**: 1
- **Scientific Integrity**: 3
- **Structural Biology**: 2
- **Theoretical Physics**: 2
- **Topology**: 2

## Known search boundaries and backlog

- **Bulk repositories**: `openai/math` (pinned commit `25d68c0`, 756 manuscripts / 381 families) has been inventoried at the collection level, with Family 382 (Arithmetic Tensor Geometry) inspected directly; remaining 380 families are queued for per-claim triage rather than bulk-imported.
- **Direct HTTP limitations**: Automated browsing of `claymath.org` returned access denial on `2026-12-25`; Clay status wording was corroborated from live search snippets of official Clay pages and Wolfram MathWorld's December 2026 summary.
- **Late-2026 Millennium proposals**: Secondary summaries mention late-2026 proposals for BSD (OpenAI Family 386), Riemann Hypothesis (Alpoge / Claude), and Yang-Mills Wightman axioms (OpenAI); all remain in `data/queue/leads.json` until primary manuscripts and independent Lean replays are audited directly.
- **Local formal replay**: No untrusted external Lean or Python proof artifacts were executed on this host; `independently-replayed` is applied only where published or community-audited independent verification pipelines (LeanEval, teorth/equational_theories CI, teorth/erdosproblems, IJCAR DRAT) are explicitly documented.
