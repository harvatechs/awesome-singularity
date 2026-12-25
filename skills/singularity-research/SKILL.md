---
name: singularity-research
description: Research, attribute, deduplicate and reassess AI-assisted discoveries for Awesome Singularity. Use when investigating papers, proofs, formal artifacts, disputes, priority or changes to official problem status.
---

# Research one contribution

Read the repository methodology, schema, data and latest change log first. Use this procedure for new results, scheduled reviews and corrections. A successful run can end with a well-explained rejection.

## 1. Define the question

Write a one-sentence testable claim. Identify objects, assumptions, conclusion, quantifiers, problem number and candidate baseline. For a bulk repository, enumerate families, then split distinct contributions. Save the inspected revision and resume cursor. A family is a discovery aid.

## 2. Build an evidence file

Use research-log.md in this directory. Replace angle-bracket terms in these searches. Repeat with alternate spellings, original languages and precise theorem terminology.

- "<title>" "<author>" PDF OR arXiv
- "<problem>" "<old bound>" before:<announcement date>
- "<theorem>" correction OR gap OR erratum OR withdrawn
- "<problem ID>" independent verification OR formalization OR replication
- site:github.com "<declaration>" Lean
- site:claymath.org "<problem>" news

Read primary material directly. Confirm source identity, date, version, license boundaries and the precise supported passage. Use publisher metadata to resolve bibliographic ambiguity. Compare abstracts against the main theorem. Inspect the page image if a PDF parser corrupts exponents. A search snippet is a lead only. Never send private drafts to external search tools.

## 3. Establish provenance

Record the named system, task, evidence of its involvement and what people supplied or corrected. Distinguish searching, proposing, proving, formalizing, checking and writing. A paper about an AI method is insufficient evidence that AI discovered its main result. Trace news stories to their origin. Record author overlap or funding conflicts when documented. Separate independent assessment from first-party commentary.

## 4. Challenge the claim

Look for earlier equivalent statements, changed hypotheses, translations and parallel discoveries. Check theorem direction, constants, units, parameter ranges, exceptional cases and hidden dependencies. For computational results compare hardware, evaluation budget, split and reproducibility. For formal proofs check target equivalence separately from kernel acceptance. Apply the master prompt’s isolation and replay rules. Avoid running code from submitted links.

## 5. Decide and record

| Evidence | Action |
| --- | --- |
| Unreadable source or unclear role | Queue with blocker and one concrete next check |
| Prior result with no distinct contribution | Link as context or merge with provenance |
| New claim supported only by its originator | Keep visibly attributed in review |
| Substantiated result with scope and credit established | Propose catalog entry, leaving unknown dimensions explicit |
| Challenge or withdrawal | Remove highlight, preserve history, link critique and response |
| Official status change | Cite the responsible authority and date, request maintainer review |

Confirm every source ID resolves. Use the shortest accurate description you can defend. Regenerate views and run tests. Report sources actually read, scope of checking, contradictions and remaining uncertainty. Never describe an AI editorial pass as external verification.

## Regression examples

- “For infinitely many n” cannot become “for all sufficiently large n”.
- “A formalization is linked” cannot become “we replayed the proof”.
- A theorem about one restricted family cannot close an unrestricted problem.
- A journal version and its preprint normally contribute one result.
- A prize decision and the community’s view are separate evidence.
