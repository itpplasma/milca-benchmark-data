# Growth rates of stellarator modes: MILCA, M3D-C1, JOREK and published values

Linear growth rates of four stellarators. The equilibria are rebuilt from public
boundaries with VMEC++, by the scripts of the
[MILCA benchmark directory](https://github.com/itpplasma/milca/tree/main/benchmarks/stellarator-stability).
Evaluation: [stability-benchmarks.md](https://github.com/itpplasma/milca/blob/main/docs/stability-benchmarks.md).

| Case | Mode | Codes run here | Compared with |
|---|---|---|---|
| W7-A | tearing (2, -1), also with viscosity, ballooning n = 10 | MILCA, JOREK and M3D-C1 (tearing) | CASTOR3D, NIMSTELL and JOREK of Patil et al. |
| rotating ellipse | tearing (2, -1), ideal wall and free edge, also with viscosity | MILCA, JOREK and M3D-C1 (viscosity) | CASTOR3D and JOREK of Kocbay |
| quasi-helical (QH) | interchange (4, 4) | MILCA | CASTOR3D of Patil et al. |
| precise QA, 1 % beta | resistive pressure-driven modes, n even | MILCA, M3D-C1 | each other |

| File | Content |
|---|---|
| `milca.tsv` | MILCA runs: equilibrium script with arguments, unit of the growth rate, settings of `test_stellarator_benchmarks family`, or the input file of `mhd_stability` |
| `milca/` | program output of each run |
| `growth.tsv` | growth rates of these runs, written by `collect.py` |
| `m3dc1/` | M3D-C1 runs of the QA: `runs.tsv`, energies over time in `history/`, growth rate of the energy in `growth.tsv` and of each toroidal harmonic in `harmonics.tsv`, scripts |
| `m3dc1-tearing/` | M3D-C1 runs of the tearing modes with the toroidal field free at the wall (`iconst_bz = 0`): ellipse at 5e-5 Ohm m and 0.154 m^2/s, W7-A at 1.938e-6 Ohm m and 0.1 m^2/s. `runs.tsv` gives the time step, the toroidal planes and the time of the run with a larger step that each run continues, `history/` the energies, `growth.tsv` the growth rates of the amplitude over the last tenth of the run, `C1input.*` the inputs. `e399.nc` is the VMEC++ equilibrium of the ellipse with 399 surfaces, `wout_l2stel_w7a_like.nc` that of W7-A |
| `jorek/` | JOREK runs of the tearing modes of W7-A and the ellipse: `runs.tsv`, `history/`, `growth.tsv`, input of the last step, script |
| `published.tsv` | values read from figures of Patil et al., with figure number |
| `published_ellipse.tsv` | growth rates of Kocbay, Table 4.3 |

Growth rates are those of the amplitude, in 1/s for W7-A, the ellipse and QH. The QA uses the
units of M3D-C1: 1 T, 1 m and unit density, so that velocities are in v_A at 1 T.
Resistivity and kinematic viscosity are in the same units there. Modes are
exp(i(m theta + n zeta)) with n over the full torus. (m, n) and
(-m, -n) are the same mode, and `published.tsv` gives m and n without sign. `drift` is the
growth rate over the last 10 time units (JOREK: the `window` before `t_end`) minus that over the same time before.

## M3D-C1

Commit 90226c7a of [PrincetonUniversity/M3DC1](https://github.com/PrincetonUniversity/M3DC1),
real 3D stellarator build (`M3DC1_ENABLE_3D=ON`, `M3DC1_ENABLE_ST=ON`). The input is
`unstructured/regtest/NCSX/base` with these changes and the values of `runs.tsv`
(planes = `nplanes`, dt = `dt`, resistivity = `etar`, viscosity = `amu` = `amuc`):

```
linear=1 eqsubtract=1 nperiods=2 rzero=1. eps=1e-6 denm=1e-8 kappat=1e-8 kappar=0.
igaussian_heat_source=0 ibeam=0 vmec_filename='wout_qa.nc'
```

`wout_qa.nc` is `wout_qa_1.nc` of `qa_vmecpp.py 1 out`. The mesh with 3432 triangles is that
of the regression case refined once by `refine_circle.cc`, the one with 13728 twice. `evaluate.py RUNS_DIR` writes the
histories and energy growth rates, `harmonics.py RUNS_DIR` writes `harmonics.tsv` from the last
two field outputs of each run. Runs of the QA with viscosity 3e-6 became
unstable numerically, and runs of the QH gave no growth rate. They are not included.

## JOREK

Commit df1865c9 of [iterorganization/JOREK](https://github.com/iterorganization/JOREK),
model 183, a reduced model for stellarators. The runs follow the W7-A
tutorial `docs/howto/stellarator_setup.md` of that commit: GVEC 1.5.1, model 180 for
the initial state, relaxation with five periods, then the full torus with
`n_tor=21`. Differences from the tutorial:

- The equilibrium is `W7A_NS=199 w7a_vmecpp.py 1 0.01` instead of VMEC2000.
- MUMPS replaces STRUMPACK (`use_mumps`, `use_mumps_eq`, `use_mumps_prj`).
- `eta`, `visco`, `tstep` and the toroidal planes follow `runs.tsv`. `eta = 1.d-6` in JOREK units
  is 1.938e-6 Ohm m.
- `visco` is the kinematic viscosity over the squared field on the axis, computed by `milca_jorek from-milca`.

The ellipse has `n_tor = 7`, two field periods and the inputs written by `milca_jorek from-milca`.
`in_full.w7a` (run v01) and `in_full.ellipse` (run n41) are inputs of the last step.

The time unit is sqrt(mu_0 rho_0) = 6.4829e-7 s. `evaluate.py RUNS_DIR` writes the
histories of n = 1 and the growth rates. `t_end` in `runs.tsv` is the end of the time window.
The run e7 still drifts slowly at its end. The runs n41 and n81 end their linear phase at 19000.

## Sources

- S. Patil et al., Phys. Plasmas 33, 113901 (2026),
  [doi:10.1063/5.0351043](https://doi.org/10.1063/5.0351043).
- Ellipse: S. Kocbay, No-Wall Boundary Condition for Stellarators, report IPP 2026-23 (2026),
  [PDF](https://pure.mpg.de/rest/items/item_3738087_2/component/file_3738088/content).
- W7-A boundary and profiles: VMEC input in the JOREK tutorial above.
- QH boundary: M. Landreman, S. Buller and M. Drevlak,
  [doi:10.5281/zenodo.6810762](https://doi.org/10.5281/zenodo.6810762), CC BY 4.0.
- QA boundary: M. Landreman and E. Paul, Phys. Rev. Lett. 128, 035001 (2022),
  [doi:10.1103/PhysRevLett.128.035001](https://doi.org/10.1103/PhysRevLett.128.035001).
