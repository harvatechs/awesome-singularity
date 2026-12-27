# Audit Science: Automated Forensic & Adversarial Auditing of Scientific Literature

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `audit-science-literature-auditor-2026`
- **Editorial location**: `catalog`
- **Kind / Domain**: `algorithm` · `science` (Scientific Integrity, Metascience)
- **Evidence**: `manuscript` · `partial` · `artifact-linked` · `unassessed` · lifecycle `current`
- **Dates**: first disclosed `2026` · publication `2026` · last checked `2026-12-27`

## What changed

Open-source Rust and AI pipeline that screens published open-access papers for data, spreadsheet, image, and statistical anomalies using deterministic pre-screens followed by two-stage verification and adversarial cross-model review.

Demonstrates an open-source, reproducible workflow for scaling automated scientific integrity screening across published biomedical and life-science corpora.

## What was known

Manual post-publication sleuthing and publisher-side image screening tools.

## Precise result

Combines a Rust forensic detection engine and Python batch scanners (PubMed Central, source spreadsheets, vector plots, images, and sequences) with a multi-stage verification loop: an audit agent attempts reproduction via standalone scripts, and an independent model family runs adversarial checks to seek innocent explanations before publishing findings with reproducible appendices.

**Novelty**: Integrates deterministic source-data forensics (including leftover spreadsheet formulas and mathematical impossibilities) with adversarial cross-model AI verification and public journal scorecards.

## What AI did

- **System**: Audit Science (science-audit) (version: `2026 open-source release`)
- **Documented AI roles**: primary-source-verification, adversarial-refutation-review, reproduction-script-generation

## What humans did

- **People**: Marcus Buffett
- **Affiliations**: Independent
- **Documented human roles**: forensic-engine-engineering, methodology-design, non-accusatory-editorial-policy

## What has been checked

- **Publication status**: `manuscript`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `unassessed`
- **Lifecycle**: `current`

## What remains uncertain

Automated findings require human editorial adjudication; repository scripts were not executed locally during cataloging, and independent peer-reviewed evaluation of false-positive rates across journals is ongoing.

- Automated anomaly flags document reproducible data discrepancies and do not establish author intent or misconduct.
- External repository code was not executed on this host.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Publishes an open-source forensic detection engine and public verification workbench with two-stage AI verification and adversarial review. | `supports` | [Audit Science: Automated Scientific Literature Auditing Platform](https://audit.science/); [marcusbuffett/science-audit — Forensic Detection Engine & Workbench](https://github.com/marcusbuffett/science-audit) |

### Source locators

- **[Audit Science: Automated Scientific Literature Auditing Platform](https://audit.science/)** — Marcus Buffett (`database`, `primary-originator`, checked `2026-12-27`, rev `2026 live platform`). Locator: Public verification workbench, two-stage AI + adversarial review workflow, and journal scorecards.
- **[marcusbuffett/science-audit — Forensic Detection Engine & Workbench](https://github.com/marcusbuffett/science-audit)** — Marcus Buffett (`repository`, `primary-originator`, checked `2026-12-27`, rev `main`). Locator: Rust forensic detection engine, batch_scanner/worker.py, source_data_forensics.py, and FRAUD_PLAYBOOK.md.

### Related entries

- [`blacklight-rng-data-audit-2026`](blacklight-rng-data-audit-2026.md)
- [`rtrd-duped-image-audit-2026`](rtrd-duped-image-audit-2026.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-12-27` | `editorial_location` | `—` -> `catalog` | Added to catalog as an open-source AI scientific integrity auditing tool. |
