# Ideal stability of LHD, W7-X and precise QA: MILCA and TERPSICHORE

`ledger.tsv` has one row per run. `Lambda` = omega^2 mu_0 rho R_0^2/B_0^2 is the
lowest eigenvalue, negative for an unstable mode, and empty when none lies below
the threshold. The modes are exp(i(m theta + n zeta)) with n counted over the full
torus.

| Column | Meaning |
|---|---|
| `surfaces` | flux surfaces of the VMEC++ equilibrium |
| `core_s` | normalised toroidal flux inside which MILCA sets the displacement to zero |
| `count_below` | eigenvalues below `threshold`, for TERPSICHORE below its shift |
| `output` | program output, for TERPSICHORE the eigenvalue lines of unit 16, with the input deck next to it |
| `settings` | MILCA command line without the wout file, for TERPSICHORE the raw eigenvalue in 1/m^2 and its factor to `Lambda` |

- The comparison uses the rows with 301 surfaces. Rows with 99 show the effect of
  the equilibrium grid.
- `terpsichore/lhd_surfaces.tsv`: both codes on 151, 301 and 601 surfaces with the decks M-*, written by `milca_terpsichore`.
  Compare the values extrapolated in the surfaces, of second order.
- W7-X: compare MILCA at `core_s` = 0.001 with TERPSICHORE at 601 surfaces.
- TERPSICHORE drops the harmonics (0, n) with n < 0 unless they stand in the row -n of its mode table. The decks
  here hold them there.
- QA at 1 % beta: Lambda is not converged in the range of n. n = -8 is nine times
  as unstable as n = -2.
- `qa-free-edge/nN.*`: precise QA at 1 % beta with a free edge and an ideal wall at twice the edge, n odd, |n| <= N, 301
  surfaces. Decks and output of both codes. `Lambda` of MILCA is with R_0 = 1 m and B_0 = 1.075 T, the eigenvalue of
  TERPSICHORE times 0.8653. The gap closes with the mode table, in which TERPSICHORE expands its vacuum potential.
- `milca/q3-2-*` to `q3-4-*` are the QA at 2 to 4 % beta, where neither code has
  a converged lowest eigenvalue.

Inputs and commands:
[MILCA benchmark directory](https://github.com/itpplasma/milca/tree/main/benchmarks/stellarator-stability).
Growth rates of ideal and resistive modes against M3D-C1, JOREK and published codes are in
[growth/](growth/README.md). The vacuum matrix and ideal limits against DCON and GPEC.jl are in [gpec/](gpec/README.md), a
tearing mode of a circular torus in [circular-tearing/](circular-tearing/README.md), its
saturation in [saturation/](saturation/README.md).
The stability report for the precise-QA coils at major radius 10.7 m is in [device-qa/](device-qa/README.md).
Evaluation: [stability-benchmarks.md](https://github.com/itpplasma/milca/blob/main/docs/stability-benchmarks.md).

## Sources

The boundaries are published: LHD in Nakamura et al., [PPPL-3092](https://www.osti.gov/biblio/39091) (1995), W7-X in
C. Nuehrenberg, [Phys. Plasmas 3, 2401](https://doi.org/10.1063/1.871924) (1996), QA in Landreman and Paul, Phys. Rev.
Lett. 128, 035001 (2022). All runs are our own, with VMEC++ (MIT), MILCA and
TERPSICHORE 1.2 (Apache-2.0) with the repairs of krystophny/terpsichore.
