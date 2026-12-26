"""Major radius on the axis and on two flux surfaces of VMEC files. python surfaces.py WOUT..."""
import sys

import netCDF4
import numpy as np

POINTS = [(theta, phi, s) for theta, phi in ((0, 0), (np.pi, 0), (0, np.pi/2), (np.pi, np.pi/2))
          for s in ((0, .25, .5) if theta == 0 else (.25, .5))]


def radii(path):
    data = netCDF4.Dataset(path)
    r = np.array(data['rmnc'][:])
    s = np.linspace(0, 1, len(r))
    return [np.interp(x, s, (r*np.cos(data['xm'][:]*t - data['xn'][:]*p)).sum(1)) for t, p, x in POINTS]


print('file', *(f'theta={t/np.pi:.0f}pi,phi={p/np.pi:.1f}pi,s={x}' for t, p, x in POINTS), sep='\t')
for path in sys.argv[1:]:
    print(path, *(f'{r:.6f}' for r in radii(path)), sep='\t')
