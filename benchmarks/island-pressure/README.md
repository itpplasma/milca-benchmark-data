# Island with pressure: M3D-C1

M3D-C1 runs of a pressurised (2, 1) magnetic island in a torus with R0/a = 3. The case and the comparison with MILCA are in
[island-pressure-jorek](https://github.com/itpplasma/milca/tree/main/benchmarks/island-pressure-jorek#m3d-c1). Units: a = |B| = rho = mu_0 = 1.

| File | Content |
|---|---|
| `c21.tsv` | resonant field \|c21\| in units of 1e-4 at the radii u = 0.65, 0.70 and 0.75 of every field output. `eta` is resistivity and viscosity, `dt` the time step |
| `C1input` | input, with `@ETA@` = `@MU@` = `eta`, `@DT@` = `dt`, `@PL@` = 12 toroidal planes, `@BZ@` = 0, `@NT@` time steps |
| `mesh.tri`, `disc.txt` | triangles of one plane and the model of the boundary |

A run with a smaller or larger time step continues another one: c10 from c, d10 and f from d, g10 and g20 from f, h40 from g20.
Each run is still relaxing at its end by up to 0.3 %. The comparison extrapolates in time and in the time step.

Commit 90226c7a of [PrincetonUniversity/M3DC1](https://github.com/PrincetonUniversity/M3DC1), real 3D build. The factor `ri_79` of the
Gaussian heat source in `unstructured/transport.f90` is removed, because the case has a source without 1/R.
