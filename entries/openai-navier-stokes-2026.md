# OpenAI Forced 3D Navier-Stokes Finite-Time Blowup Claim (Alternatives C & D)

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `openai-navier-stokes-2026`
- **Editorial location**: `queue`
- **Kind / Domain**: `new-theorem` · `mathematics` (PDEs, Analysis)
- **Evidence**: `manuscript` · `partial` · `artifact-linked` · `challenged` · lifecycle `current`
- **Dates**: first disclosed `2026-09-08` · publication `2026-09-08` · last checked `2026-12-25`

## What changed

OpenAI reports finite-time blowup for the forced 3D incompressible Navier-Stokes equations (Clay alternatives C and D) with a Lean 4 artifact; kept in review pending refereeing and resolution of documented NL-to-Lean mismatches.

High-profile test of large-scale multi-agent proof generation and autoformalization on a Millennium Prize problem, currently under intense independent mathematical scrutiny.

## What was known

Clay Millennium Navier-Stokes Problem (Fefferman 2000); Leray (1934); Caffarelli-Kohn-Nirenberg (1982); Albritton-Brue-Colombo (2022) singular-force nonuniqueness.

## Precise result

Theorem 1.1 & Corollary 10.6 (unrefereed): For every viscosity nu > 0, asserts smooth velocity/pressure (u, p) on R^3 x [0, 1) (and T^3) with zero initial velocity u(., 0) = 0 and smooth compactly supported external force f in C_c^inf(R^3 x (0, inf)), uniformly bounded kinetic energy sup_{t<1} ||u(t)||_{L^2} < inf, and finite-time blowup limsup_{t->1} ||u(t)||_{L^inf} = inf, asserting Clay alternatives (C) and (D). Does NOT address unforced alternatives (A) or (B).

**Novelty**: Claims first smooth compactly supported forced 3D Navier-Stokes blowup; unrefereed.

## What AI did

- **System**: Unnamed internal OpenAI multi-agent system + GPT-6 Astra (Lean) (version: `Internal model (training started 2026-08-28) + GPT-6 Astra`)
- **Documented AI roles**: multi-agent-proof-search, lean-autoformalization

## What humans did

- **People**: OpenAI
- **Affiliations**: OpenAI
- **Documented human roles**: problem-configuration, cross-group-coordination, provenance-investigation

## What has been checked

- **Publication status**: `manuscript`
- **Scope**: `partial`
- **Formal evidence**: `artifact-linked`
- **Independent assessment**: `challenged`
- **Lifecycle**: `current`

## What remains uncertain

Kept in review queue: (1) unrefereed; (2) addresses forced (C)/(D) only, leaving unforced (A)/(B) open; (3) Bastounis, Circelli, and Hansen (arXiv:2610.08144) documented semantic mismatches between NL PDF (Lemma 8.6, Lemma 10.5 eq. 10.19) and Lean commit f9e8bc5; (4) Clay has NOT declared the problem solved; (5) priority/provenance dispute active.

- NOT counted in catalog discovery totals while in review queue.
- Clay prize status is NOT inferred; OpenAI stated it does not intend to claim the prize.
- Unforced alternatives (A) and (B) remain open.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Asserts finite-time blowup for forced 3D Navier-Stokes on R^3 and T^3 (Clay alternatives C and D) with a Lean 4 repository at commit f9e8bc5. | `supports` | [Navier-Stokes Solution Announcement](https://openai.com/index/navier-stokes-solution/); [Finite-Time Blowup for the Forced 3D Incompressible Navier-Stokes Equations](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf); [openai/NavierStokesAndEuler — Lean 4 Formalization](https://github.com/openai/NavierStokesAndEuler) |
| Bastounis, Circelli, and Hansen (arXiv:2610.08144) document semantic mismatches between the 166-page NL PDF and Lean commit f9e8bc5 (e.g., Lemma 8.6 m+4 vs m+5 derivatives and Lemma 10.5 eq. 10.19). | `challenges` | [Navier-Stokes lost in translation: Why Lean verification of AI autoformalisation does not guarantee correct natural language proofs](https://arxiv.org/abs/2610.08144) |
| Clay Mathematics Institute (Sept 11 and Dec 23, 2026) reiterates unhurried review; MathAtlas lists status as 'Claimed, not refereed'. | `context` | [Navier-Stokes Announcement & Millennium Prize Problems Update](https://www.claymath.org/news/navier-stokes-announcement/); [The State of the Navier-Stokes Problem](https://mathatlas.app/navier-stokes/the-state-of-the-problem) |

### Source locators

- **[Navier-Stokes Solution Announcement](https://openai.com/index/navier-stokes-solution/)** — OpenAI (`announcement`, `primary-originator`, checked `2026-12-25`, rev `2026-09-10 update`). Locator: Main post and Footnote 2 (2026-09-10 provenance note).
- **[Finite-Time Blowup for the Forced 3D Incompressible Navier-Stokes Equations](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf)** — OpenAI (`manuscript`, `primary-originator`, checked `2026-12-25`, rev `2026-09-08T19:06:26Z`). Locator: Theorem 1.1 (p. 1) and Corollary 10.6 (forced alternatives C and D).
- **[openai/NavierStokesAndEuler — Lean 4 Formalization](https://github.com/openai/NavierStokesAndEuler)** — OpenAI (`formal-artifact`, `primary-originator`, checked `2026-12-25`, rev `f9e8bc5`). Locator: Pinned commit f9e8bc5 (2026-09-10); Lean 4.34.0-rc2.
- **[Navier-Stokes lost in translation: Why Lean verification of AI autoformalisation does not guarantee correct natural language proofs](https://arxiv.org/abs/2610.08144)** — Alexander Bastounis, Circelli, and Anders C. Hansen (`critique`, `independent-scrutiny`, checked `2026-12-25`, arXiv `2610.08144`, rev `v1`). Locator: Analysis of Lemma 8.6 (m+4 vs m+5 derivatives) and Lemma 10.5 eq. (10.19) against commit f9e8bc5.
- **[Navier-Stokes Announcement & Millennium Prize Problems Update](https://www.claymath.org/news/navier-stokes-announcement/)** — Clay Mathematics Institute (`authority-page`, `independent-authority`, checked `2026-12-25`, rev `2026-09-11`). Locator: Official CMI news notice (followed by Dec 23, 2026 update).
- **[The State of the Navier-Stokes Problem](https://mathatlas.app/navier-stokes/the-state-of-the-problem)** — MathAtlas (`secondary-summary`, `independent-scrutiny`, checked `2026-12-25`, rev `2026-12-18`). Locator: Status board listing OpenAI claim as 'Claimed, not refereed'.

### Related entries

- [`pinn-unstable-fluid-singularities-2025`](pinn-unstable-fluid-singularities-2025.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2026-09-08` | `first_disclosure` | `—` -> `2026-09-08` | OpenAI published announcement, 166-page PDF, and Lean repo. |
| `2026-09-11` | `independent_assessment` | `unassessed` -> `mixed` | Clay posted official notice emphasizing deliberate review. |
| `2026-10-06` | `independent_assessment` | `mixed` -> `challenged` | Bastounis, Circelli, and Hansen documented NL-to-Lean semantic mismatches in arXiv:2610.08144. |
