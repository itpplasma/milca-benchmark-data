# xstgap labels full surface k at s = k/(ns-1) instead of (k-1)/(ns-1)

xmetric writes the full surfaces `ks = 2 ... ns-1`, which lie at $s = (k_s - 1)/(n_s - 1)$ (https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/metric_element_create_ver8.46.f#L274). xstgap reads `ks` into `nsurf` and sets

```fortran
rho(ir) = nsurf(ir)/nsurf(irads)
```

(https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/stellgap_serial_ver5.f#L673). The last surface is `ks = ns-1`, so this is $k_s/(n_s - 1)$, one radial cell outward. AE3D labels the same surfaces correctly as `rho(k) = dble(k)/dble(ns+1)` with `k = ks - 1`.

Expected: the first surface of a run with $n_s = 201$ is at $s = 1/200 = 0.005$. Observed: 0.01. The same line is in all five `stellgap*.f` files. The fix is `(nsurf(ir) - 1)/nsurf(irads)`. With it, the Landreman-Paul QA continuum starts at $s = 0.005$ and equals the old output shifted by one cell to 4e-8.

Chris&AI
