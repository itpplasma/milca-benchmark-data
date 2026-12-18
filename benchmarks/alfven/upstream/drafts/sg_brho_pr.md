# xmetric: sign of the toroidal-current term in brho

`brho` was $-(g^{s\theta} I + g^{s\zeta} G)/g^{ss}$ with $I = -B_\theta$. $B^s = 0$ gives $B_s = (g^{s\theta} I - g^{s\zeta} G)/g^{ss}$, the expression xmetric already computes as `beta` two blocks further down. This PR uses it for `brho` (https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/metric_element_create_ver8.46.f#L511). On CTOK the corrected `brho` follows $g_{s\theta} B^\theta + g_{s\zeta} B^\zeta$ (figure in the issue), and the AE3D test TAE moves from 337.92 to 338.18 kHz.

Fixes #ISSUE

Chris&AI
