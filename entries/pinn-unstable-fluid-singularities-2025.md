# High-Precision Numerical Discovery of Unstable Self-Similar Fluid Singularities

[Back to README](../README.md) · [Browse Index](../collections/browse-index.md) · [Timeline & Corrections](../collections/timeline-and-corrections.md)

- **Stable ID**: `pinn-unstable-fluid-singularities-2025`
- **Editorial location**: `catalog`
- **Kind / Domain**: `computational-observation` · `mathematics` (PDEs, Analysis)
- **Evidence**: `preprint` · `partial` · `none-reported` · `supportive` · lifecycle `current`
- **Dates**: first disclosed `2025-09-17` · publication `2025-09-17` · last checked `2026-12-25`

## What changed

Multi-stage physics-informed neural networks discovered new families of smooth unstable self-similar finite-time blow-up profiles in 1D CCF, 2D IPM, and 2D Boussinesq fluid models.

Reaches numerical precision orders of magnitude beyond prior PINNs (O(10^-3)), approaching the threshold needed to seed rigorous interval-arithmetic computer-assisted proofs.

## What was known

Prior PINN accuracies for Boussinesq were ~O(10^-3), insufficient for computer-assisted proofs.

## Precise result

Reformulates incompressible fluid PDEs in self-similar coordinates with scaling parameter lambda and uses multi-stage PINNs to obtain smooth unstable self-similar blow-up candidates with residuals O(10^-13) for 1D Cordoba-Cordoba-Fontelos (raising critical dissipative threshold to alpha <= 1/(1+lambda^2) ~ 0.68), O(10^-11) to O(10^-8) for 2D Incompressible Porous Media (stable + 3 unstable), and O(10^-8) for 2D Boussinesq (stable + 3 unstable).

**Novelty**: First systematic high-precision numerical discovery of smooth unstable self-similar fluid singularities without stabilizing boundaries.

## What AI did

- **System**: Multi-stage Physics-Informed Neural Networks (PINNs) (version: `Wang et al. (2025)`)
- **Documented AI roles**: high-precision-pde-profile-discovery

## What humans did

- **People**: Yongji Wang, Mehdi Bennani, James Martens, Sebastien Racaniere, Sam Blackwell, Alex Matthews, Alex Davies, Ray Jiang
- **Affiliations**: New York University, Google DeepMind
- **Documented human roles**: self-similar-pde-formulation, stability-mode-analysis, numerical-error-analysis

## What has been checked

- **Publication status**: `preprint`
- **Scope**: `partial`
- **Formal evidence**: `none-reported`
- **Independent assessment**: `supportive`
- **Lifecycle**: `current`

## What remains uncertain

Strictly a numerical discovery, NOT a rigorous mathematical proof or computer-assisted proof; rigorous validation via interval arithmetic remains future work.

- Strictly numerical candidates; NOT a rigorous or computer-assisted proof.
- Does not resolve the 3D Navier-Stokes Millennium Problem.

## Where to inspect the evidence

| Assertion | Relationship | Sources |
| --- | --- | --- |
| Discovers smooth unstable self-similar blow-up profiles in 1D CCF, 2D IPM, and 2D Boussinesq with residuals O(10^-8) to O(10^-13). | `supports` | [Discovery of Unstable Singularities](https://arxiv.org/abs/2509.14185) |

### Source locators

- **[Discovery of Unstable Singularities](https://arxiv.org/abs/2509.14185)** — Yongji Wang, Mehdi Bennani, James Martens, Sebastien Racaniere, Sam Blackwell, Alex Matthews, Alex Davies, Ray Jiang et al. (`preprint`, `primary-originator`, checked `2026-12-25`, arXiv `2509.14185`, rev `v1`). Locator: Multi-stage PINNs for 1D CCF, 2D IPM, and 2D Boussinesq unstable self-similar profiles.

### Related entries

- [`openai-navier-stokes-2026`](openai-navier-stokes-2026.md)

## Dated revision history

| Date | Field | Change | Reason |
| --- | --- | --- | --- |
| `2025-09-17` | `publication` | `—` -> `preprint` | Posted as arXiv:2509.14185. |
