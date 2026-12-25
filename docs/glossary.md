# Glossary & Controlled Vocabulary

[Back to README](../README.md) · [Methodology](methodology.md)

## Disambiguating "Singularity"

- **Awesome Singularity (this project)**: A bibliographic, evidence-tracked study of accelerating AI-assisted discovery in mathematics, algorithms, and science. It makes **no claim** that artificial superintelligence has arrived.
- **Mathematical singularity**: A point or time where a mathematical object (such as a solution to a fluid PDE like 3D Euler or Navier-Stokes) ceases to be smooth or well-defined (finite-time blowup). Entries in PDEs use "singularity" strictly in this technical mathematical sense.

## Result kinds (`kind`)

- `new-theorem`: Proof of a previously open mathematical statement or new structural bridge theorem.
- `new-proof`: Substantive new proof or resolution of an existing problem or conjecture.
- `counterexample`: Explicit construction refuting a prior conjecture.
- `bound`: Quantitative tightening (upper or lower) of an open mathematical constant or exponent.
- `construction`: Explicit finite or asymptotic combinatorial/geometric object establishing a new record.
- `conjecture`: AI-guided formulation of a new mathematical conjecture with partial structural results.
- `formalization`: Large-scale machine-checked formalization deciding or classifying a mathematical domain.
- `computational-observation`: Empirical pattern or high-precision numerical discovery (explicitly distinguished from rigorous proof).
- `algorithm`: Verifiable algorithmic scheme or certified computational tool improving complexity or certification coverage.
- `scientific-prediction`: Computational prediction in natural science (e.g., protein structure, DFT crystal stability) without experimental synthesis.
- `experimental-discovery`: AI-guided scientific candidate validated in wet-lab or physical experiments.
- `system-benchmark` / `bulk-catalog`: Reference-only records excluded from discovery counts.

## Formal evidence levels

- `artifact-linked`: A formal proof repository or certificate is publicly linked by the originators, without independent replay verified here.
- `author-checked`: Originators report automated checker success (e.g., Lean kernel or `drat-trim`), not yet independently audited across all claims.
- `independently-replayed`: Independent third-party verification or open continuous-integration replay is documented with target scope and exit status.
