# Contributing to Awesome Singularity

Thank you for helping maintain an accurate, primary-source-verified record of AI-assisted discoveries in mathematics, algorithms, and science.

## What belongs in the catalog

The unit of inclusion is a **distinct, testable contribution** with:
1. A public primary artifact (paper, preprint, manuscript, repository, or formal proof).
2. A precise supported claim (including quantifiers, dimensions, assumptions, and constants).
3. An identifiable, sourced AI contribution separated from human roles.
4. A documented comparison against prior work (baseline and remaining gap).
5. A dated source check (UTC `YYYY-MM-DD`).

Contest scores, research systems, and bulk repositories belong in `reference` (not catalog discovery counts). Unverified or disputed first-party claims belong in `queue`. Non-novel rediscoveries and withdrawn claims belong in `archive`.

## Review path (Issue -> Review -> Merge)

1. **Propose or Report**: Open an issue using the [Propose a Result](.github/ISSUE_TEMPLATE/propose-result.yml) or [Report a Correction](.github/ISSUE_TEMPLATE/report-correction.yml) form, or submit a pull request editing `data/`.
2. **Primary-Source Audit**: A maintainer verifies the primary artifact, baseline, quantifiers, AI/human attribution, and independent critiques following `skills/singularity-research/SKILL.md`.
3. **Automated Checks**: CI runs `python3 scripts/build.py --check` and `python3 -m unittest discover -s tests -v` with read-only permissions.
4. **Maintainer Review**: All promotions from `queue` to `catalog`, official problem status updates, and major evidence changes require explicit maintainer approval. Scraped or automated claims are never auto-promoted.

## Worked submission example

To propose a new catalog record, add its primary source(s) to `data/sources/sources.json` and create `data/results/<slug>.json`:

```json
{
  "id": "example-graph-counterexample-2026",
  "slug": "example-graph-counterexample-2026",
  "title": "Counterexample to Example Spectral Bound for Trees",
  "kind": "counterexample",
  "domain": "mathematics",
  "subjects": ["Graph Theory"],
  "plain_summary": "Constructs a 32-vertex tree refuting the 2015 Example spectral inequality.",
  "technical_statement": "Theorem 2.1 constructs an explicit tree T on n = 32 vertices satisfying f(T) < 0, refuting Conjecture 1 of Author (2015) for all n >= 10.",
  "significance": "Resolves an open spectral graph conjecture and exposes an extremal caterpillar structure.",
  "prior_baseline": "Conjecture 1 of Author (2015, Discrete Math. 338:100-110).",
  "novelty": "First explicit counterexample; generalized by hand to an infinite family for n >= 32.",
  "limitations": "Preprint awaiting peer review; no formal proof assistant verification.",
  "problem_ids": ["example-spectral-tree"],
  "related_results": [],
  "provenance_family": null,
  "aliases": ["Example Tree Counterexample"],
  "people": ["A. Researcher"],
  "affiliations": ["Example University"],
  "system_name": "Cross-Entropy Policy Search",
  "system_version": "unknown",
  "ai_roles": ["counterexample-search"],
  "human_roles": ["encoding-design", "infinite-family-proof"],
  "dates": {
    "first_disclosure": "2026-04-10",
    "publication": "2026-04-10",
    "last_revised": null,
    "last_checked": "2026-12-25"
  },
  "evidence": {
    "editorial_location": "catalog",
    "publication": "preprint",
    "scope": "full",
    "formal_evidence": "none-reported",
    "independent_assessment": "unassessed",
    "lifecycle": "current",
    "editors_pick": false,
    "editors_pick_note": null
  },
  "assertions": [
    {
      "claim": "Theorem 2.1 constructs a 32-vertex tree with f(T) < 0.",
      "source_ids": ["example-arxiv-2026"],
      "relationship": "supports"
    }
  ],
  "caveats": ["Preprint status; not yet independently audited."],
  "history": [
    {
      "date": "2026-04-10",
      "field": "publication",
      "old_value": null,
      "new_value": "preprint",
      "source_ids": ["example-arxiv-2026"],
      "reason": "Initial preprint submission."
    }
  ]
}
```

Then run:

```bash
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover -s tests -v
```

## Disputed records and conflicts of interest

- Disclose any author, institutional, or funding affiliation with the proposed result.
- Disputed or challenged entries remain visible with explicit warnings and are automatically removed from Editor's Picks.
- Do not submit operational material for harmful applications or cryptanalysis.
