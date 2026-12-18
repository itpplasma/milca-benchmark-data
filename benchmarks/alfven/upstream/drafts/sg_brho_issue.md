# xmetric: the toroidal-current term of brho has the wrong sign

With $B^s = 0$,

$$B_s = -\frac{g^{s\theta} B_\theta + g^{s\zeta} B_\zeta}{g^{ss}}.$$

xmetric uses `jtorc` $= -$`buco_b` $= -B_\theta$ and `jpolc` = `bvco_b` $= B_\zeta$, so $B_s$ = `(gstsup*jtorc - gszsup*jpolc)/gsssup`. That is the variable `beta` (https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/metric_element_create_ver8.46.f#L544). The `brho` written to `ae_metric.dat` for AE3D is

```fortran
brho(lf,ks) = -(gstsup(lf,ks)*jtorc + gszsup(lf,ks)*jpolc)
 1                     /gsssup(lf,ks)
```

(https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/metric_element_create_ver8.46.f#L511-L512). The two differ by $2 g^{s\theta} I/g^{ss}$ and agree only without toroidal current.

On the CTOK test equilibrium, `brho` is 4e-3 to 5e-2 T m. $g_{s\theta} B^\theta + g_{s\zeta} B^\zeta$ from the covariant metric is 1e-6 to 1e-5 T m, and the corrected `brho` follows it:

![B_s on CTOK from brho as released, corrected, and from the covariant metric](https://raw.githubusercontent.com/itpplasma/Stellgap/report-figures/xmetric_brho.png)

AE3D uses `brho` in its pressure and parallel-current terms (https://github.com/ORNL-Fusion/AE3D/blob/383d327c53bf722026d7e432797ea37c50347b68/ae_solve_version31.f#L533-L548, https://github.com/ORNL-Fusion/AE3D/blob/383d327c53bf722026d7e432797ea37c50347b68/ae_solve_version31.f#L703). With the correction, the CTOK TAE of the AE3D test problem moves from 337.92 to 338.18 kHz.

Chris&AI
