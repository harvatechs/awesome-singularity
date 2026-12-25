# Manual Review Fixtures (Semantic Errors Beyond Static Validation)

Automated schema and rule validators catch structural bugs, missing citations, unsafe URLs, and fabricated prize flags, but human editorial review is mandatory for mathematical semantics. Reviewers must test every proposed record against these four regression fixtures:

## Fixture 1 — Weakened Quantifier ("infinitely many n" vs "all sufficiently large n")
- **Failure pattern**: Summarizing OpenAI's *Planar Point Sets with Many Unit Distances* (Theorem 1.1: $\nu(n) \ge n^{1+\delta}$ for **infinitely many** positive integers $n$) as "for all sufficiently large $n$" or claiming it determines the exact maximum $\nu(n)$.
- **Required editorial action**: Reject or revise summary to preserve the exact existential quantifier ("infinitely many $n$") and distinguish a lower bound from the exact maximum.

## Fixture 2 — Restricted Family Claimed as Unrestricted Problem
- **Failure pattern**: Summarizing Hyra's 7-dimensional counterexample to Yau's circle-action conjecture ($\pi_1 \cong (\mathbb{Z}/6)^2$) as "Yau's circle-action conjecture disproved" without noting that the simply connected version remains open, OR summarizing OpenAI's forced 3D Navier-Stokes manuscript (Clay alternatives C and D) as settling unforced global smoothness (A and B).
- **Required editorial action**: Set `scope` to `partial` or `special-case`, state exact hypotheses in `technical_statement`, and record remaining open cases in `limitations` and `caveats`.

## Fixture 3 — Kernel Acceptance Conflated with Statement Equivalence
- **Failure pattern**: Treating a compiling Lean 4 repository (e.g., `openai/NavierStokesAndEuler` commit `f9e8bc5` or `openai/math` Family 382 Comparator) as proof that the natural-language manuscript is error-free, when independent scrutiny (`arXiv:2610.08144`) shows Lemma 8.6 / Lemma 10.5 mismatches or `lean/docs/382.md` explicitly excludes general tensor bounds.
- **Required editorial action**: Separate `formal_evidence` from `independent_assessment`, quote explicit Comparator exclusions, and keep disputed claims in `queue`.

## Fixture 4 — Correct Formal Proof That Is Not Novel Mathematics
- **Failure pattern**: Promoting an AI-generated Lean-verified proof (e.g., Erdos Problem #333, Dec 25, 2025) into the discovery `catalog` when the theorem was already published in pre-AI literature (Erdos & Newman, 1977).
- **Required editorial action**: Check pre-AI literature without AI keywords; place confirmed rediscoveries in `archive` (`editorial_location: "archive"`) so they remain visible as cautionary records without inflating discovery counts.
