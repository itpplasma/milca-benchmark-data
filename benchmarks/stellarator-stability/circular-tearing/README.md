# Tearing mode of a circular torus: MILCA and M3D-C1

Growth rates of the (2, -1) tearing mode with an ideal wall on the edge: major radius 10 m, minor
radius 1 m, R B_phi = 6.5 T m, q = 1.106 on the axis, mass density 3.344e-7 kg/m^3, resistivity 5e-5 Ohm m,
kinematic viscosity 0.154 m^2/s and a uniform pressure. Evaluation:
[stability-benchmarks.md](https://github.com/itpplasma/milca/blob/main/docs/stability-benchmarks.md#tearing-mode-of-a-rotating-ellipse).

| File | Content |
|---|---|
| `milca/pP.nml`, `.txt` | input file and output of `mhd_stability`, P the pressure in B^2/mu_0 at 1 T, rates in 1/s |
| `m3dc1/runs.tsv` | edge pressure and time step of the M3D-C1 runs |
| `m3dc1/history/` | kinetic and magnetic energy over time |
| `m3dc1/growth.tsv` | growth rates of the amplitude, written by `evaluate.py` |
| `m3dc1/C1input` | complete input of the run k-g3 |

M3D-C1 is commit 90226c7a of [PrincetonUniversity/M3DC1](https://github.com/PrincetonUniversity/M3DC1),
complex 2D version, in units of 1 T, 1 m and unit density: 1 1/s is 6.4825e-7. The equilibrium comes from
`tokamak_vmecpp.py` of the
[MILCA benchmark directory](https://github.com/itpplasma/milca/tree/main/benchmarks/stellarator-stability) with
`R0 = 10, F0 = 6.5, Q0 = 1.106, BETA = 0, K = 1`: a VMEC++ file for MILCA, where the uniform pressure is added to `pres` and
`presf`, and a geqdsk file for M3D-C1.
