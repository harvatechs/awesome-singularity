# Neural-Network Counterexamples to Five Combinatorial and Graph Conjectures

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `wagner-combinatorial-counterexamples-2021`
- **Editorial location**: `catalog`
- **Kind / Domain**: `counterexample` · `mathematics` (Graph Theory, Combinatorics)
- **Evidence**: `preprint` · `full` · `none-reported` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2021-04-29` · publication `2021-04-29` · last checked `2026-12-25`

## What changed

Used the deep cross-entropy RL method to uncover explicit finite counterexamples to five open conjectures in spectral graph theory and combinatorics.

Influential university-level demonstration that lightweight reinforcement learning on modest hardware can refute open mathematical conjectures and guide human infinite-family proofs.

## What was known

Open conjectures by Aouchiche-Hansen, Collins, Brualdi-Cao, and spectral graph theorists cited in arXiv:2104.14516.

## Precise result

Trains a neural network via the deep cross-entropy method over discrete word encodings to refute five open conjectures, including Aouchiche-Hansen's proximity-distance eigenvalue conjecture (Conjecture 2.3), Collins's tree characteristic polynomial conjecture (Conjecture 2.4 / Theorem 2.5 infinite family seeded by a 48-vertex tree), and Conjecture 2.1 on lambda_1 + mu >= sqrt(n-1) + 1.

**Novelty**: Refutes five open conjectures with explicit graphs/trees and infinite-family generalizations.

## What AI did

- **System**: Deep Cross-Entropy Method RL (version: `Wagner (2021)`)
- **Documented AI roles**: counterexample-search

## What humans did

- **People**: Adam Zsolt Wagner
- **Affiliations**: Tel Aviv University / Independent
- **Documented human roles**: combinatorial-encoding, reward-design, infinite-family-proofs

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `full`
- **Formal evidence**: `none-reported`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

RL produced finite candidate graphs (e.g., n = 30 or n = 48); human analysis was required to extract and prove the infinite-family theorems.

- Finite neural counterexamples required human generalization for infinite-family proofs.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Refutes Conjectures 2.1, 2.3 (Aouchiche-Hansen), 2.4 (Collins / Theorem 2.5), and related combinatorial conjectures. | `supports` | [Constructions in combinatorics via neural networks](https://arxiv.org/abs/2104.14516) |

### Source locators

- **[Constructions in combinatorics via neural networks](https://arxiv.org/abs/2104.14516)** — Adam Zsolt Wagner (`preprint`, `primary-originator`, checked `2026-12-25`, DOI `10.48550/arXiv.2104.14516`, arXiv `2104.14516`, rev `v1`). Locator: Conjectures 2.1, 2.3 (Aouchiche-Hansen), 2.4 (Collins / Theorem 2.5), Section 2.6 (Brualdi-Cao).

### Related entries

- [`patternboost-hypercube-spanning-counterexample-2024`](patternboost-hypercube-spanning-counterexample-2024.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2021-04-29` | `publication` | `—` -> `preprint` | Posted as arXiv:2104.14516. |
