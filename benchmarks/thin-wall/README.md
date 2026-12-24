# Thin conductors: MILCA and ThinCurr

Decay times of the wall currents of a plate, a cylinder, a torus, a torus with a port and a wall in two parts, and the flux of
a coil through a loop at 1 kHz. Evaluation:
[stability-benchmarks.md](https://github.com/itpplasma/milca/blob/main/docs/stability-benchmarks.md#thin-conductors-against-thincurr).

| File | Content |
|---|---|
| `CASE-N.txt` | triangles, N cells along the shorter side |
| `CASE-N.milca` | MILCA: number of unknowns, complex flux in Wb per A, decay times in s |
| `CASE-N.tc` | ThinCurr, the same quantities |

ThinCurr is part of [OpenFUSIONToolkit](https://github.com/openfusiontoolkit/OpenFUSIONToolkit) 26.12. The scripts are in
[benchmarks/thin-wall](https://github.com/itpplasma/milca/tree/main/benchmarks/thin-wall) of MILCA.
