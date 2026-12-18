# README: keep the last half surface in the booz_xform run

The README advised removing the last VMEC surface from the booz_xform run, but xmetric needs it to form the outermost full surface (https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/metric_element_create_ver8.46.f#L341). This PR asks users to keep all surfaces and says why.

Fixes #ISSUE

Chris&AI
