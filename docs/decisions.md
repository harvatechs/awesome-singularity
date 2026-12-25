# Editorial Decisions & Owner Action Items

[Back to README](../README.md) · [Changelog](../CHANGELOG.md)

## Recorded Editorial Decisions (2026-12-25)

1. **Licensing finalized as MIT (`LICENSE`)**: Repository owner approved the MIT License for all original repository prose, structured catalog data, schemas, and scripts, with an explicit third-party exclusion notice covering external linked papers, proof repositories, logos, and code.
2. **Navier-Stokes (`openai-navier-stokes-2026`) kept in `queue`**: Although OpenAI published a 166-page manuscript and Lean 4 repository (`f9e8bc5`) claiming forced 3D blowup (Clay alternatives C and D), the work is unrefereed, leaves unforced alternatives (A) and (B) open, faces documented NL-to-Lean semantic mismatch critiques (`arXiv:2610.08144`), and remains under unhurried review by Clay Mathematics Institute.
3. **Arithmetic Tensor Geometry (`openai-arithmetic-tensor-geometry-2026`) kept in `queue`**: Resolved as accessible (`HTTP 200`) at pinned commit `25d68c0`, with date discrepancy logged (folder Dec 11, `main.tex` Dec 9, commit Dec 12). Kept in `queue` because `lean/docs/382.md` explicitly excludes general tensor bounds from the Lean Comparator and the manuscript is unrefereed.
4. **Planar Unit Distance Disproof (`openai-unit-distance-disproof-2026`) promoted to `catalog`**: Promoted with exact quantifier preservation ("for infinitely many positive integers n", not all sufficiently large n, and not exact maximum), companion external remarks (`arXiv:2605.20695`), and multiple accepted community Lean 4 formalizations on LeanEval.
5. **Erdos Problem #333 (`erdos-333-rediscovery-2025`) placed in `archive`**: Retained visibly as a cautionary record showing that a correct Lean proof can still be non-novel when it reproduces prior literature (Erdos & Newman, 1977).
6. **Hyra open math vs. benchmarks separated**: Distinct open-problem manuscripts in `Tencent-Hunyuan/Hyra-results` (commit `c418ac7`) are cataloged individually with explicit scope caveats (e.g., Yau counterexample `pi_1 = (Z/6)^2` leaves simply connected case open), while HYM140, leaderboard records, and open models are isolated in `ref-hyra-benchmark-suite`.
7. **GNoME (`gnome-crystal-stability-predictions-2023`) marked `challenged`**: Classified strictly as `scientific-prediction` (not experimental synthesis) and linked directly to Cheetham & Seshadri (2024, *Chemistry of Materials*).
