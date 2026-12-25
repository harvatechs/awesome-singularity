# Erdos Problem #728: Logarithmic-Gap Factorial Divisibility

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `erdos-728-factorial-divisibility-2026`
- **Editorial location**: `catalog`
- **Kind / Domain**: `new-proof` · `mathematics` (Number Theory, Combinatorics)
- **Evidence**: `preprint` · `full` · `independently-replayed` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2026-01-04` · publication `2026-01-12` · last checked `2026-12-25`

## What changed

Proves the existence of infinitely many nontrivial factorial divisibility triples with logarithmic gap, accompanied by a Lean 4 formal proof.

Widely documented as the first previously open Erdos problem resolved in the intended regime with a direct Lean 4 formal proof verified by the community.

## What was known

Open problem in erdosproblems.com (#728); closely related prior work on binomial divisors by Paul Erdos and Carl Pomerance (2014).

## Precise result

For any constants 0 < C_1 < C_2 and 0 < eps < 1/2, there exist infinitely many triples (a, b, n) in N^3 with eps*n <= a, b <= (1 - eps)*n such that a! b! divides n! (a + b - n)! and C_1 log n < a + b - n < C_2 log n.

**Novelty**: First explicit solution and Lean 4 formalization of #728 in the intended logarithmic-gap regime.

## What AI did

- **System**: GPT-5.2 Pro + Aristotle (version: `GPT-5.2 Pro / Harmonic Aristotle (Jan 2026)`)
- **Documented AI roles**: proof-generation, lean-autoformalization

## What humans did

- **People**: Nat Sothanaphan, Kevin Barreto
- **Affiliations**: Independent
- **Documented human roles**: system-operation, informal-writeup, independent-verification

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `full`
- **Formal evidence**: `independently-replayed`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

### Formal verification record

- **Commit / Reference**: `teorth/erdosproblems database (updated 2026-01-05)`
- **Toolchain**: Lean 4 (dependencies: Mathlib4)
- **Target declaration**: `Erdos #728 (intended logarithmic-gap statement)`
- **Command / Pipeline**: `Verified and logged as PROVED (LEAN) in teorth/erdosproblems` (exit code `0`)
- **Scope note**: Targets the intended logarithmic-gap statement rather than an earlier misformulated trivial reading. (checked `2026-12-25`)

## What remains uncertain

Terence Tao noted in a March 2026 addendum that the proof techniques turned out to closely resemble a 2014 paper by Carl Pomerance, who subsequently showed his methods also solve #728.

- An earlier web statement of #728 had a trivial misformulation; the formal proof addresses the intended logarithmic-gap statement.
- Methodological overlap with Carl Pomerance (2014) noted by Terence Tao on 2026-03-05.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Proves infinitely many triples (a, b, n) satisfy a! b! \| n! (a+b-n)! with C_1 log n < a+b-n < C_2 log n. | `supports` | [A Solution to Erdos Problem #728](https://arxiv.org/abs/2601.07421) |
| Formalized in Lean 4 via Aristotle and verified by Terence Tao, who later noted methodological similarity to Pomerance (2014). | `supports` | [Terence Tao commentary on Erdos Problem #728 and Pomerance (2014) similarity](https://mathstodon.xyz/@tao/115855840223258103); [teorth/erdosproblems Wiki: AI contributions to Erdos problems](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems) |

### Source locators

- **[A Solution to Erdos Problem #728](https://arxiv.org/abs/2601.07421)** — Nat Sothanaphan (writeup), Kevin Barreto (operator), GPT-5.2 Pro and Aristotle (`preprint`, `primary-originator`, checked `2026-12-25`, arXiv `2601.07421`, rev `v5 (2026-01-26)`). Locator: Main theorem on logarithmic-gap factorial divisibility and Lean 4 formalization.
- **[Terence Tao commentary on Erdos Problem #728 and Pomerance (2014) similarity](https://mathstodon.xyz/@tao/115855840223258103)** — Terence Tao (UCLA) (`critique`, `independent-scrutiny`, checked `2026-12-25`, rev `Edited 2026-03-05`). Locator: Verification note and addendum on Carl Pomerance (2014) methods.
- **[teorth/erdosproblems Wiki: AI contributions to Erdos problems](https://github.com/teorth/erdosproblems/wiki/AI-contributions-to-Erd%C5%91s-problems)** — Terence Tao and Contributors (`database`, `independent-scrutiny`, checked `2026-12-25`, rev `2026 snapshots`). Locator: Entries for Erdos #728, #729, #401, and #333 rediscovery.

### Related entries

- [`erdos-729-factorial-divisibility-variant-2026`](erdos-729-factorial-divisibility-variant-2026.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-01-04` | `first_disclosure` | `—` -> `2026-01-04` | Initial solution announced and formalized in Lean 4 by Jan 6. |
| `2026-01-12` | `publication` | `announcement` -> `preprint` | Informal writeup posted as arXiv:2601.07421 (revised to v5 on 2026-01-26). |
| `2026-03-05` | `caveats` | `—` -> `Pomerance 2014 similarity noted` | Tao addendum documenting similarity to Pomerance (2014). |
