# xmetric samples theta and zeta with the endpoint repeated, xstgap and AE3D transform them as a periodic grid

xmetric evaluates the metric at

```fortran
thetang = twopi*dble(kt-1)/dble(itheta-1)
zetang = twopi*dble(kz-1)/(dble(nfp)*dble(izeta-1))
```

(https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/metric_element_create_ver8.46.f#L404-L405), so both $\theta = 0$ and $\theta = 2\pi$ are sampled. xstgap (https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/stellgap_serial_ver5.f#L196-L197) and AE3D (https://github.com/ORNL-Fusion/AE3D/blob/383d327c53bf722026d7e432797ea37c50347b68/fourier_lib_module.f#L89-L90) Fourier-transform the same samples as if they were taken at $\theta_j = 2\pi j/N$, $j = 0, \dots, N-1$. The transform therefore sees $f(\theta N/(N-1))$, which is not periodic, and the Fourier coefficients of $|B|$, $g^{ss}$ and $\sqrt g$ get an error that grows with $m/N$.

Expected: with `ith = izt = 80` the continuum agrees with independent codes to their discretization error. Observed: it is 0.2 to 0.5 % off from MILCA (https://github.com/itpplasma/milca) and ALFVEX (https://github.com/uwplasma/fax), which agree with each other to about 1e-5. With xmetric sampling $2\pi(k-1)/N$ the difference drops to that level. The CTOK curve is the shipped test problem with `boozmn_ctok.nc`. Surface labels are at $(k-1)/(n_s-1)$ in both STELLGAP curves (see the surface-label issue).

![STELLGAP continuum against MILCA, xmetric as released and with the periodic grid](https://raw.githubusercontent.com/itpplasma/Stellgap/report-figures/stellgap_grid.png)

The fix divides by `itheta` and `izeta` in xmetric. The shipped test answers change with it.

Chris&AI
