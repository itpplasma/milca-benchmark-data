# Stellarator with anisotropic pressure

Rotating ellipse with two field periods, R_0 = 3 m, a = 1 m and a bi-Maxwellian species with T_perp = 3 T_par, solved with ANIMEC (VMEC with
anisotropic pressure) and the nested solver of MILCA. Both use the same parallel pressure h(s, B), equation (24c) of
[the MILCA documentation](https://github.com/itpplasma/milca/blob/main/docs/spline-fourier-map.md#anisotropic-pressure).

| case | pressure (kPa) | parallel pressure at B = B_c (kPa) | B_c (T) |
|---|---|---|---|
| `iso` | 40 (1 - s) | 0 | - |
| `cross` | 20 (1 - s) | 20 (1 - s) | 1, inside the plasma |
| `below` | 20 (1 - s) | 20 (1 - s) | 2, above the field everywhere |

- `surfaces.tsv` holds the major radius in m on the axis and on the surfaces s = 1/4 and 1/2 where theta is 0 and pi. There the poloidal angles
  of the codes agree by symmetry. Rows `animec_CASE_NS` with NS surfaces, `milca_CASE_N` with N radial elements of degree 3.
- `input.CASE` is the input of ANIMEC for 201 surfaces. For fewer, cut `NS_ARRAY`. `CASE.nml` is the input of MILCA with 20 elements. The rows with 14
  elements have `map_mpol = 11, map_ntor = 6`.
- ANIMEC is the directory `ANIMEC` of commit 85aaed808 of [STELLOPT](https://github.com/PrincetonUniversity/STELLOPT) (MIT), built with LIBSTELL of
  7db5c70d, `animec.patch` for the changed library and `unused.f90` in place of two missing routines, which these inputs do not reach. VMEC2000 of
  7db5c70d itself does not build with `-D_ANIMEC`: `pfac` in `wrout.f` and the subroutine `an_pressure` are missing.

```sh
xanimec cross
nested_equilibrium --config cross.nml
python surfaces.py wout_cross.nc wout_milca_cross.nc
```
