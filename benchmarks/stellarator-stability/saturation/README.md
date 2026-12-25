# Saturation of a tearing mode: MILCA and JOREK

The (2, -1) tearing mode of the [circular torus](../circular-tearing/README.md) with major radius 10 m, no pressure, resistivity
5e-5 Ohm m and kinematic viscosity 0.1546 m^2/s, from its growth to the saturated island. A loop voltage holds the current. Reduced
magnetohydrodynamics with the toroidal modes n <= 3. Evaluation:
[stability-benchmarks.md](https://github.com/itpplasma/milca/blob/main/docs/stability-benchmarks.md#saturation-of-a-tearing-mode).

| File | Content |
|---|---|
| `milca/rRpP*.nml`, `.txt` | input and output of `reduced_tearing` with R rings of elements of degree P, for degree 2 followed by the error allowed in a time step. Equilibrium `wout_circle.nc` from `tokamak_vmecpp.py`, as described in `examples/stability/tearing_evolution.nml` of MILCA |
| `milca/r12p3_viscosity_B2.txt` | `r12p3.nml` with a viscosity proportional to B^2 as in JOREK, 0.1546 m^2/s at the axis, in a variant of MILCA |
| `jorek/in_full` | input of the last part of the JOREK run `base` (model 183, 41 x 48 elements) |
| `jorek/*.tsv` | time and energies of the JOREK runs in JOREK units (time unit 6.482908e-7 s): `base`, 81 radial elements, 96 poloidal elements, half the time step |
| `energies.tsv` | energy of the poloidal field in n = 1 (J) against the time from its passage through 0.1 J, written by `evaluate.py` |
