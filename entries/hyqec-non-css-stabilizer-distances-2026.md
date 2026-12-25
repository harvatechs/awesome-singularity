# Exact Distance Certification for 165 Non-CSS Quantum Stabilizer Codes (hyqec)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `hyqec-non-css-stabilizer-distances-2026`
- **Editorial location**: `catalog`
- **Kind / Domain**: `algorithm` · `algorithms` (Quantum Computing, Automated Reasoning, Algorithms)
- **Evidence**: `manuscript` · `partial` · `author-checked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2026-11-03` · publication `2026-11-03` · last checked `2026-12-25`

## What changed

Proves the exact Pauli-weight minimum distance for 165 of 184 non-CSS stabilizer codes on the qldpc-challenge board (previously 0 exact distances certified), including [[452,115,18]].

Substantially advances exact quantum error-correcting code distance certification with transparent separation of independently checked vs. prover-only certificates.

## What was known

0 of 184 non-CSS codes on github.com/unitaryfoundation/qldpc-challenge had exact distance proven (upper bounds only as of 2026-10-27).

## Precise result

Using the hyqec prover and independent checker on the 2026-10-16 qldpc-challenge snapshot (184 general non-CSS stabilizer codes previously listed with upper bounds d <= only), certifies exact distances for 165 codes: 122 via SAT proofs checked by drat-trim, 1 ([[452,115,18]], 124.6B search nodes) via an independently re-executed branch-and-bound coverage certificate, and 42 via prover-only branch-and-bound search records.

**Novelty**: First exact distance certifications for 165 board codes, including 122 DRAT-checked SAT proofs.

## What AI did

- **System**: Hyra 2.0 -> hyqec (version: `hyqec (Nov 2026)`)
- **Documented AI roles**: tool-synthesis, prover-and-checker-design

## What humans did

- **People**: Hyra Team
- **Affiliations**: Tencent Hunyuan
- **Documented human roles**: agent-framework-design, release-curation

## What has been checked

- **Publication status**: `manuscript`
- **Scope**: `partial`
- **Formal evidence**: `author-checked`
- **Independent assessment**: `unassessed`
- **Lifecycle**: `current`

## What remains uncertain

42 of the 165 codes have branch-and-bound records that only the same prover can currently re-run; the CNF encoding for the 122 SAT proofs is hyqec's own.

- Only 123 of 165 certificates have independent checker/drat-trim replay; 42 remain prover-only.
- CNF encoding correctness for the 122 SAT instances relies on hyqec's encoder.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Certifies exact distance for 165/184 non-CSS codes on qldpc-challenge (122 drat-trim, 1 independently re-executed B&B for [[452,115,18]], 42 prover-only). | `supports` | [Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results); [Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md) |

### Source locators

- **[Tencent-Hunyuan/Hyra-results: Research artifacts from Hyra](https://github.com/Tencent-Hunyuan/Hyra-results)** — Tencent Hunyuan (Hyra Team) (`repository`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: README.md and docs/RESULTS.md at commit c418ac7.
- **[Hyra-results/docs/RESULTS.md — Metric Definitions and Prior Baselines](https://github.com/Tencent-Hunyuan/Hyra-results/blob/main/docs/RESULTS.md)** — Tencent Hunyuan (Hyra Team) (`manuscript`, `primary-originator`, checked `2026-12-25`, rev `c418ac7`). Locator: Previous-best footnotes (a)-(n) and metric definitions.

### Related entries

- [`ref-hyra-benchmark-suite`](ref-hyra-benchmark-suite.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-11-03` | `first_disclosure` | `—` -> `2026-11-03` | Released hyqec in Tencent-Hunyuan/Hyra-results. |
