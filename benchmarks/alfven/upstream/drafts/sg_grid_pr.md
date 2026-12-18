# xmetric: sample theta and zeta on the periodic grid that xstgap and AE3D assume

xmetric sampled $\theta_k = 2\pi(k-1)/(N-1)$, repeating the endpoint, while xstgap and AE3D transform the samples as $2\pi(k-1)/N$. This PR samples $2\pi(k-1)/N$ in the metric loop (https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/metric_element_create_ver8.46.f#L404-L405) and uses the matching weight $(2\pi)^2/(N_\theta N_\zeta)$ for the optional surface area. The two visualization grids further down stay closed on purpose.

With `ith = izt = 80`, the continuum moves from 0.2 to 0.5 % off two independent codes to their 1e-5 level of agreement. The figure is in the issue.

Fixes #ISSUE

Chris&AI
