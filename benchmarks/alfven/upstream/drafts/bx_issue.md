# Docs: sign of pmns_b in boozmn files and the meaning of read_wout(flux)

Two places in the documentation contradict the code.

1. The note in `docs/source/theory.rst` (https://github.com/hiddenSymmetries/booz_xform/blob/21aff118735de4255641aa1b64fc7ab35e8c9767/docs/source/theory.rst#L63-L68) says that the C++/Python code uses $\nu = \zeta_B - \zeta_0$ "consistently throughout the code and output files". The code writes `pmns_b = -numns_b` (https://github.com/hiddenSymmetries/booz_xform/blob/21aff118735de4255641aa1b64fc7ab35e8c9767/src/_booz_xform/write_boozmn.cpp#L118) and negates it again on reading (https://github.com/hiddenSymmetries/booz_xform/blob/21aff118735de4255641aa1b64fc7ab35e8c9767/src/_booz_xform/read_boozmn.cpp#L83). The files therefore hold $\zeta_0 - \zeta_B$, as in the Fortran code, which the NetCDF attribute states correctly. A converter written from the note gets the toroidal angle of every non-axisymmetric surface mirrored. One such converter had this bug for 3D cases until it was fixed.

2. The `read_wout` docstring says "flux: If true, the poloidal flux is read" (https://github.com/hiddenSymmetries/booz_xform/blob/21aff118735de4255641aa1b64fc7ab35e8c9767/src/_booz_xform/bindings.cpp#L24). The flag controls whether the toroidal flux, its derivative, the poloidal flux and the pressure are read (https://github.com/hiddenSymmetries/booz_xform/blob/21aff118735de4255641aa1b64fc7ab35e8c9767/src/_booz_xform/read_wout.cpp#L34-L43). Without it, `write_boozmn` stores zeros in `phi_b`, `phip_b`, `chi_b` and `pres_b` (https://github.com/hiddenSymmetries/booz_xform/blob/21aff118735de4255641aa1b64fc7ab35e8c9767/src/_booz_xform/write_boozmn.cpp#L90-L95), so readers that take the edge flux from `phi_b` get zero.

The fix is to correct both texts.

Chris&AI
