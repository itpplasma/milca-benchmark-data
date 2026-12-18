# Set iota'/iota^2 on every surface for the RFP option

`iota_inv_pf(m)` was assigned inside `do k=1,ns` with a stale `m` (https://github.com/ORNL-Fusion/AE3D/blob/383d327c53bf722026d7e432797ea37c50347b68/ae_solve_version31.f#L396), so the RFP bending terms read unset values on all but one surface. This PR indexes the assignment with `k`. Runs with `lrfp = F` are unchanged, and the CTOK test problem gives the same eigenvalues as before, byte for byte.

Fixes #ISSUE

Chris&AI
