# README: removing the last surface in booz_xform breaks xmetric's outermost surface

Step (b) of the README says that the first and last VMEC surfaces are typically removed from the booz_xform run. xmetric forms each full surface from the two neighbouring half surfaces (https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/metric_element_create_ver8.46.f#L341). Without the last half surface, the outermost full surface is averaged with zeros, and xmetric only prints a warning (https://github.com/ORNL-Fusion/Stellgap/blob/9be3aa959bb36bd8c47e8598b6ed283e57a45336/metric_element_create_ver8.46.f#L280). The shipped CTOK `in_booz.ctok` lists surfaces 2 to 100 of 101, and its continuum at $s = 0.975$ is 17 % off from MILCA and ALFVEX, which read the half surfaces directly, against about 5e-5 on the inner surfaces once the grid and label issues are fixed.

The fix is to tell users in the README to keep all surfaces.

Chris&AI
