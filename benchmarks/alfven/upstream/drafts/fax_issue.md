# STELLGAP's continuum offset comes from its metric grid, and AE3D's brho has a sign error

Two causes for differences that `docs/comparisons.md` lists as open or gated.

1. The 4.2e-3 (CTOK) and 3.0e-3 (precise QA) mean differences from STELLGAP come from STELLGAP's `xmetric`. It samples $\theta = 2\pi (k-1)/(N-1)$ with the endpoint repeated, while `xstgap` transforms the samples as $2\pi (k-1)/N$ (ORNL-Fusion/Stellgap#GRID). With that fixed and the one-cell label shift you already correct, STELLGAP agrees with ALFVEX and MILCA (https://github.com/itpplasma/milca) to their mutual 1e-5 level:

![STELLGAP continuum against MILCA, xmetric as released and periodic, ALFVEX for reference](https://raw.githubusercontent.com/itpplasma/Stellgap/report-figures/stellgap_grid.png)

The STELLGAP gates could then be tightened against a corrected reference.

2. `xmetric` writes AE3D's `brho` with the wrong sign on the toroidal-current term, $-(g^{s\theta} I + g^{s\zeta} G)/g^{ss}$ instead of $(g^{s\theta} I - g^{s\zeta} G)/g^{ss}$ with $I = -B_\theta$ (ORNL-Fusion/Stellgap#BRHO). This is likely the "radial field component with an rms of 1.3e-2 to 3.6e-2" in `docs/comparisons.md`. With `brho` corrected, AE3D's CTOK TAE moves from 337.92 to 338.18 kHz, the value you get with the $J_\parallel$ term off. The $J_\parallel$ block mismatch may have the same cause. We have not checked that.

Chris&AI
