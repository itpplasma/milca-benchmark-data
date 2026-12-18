# README: removing the last surface in booz_xform breaks the outermost surface of ae_metric.dat

Step (b) of the README says that the first and last VMEC surfaces are typically removed from the booz_xform run. xmetric (from ORNL-Fusion/Stellgap) forms each full surface of `ae_metric.dat` from the two neighbouring half surfaces. Without the last half surface, the outermost full surface is averaged with zeros, and xmetric only prints a warning. The same advice is in the Stellgap README, reported there as ORNL-Fusion/Stellgap#SGREADME.

The fix is to tell users in the README to keep all surfaces.

Chris&AI
