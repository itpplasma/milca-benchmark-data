# Vacuum matrix and ideal limits: MILCA, DCON and GPEC.jl

Evaluation: [stability-benchmarks.md](https://github.com/itpplasma/milca/blob/main/docs/stability-benchmarks.md#vacuum-matrix-and-beta-limit-against-dcon-and-gpecjl).

| File | Content |
|---|---|
| `vacuum_solovev.tsv` | eigenvalues of the vacuum energy matrix of a Solov'ev torus, n = 1, m = -15 to 11, with the factors m - nq |
| `vacuum_w7x.tsv` | the same for the W7-X standard boundary, mode families `n0`, n = n0 - 5, n0 and n0 + 5, m = -6 to 6, without these factors. Grids are points per field period |
| `limits.tsv` | smallest n = 1 energy of DCON (unstable if negative) and lowest eigenvalue Lambda = -(gamma R_0/v_A)^2 of MILCA |

`wall` is the distance of an ideal wall from the edge in units of half the extent of the plasma in R.
The Solov'ev torus has the central safety factor `q0`, the tokamak with peaked current the central pressure `p0_Pa`.
The scripts are `dcon_compare.py`, `vacuum_matrix.f90` and `gpec_vacuum.jl` of the
[MILCA benchmark directory](https://github.com/itpplasma/milca/tree/main/benchmarks/stellarator-stability#dcon-and-gpecjl).
DCON is commit 54991242 (1.6.0) of [GPEC](https://github.com/PrincetonUniversity/GPEC), GPEC.jl commit b6a28892d of
[OpenFUSIONToolkit/GPEC](https://github.com/OpenFUSIONToolkit/GPEC).
