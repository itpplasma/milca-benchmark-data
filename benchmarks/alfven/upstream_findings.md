# Defects and documentation gaps in the comparison codes

Found while matching MILCA's Alfvén continuum and global modes against STELLGAP, AE3D, ALFVEX and booz_xform.
Reported 2026-12-17: Stellgap issues #7-#10 with PRs #11-#14, AE3D issues #2, #3, #6 with PRs #4, #5,
booz_xform issue #31 with PR #32, ALFVEX issue #123. The AE3D `iota'` PR waits for the open point of #6.

| code, version | finding | evidence | effect |
|---|---|---|---|
| STELLGAP `xmetric` (ORNL-Fusion/Stellgap 9be3aa9), also feeds AE3D | samples `theta_k = 2 pi (k-1)/(ith-1)`, `zeta_k = 2 pi (k-1)/(nfp (izt-1))` (endpoint repeated), while `xstgap` and AE3D's `fourier_lib_module.f` transform the same data as `2 pi (k-1)/ith` | `stellgap_grid_check.png`: dividing by `ith`, `izt` in `xmetric` brings STELLGAP to MILCA from 2.3e-3 to 1.1e-6 (QA), 1.8e-3 to 4.3e-6 (W7-X), 4.9e-3 to 7e-5 (CTOK, `s < 0.94`) mean | every STELLGAP continuum off by 0.2 to 0.5 %, AE3D CTOK modes move by up to 1 % |
| STELLGAP `xstgap` | labels full surface `ks` as `ks/(ns-1)`, it lies at `(ks-1)/(ns-1)` (`rho(ir) = nsurf(ir)/nsurf(irads)`), AE3D labels it correctly | same figure, red curve needs the shift | radial position one cell outward |
| `xmetric` | `brho = -(g^st I + g^sz G)/g^ss` with `I = -buco`, so the toroidal-current term has the wrong sign. `B_s = (g^st I - g^sz G)/g^ss` is the unused `beta` two lines below | CTOK at one point: `B_s` from the lower metric 1e-6, `beta` 1e-6, `brho` -4e-2. Zero toroidal current (QA): all agree | AE3D pressure and `J_par` terms wrong with toroidal current. With `brho` corrected AE3D's CTOK TAE goes 337.92 to 338.18 kHz, the value FAX finds with `J_par` off |
| AE3D v31 `ae_solve_version31.f` | `iota_inv_pf(m) = ...` inside `do k` writes with the stale index `m`, array never read | source line 396 | out-of-range write risk only |
| AE3D v31 | `iota'` terms of the bending blocks, e.g. the `f f` cross term `- gss_djds iota' (k_i m_j - k_j m_i)` is antisymmetric where `d_s(J k f)` gives the symmetric `k_i m_j + k_j m_i` | source, and FAX `docs/comparisons.md` (instrumented AE3D: CTOK TAE 338 kHz moves to 259 to 266 kHz once corrected) | AE3D CTOK TAE not reproducible by ALFVEX or MILCA. Reproduced here (`ctok/ae3d/modes.py`): term-2 transposition, symmetric term-3 cross term and the `g^st` sign give 258.7, 264.3, 266.1 kHz; terms 6, 7 and the `kprl_j` of line 936 shift < 0.4 kHz |
| AE3D v31 | `djds`, `djdt`, `djdz` differentiate `B/(iota I - G)` = `-jfcn` (checked on CTOK), so `w dw` cross terms carry the opposite sign; `element` multiplies `bb` by `rho_int_1drv_a/b`, which sum to zero, so the symmetric part of `bb` drops out | instrumented build; restoring the symmetric part (element diagonal or integration by parts) makes the CTOK spectrum unstable | open, AE3D #6 |
| STELLGAP README | asks to drop the last VMEC surface in booz_xform, `xmetric` needs the outer half surface (it averages with it and only warns) | shipped CTOK `boozmn` lacks it: 17 % error at `s = 0.975` | edge surfaces wrong |
| booz_xform (hiddenSymmetries 21aff11) `docs/source/theory.rst` | note says the C++/Python code writes `nu = zeta_B - zeta_0` to its output files, `write_boozmn.cpp` writes `pmns_b = -nu` like the Fortran code (the NetCDF attribute is right) | source | led to the sign error in libneo's `.bc` converters (fixed in libneo #554) |
| booz_xform `read_wout` docstring | "flux: If true, the poloidal flux is read" but it controls `phi_b`, `phip_b`, `chi_b`, `pres_b`, written as zero otherwise | `read_wout.cpp`, `write_boozmn.cpp` | `.bc` files with zero flux |

ALFVEX 2.1.0 shares the CTOK TAE gap mode with MILCA to 7e-4 (266.98 against 267.17 kHz, peak `s = 0.435`, `m = 2`). ALFVEX puts
`phi = 0` at `s = 1`, MILCA at the last surface of the file, which moves the CTOK edge modes near `s = 0.95`.
