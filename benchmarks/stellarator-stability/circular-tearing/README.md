# Tearing mode of a circular torus: MILCA, M3D-C1 and JOREK

Growth rates of the (2, -1) tearing mode with an ideal wall on the edge: major radius 10 m, minor
radius 1 m, R B_phi = 6.5 T m, q = 1.106 on the axis, mass density 3.344e-7 kg/m^3, resistivity 5e-5 Ohm m,
kinematic viscosity 0.154 m^2/s and a uniform pressure. Evaluation:
[stability-benchmarks.md](https://github.com/itpplasma/milca/blob/main/docs/stability-benchmarks.md#tearing-mode-of-a-rotating-ellipse).

| File | Content |
|---|---|
| `milca/pP.nml`, `.txt` | input file and output of `mhd_stability`, P the pressure in B^2/mu_0 at 1 T, rates in 1/s |
| `milca/omegaW.nml`, `.txt` | the same torus without pressure, rotating with W rad/s |
| `milca/parallelN.nml`, `.txt` | with a parallel viscosity of N m^2/s |
| `milca/rR.nml`, `.txt` | major radius R in m with `R0 = R, F0 = 0.65 R` below, no pressure, viscosity 0.1546 m^2/s |
| `m3dc1/runs.tsv` | edge pressure, viscosity, time step and rotation of the M3D-C1 runs, a cylinder has `itor = 0`, `k-b-m64` a finer mesh. `density_advance` 0: density uniform in time (`idens = 0`) |
| `m3dc1/history/` | kinetic and magnetic energy over time |
| `m3dc1/growth.tsv` | growth rates of the amplitude, written by `evaluate.py` |
| `m3dc1/C1input` | complete input of the run k-b-bz010 |
| `jorek/history.tsv`, `in_full` | energies of toroidal mode number 1 over time in JOREK units (time unit 6.482433e-7 s) and input of the last step at 10 m |
| `jorek/growth.tsv` | major radius, grid, time step and growth rate at the end of each JOREK run. F0 = 0.65 T R0 |

M3D-C1 is commit 90226c7a of [PrincetonUniversity/M3DC1](https://github.com/PrincetonUniversity/M3DC1),
complex 2D version, in units of 1 T, 1 m and unit density: 1 1/s is 6.4825e-7. The equilibrium comes from
`tokamak_vmecpp.py` of the
[MILCA benchmark directory](https://github.com/itpplasma/milca/tree/main/benchmarks/stellarator-stability) with
`R0 = 10, F0 = 6.5, Q0 = 1.106, BETA = 0, K = 1`: a VMEC++ file for MILCA, where the uniform pressure is added to `pres` and
`presf`, and a geqdsk file for M3D-C1.

M3D-C1 does not start a perturbation for a geqdsk file. The runs use
[eqdsk_perturbation.patch](../wall/m3dc1/eqdsk_perturbation.patch). The rotating runs also set the toroidal velocity of the
equilibrium: `if(igs.eq.0 .and. alpha0.ne.0.) vz_field(0) = alpha0` before `call unload_eqdsk` in `init_eqdsk.f90`, with
`alpha0 = 1.2966e-4` at 200 rad/s and `1.9449e-4` at 300 rad/s.

JOREK is commit df1865c9 of [iterorganization/JOREK](https://github.com/iterorganization/JOREK), model 183, with the
resistivity above and 0.1546 m^2/s.
The M3D-C1 runs leave the toroidal field free at the wall (`iconst_bz = 0`). Held there it lowers the rates by 3 to 4 %.
