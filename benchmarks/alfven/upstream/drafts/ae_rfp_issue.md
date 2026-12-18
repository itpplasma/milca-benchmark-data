# iota_inv_pf is set at one stale index, so the RFP option reads unset values

In

```fortran
do k=1,ns
 rho(k) = dble(k)/dble(ns+1)
 r_pt = rho(k)
 iota_inv_pf(m) = iotapf(m)/(iotaf(m)**2)
```

(https://github.com/ORNL-Fusion/AE3D/blob/383d327c53bf722026d7e432797ea37c50347b68/ae_solve_version31.f#L393-L396) the loop runs over `k`, but the assignment uses `m`, an index left over from an earlier loop. So at most one element of `iota_inv_pf` is set. With `lrfp = T`, the bending terms read `iota_inv_pf(m)` on every surface (https://github.com/ORNL-Fusion/AE3D/blob/383d327c53bf722026d7e432797ea37c50347b68/ae_solve_version31.f#L898-L910), so they use unset values. Tokamak and stellarator runs (`lrfp = F`) are not affected.

The fix is `iota_inv_pf(k) = iotapf(k)/(iotaf(k)**2)`.

Chris&AI
