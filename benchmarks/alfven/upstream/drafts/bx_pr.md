# Document the sign of pmns_b in boozmn files and what read_wout(flux) controls

The note in `theory.rst` now says that `pmns_b` and `pmnc_b` are written and read in the Fortran convention $\zeta_0 - \zeta_B = -\nu$, which is what `write_boozmn.cpp` and `read_boozmn.cpp` do. The `read_wout` docstring and its C++ comment now say that `flux=True` reads the toroidal flux, its derivative, the poloidal flux and the pressure, and that `phi_b`, `phip_b`, `chi_b` and `pres_b` are otherwise written as zeros. Only documentation changes.

Fixes #ISSUE

Chris&AI
