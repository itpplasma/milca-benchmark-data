# External kink with a resistive wall: MILCA and M3D-C1

Growth rates of the ideal external kink (2, -1) with a closed resistive wall, for a
cylinder with uniform current and for a circular tokamak with analytic profiles.
Evaluation: [stability-benchmarks.md](https://github.com/itpplasma/milca/blob/main/docs/stability-benchmarks.md#external-kink-with-a-resistive-wall).

| File | Content |
|---|---|
| `milca/` | tokamak: input file of `mhd_stability` and program output of each run |
| `openings/` | tokamak with openings in the wall and with shorted coils: input file and output of `mhd_stability`, `coils.py` writes the coil files |
| `m3dc1/runs.tsv` | M3D-C1 runs: wall thickness in m, mesh refinement and changed input values |
| `m3dc1/runs_free_field.tsv` | the same with the toroidal field free at the outer boundary (`iconst_bz = 0`), all other runs hold it. `mesh` is the refinement or a file of `mesh/` |
| `m3dc1/mesh/` | meshes of the cylinder with cells of 1.25 to 5 mm at the faces of the wall |
| `m3dc1/history/` | kinetic and magnetic energy over time |
| `m3dc1/growth.tsv` | growth rates of the amplitude, written by `evaluate.py` |
| `m3dc1/C1input.*` | complete inputs of the runs rf-a (cylinder) and n3-z1 (tokamak) |
| `m3dc1/ring_mesh.py`, `tri2smb.cc` | mesh of plasma, wall and vacuum |
| `m3dc1/eqdsk_perturbation.patch` | initial perturbation for an equilibrium read from a geqdsk file |

M3D-C1 is commit 90226c7a of [PrincetonUniversity/M3DC1](https://github.com/PrincetonUniversity/M3DC1),
complex 2D version. Its units are 1 T, 1 m and unit density. `eta_wall` is in units of mu_0 v_A times 1 m.
The meshes are `ring_mesh.py 1.2 0.04 5 rw REFINEMENT 0 1.06` for the cylinder and
`ring_mesh.py 1.3 THICKNESS 4 rw REFINEMENT 5 1.16` for the tokamak.

`tokamak_vmecpp.py` of the
[MILCA benchmark directory](https://github.com/itpplasma/milca/tree/main/benchmarks/stellarator-stability)
writes the VMEC++ equilibrium for MILCA and the geqdsk file for M3D-C1.

`denoff` and `dendelt` are the position and half width of the density step, in units of the normalized flux.
Runs with `eta_wall` = 1 have no effective wall. The run n3-e1 reads a geqdsk file of 1025 points, all others 513.
The runs n3-j* have `iohmic_heating = 0` and `irad_heating = 0`.

The runs with a free toroidal field are the ones of the comparison. A held one adds a force at the boundary that an ideal
wall does not have. In the runs rw-b-dt and rw-c-e3t10 the kinetic energy holds a part that does not grow with the mode.
The magnetic energy gives the rate there.

The magnetic energy of the run n3-z3 grows faster than its kinetic energy. It gives no growth rate.
