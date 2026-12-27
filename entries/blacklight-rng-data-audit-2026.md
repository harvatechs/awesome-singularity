# Automated Detection of Seeded PRNG Data in 500 Published Papers (Blacklight Science)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `blacklight-rng-data-audit-2026`
- **Editorial location**: `catalog`
- **Kind / Domain**: `computational-observation` · `science` (Scientific Integrity, Metascience)
- **Evidence**: `announcement` · `partial` · `none-reported` · `mixed` · lifecycle `current`
- **Dates**: first disclosed `2026-12-10` · publication `2026-12-10` · last checked `2026-12-27`

## What changed

Large-scale automated screening of open-access source data across more than one million papers reported 500 studies across 136 journals containing unexplained numerical sequences matching common seeded pseudorandom number generators.

Catalyzed widespread calls for automated source-data screening during peer review and prompted independent verification tools and self-audits (including a Nature paper co-authored by Nobel laureate David Baker).

## What was known

Ad hoc manual detection of synthetic/simulated data in published supplementary tables.

## Precise result

Scanned machine-readable source data from over 1,000,000 published scientific papers against outputs of standard seeded PRNGs (e.g., NumPy and MATLAB). After filtering benign documented simulations, plotting jitter, and imputation uses, Blacklight reported 500 papers across 136 journals (including 168 in Nature Communications, 47 in PLOS ONE, and 20 in Nature) whose reported data matched seeded PRNG streams without disclosure.

**Novelty**: First reported million-paper-scale deterministic fingerprint scan specifically matching published source-data series to common seeded PRNG outputs.

## What AI did

- **System**: Blacklight Automated PRNG Screener (version: `December 2026 release`)
- **Documented AI roles**: automated-corpus-screening, statistical-anomaly-triage

## What humans did

- **People**: Derik Kauffman
- **Affiliations**: Blacklight Science
- **Documented human roles**: detector-design, report-authoring, benign-use-filtering

## What has been checked

- **Publication status**: `announcement`
- **Scope**: `partial`
- **Formal evidence**: `none-reported`
- **Independent assessment**: `mixed`
- **Lifecycle**: `current`

## What remains uncertain

Does not prove fraud or intent; high flagged counts partly reflect stricter open-data sharing policies at certain journals. Some researchers pushed back noting that flagged figures can be illustrative or supplementary and do not alter main conclusions.

- Blacklight explicitly makes no claim of intent or fraud; matches may reflect unlabelled simulations, placeholders, or supplementary errors.
- Journal counts are confounded by differences in mandatory open-data policies.
- Community reaction is mixed regarding automated bulk publication prior to full author validation.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Reported 500 published papers across 136 journals with unexplained matches to standard seeded PRNG outputs after screening >1 million papers. | `supports` | [Hundreds of papers report randomly generated numbers as data](https://blacklight.science/posts/papers-report-rng-data/) |

### Source locators

- **[Hundreds of papers report randomly generated numbers as data](https://blacklight.science/posts/papers-report-rng-data/)** — Blacklight Science (Derik Kauffman) (`critique`, `independent-scrutiny`, checked `2026-12-27`). Locator: Automated PRNG seed screening across >1M papers reporting 500 papers across 136 journals with unexplained RNG matches.

### Related entries

- [`audit-science-literature-auditor-2026`](audit-science-literature-auditor-2026.md)
- [`rtrd-duped-image-audit-2026`](rtrd-duped-image-audit-2026.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-12-10` | `first_disclosure` | `—` -> `2026-12-10` | Published report on blacklight.science. |
| `2026-12-27` | `editorial_location` | `—` -> `catalog` | Added to catalog under Scientific Integrity & Metascience. |
