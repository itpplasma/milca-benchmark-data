# Stability report for precise quasi-axisymmetric coils

Free-boundary equilibrium with bootstrap current in the published precise-QA coils, scaled to major radius 10.7 m and
5.95 T, and its ideal growth rates without a wall and with an ideal wall. Evaluation:
[stability-benchmarks.md](https://github.com/itpplasma/milca/blob/main/docs/stability-benchmarks.md#stability-report-for-precise-quasi-axisymmetric-coils).

| File | Content |
|---|---|
| `coils.py`, `coils.qa` | scaling of `examples/1_Simple/inputs/biot_savart_opt.json` of [simsopt](https://github.com/hiddenSymmetries/simsopt) (MIT licence), and its result |
| `free_boundary.nml` | input of `nested_equilibrium` with the profiles of density and temperature. Writes `wout_free.nc` |
| `refine.py`, `fixed_boundary.nml` | the interior solved again on a finer grid: `refine.py` makes this input from `wout_free.nc`. It writes `wout_8_8_16.nc`, the equilibrium of all runs, in about two minutes |
| `runs/` | input and output of `mhd_stability` |
| `collect.py`, `rates.tsv` | growth rates read from `runs/` |

`n0-B` and `n1-B` are the families of even and odd n with an ideal wall at the edge harmonics m > 0 multiplied by B, `none`
without a wall. `h0*` and `h1*` vary the harmonics at 1.3: `c24` with 24 radial cells instead of 48, `m5` and `m8` with
5 and 8 more m on both sides, `k`, `k3` and `k4` with 3 and 4 instead of 2 neighbouring n. `ball` is the ballooning limit.
Growth rates are in 1/s for a mass density of 4.15e-7 kg/m^3.
