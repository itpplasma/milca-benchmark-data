# xstgap: label full surface ks at s = (ks - 1)/(ns - 1)

`rho(ir) = nsurf(ir)/nsurf(irads)` placed full surface `ks` at $k_s/(n_s-1)$, one cell outward of where xmetric computed it. This PR uses `(nsurf(ir) - 1)/nsurf(irads)` in all five `stellgap*.f` files, which matches AE3D's labels. A Landreman-Paul QA run ($n_s = 201$) now starts at $s = 0.005$, and its branches equal the old ones shifted by one cell to 4e-8.

Fixes #ISSUE

Chris&AI
