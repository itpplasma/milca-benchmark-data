"""Fixed-boundary input from the free-boundary result: refine.py wout_free.nc fixed_boundary.nml

The edge, the pressure and the rotational transform of the free-boundary equilibrium
are kept, the interior is solved again with 8 x 8 harmonics and 16 radial elements."""
import sys

import netCDF4
import numpy as np
from scipy.interpolate import CubicSpline

data = netCDF4.Dataset(sys.argv[1])
get = lambda name: np.array(data[name][:])
xm, xn, nfp = get("xm"), get("xn"), int(data["nfp"][...])
r, z, iota = get("rmnc"), get("zmns"), get("iotaf")
kept = abs(r[-1]) + abs(z[-1]) > 1e-5
out = ["&nested_input", "  nfp = %d, mpol = %d, ntor = %d, phiedge = %r," % (
    nfp, max(xm[kept]), max(abs(xn[kept]))/nfp, float(abs(get("phi")[-1])))]
for m, n, a, b in zip(xm[kept], xn[kept]/nfp, r[-1][kept], z[-1][kept]):
    out.append("  rbc(%d,%d) = %.12g, zbs(%d,%d) = %.12g," % (n, m, a, n, m, b))
knots = np.concatenate([[0, .0025, .01, .02, .035, .05, .075], np.linspace(.1, 1, 19)])
# the bootstrap current makes the transform a function of sqrt(s) at the axis
rho = np.sqrt(np.linspace(0, 1, len(iota)))
fit = CubicSpline(rho, iota)
at = np.sqrt(knots)
slopes = np.r_[(fit(np.sqrt(2e-4)) - fit(0))/2e-4, fit(at[1:], 1)/2/at[1:]]
numbers = lambda v: ", ".join("%.9g" % x for x in v)
out.append("  iota_type = 'hermite', n_knots = %d, profile_knots = %s," % (len(knots), numbers(knots)))
out.append("  iota_values = %s," % numbers(fit(at)))
out.append("  iota_slopes = %s," % numbers(slopes))
p0 = get("presf")[0]
out.append("  pressure(0) = %.8g, pressure(1) = %.8g, pressure(5) = %.8g, pressure(6) = %.8g," % (p0, -p0, -p0, p0))
axis = [(int(n/nfp), a, b) for m, n, a, b in zip(xm, xn, r[0], z[0]) if m == 0]
R, Z = {n: a for n, a, b in axis}, {n: b for n, a, b in axis}
out.append("  raxis_cc = %s, zaxis_cs = %s," % (
    ", ".join("%.6g" % R.get(n, 0) for n in range(4)), ", ".join("%.6g" % -Z.get(n, 0) for n in range(4))))
out.append("  discretisation = 'spline_fourier', map_mpol = 8, map_ntor = 8, radial_elements = 16, max_iterations = 400,")
out.append("  wout_file = 'wout_8_8_16.nc'")
out.append("/")
open(sys.argv[2], "w").write("\n".join(out) + "\n")
