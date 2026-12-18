"""AE3D CTOK modes in a frequency window: f (kHz), dominant m, its peak, the second harmonic's share and the radial width.

Usage: modes.py RUN_DIR [fmin fmax]
"""
import sys
import numpy as np

d = sys.argv[1]
fmin, fmax = (float(x) for x in sys.argv[2:4]) if len(sys.argv) > 3 else (250.0, 345.0)
v = np.array(open(f"{d}/egn_mode_asci.dat").read().split(), dtype=float)
nmat, nmn, ns = (int(x) for x in v[:3])
p = 3
mn = v[p:p + 2 * nmn].reshape(nmn, 2).astype(int); p += 2 * nmn
dm = v[p:p + nmat]; p += nmat
rho = v[p:p + ns]; p += ns
vec = v[p:p + nmat * ns * nmn].reshape(nmat, ns, nmn)
f = np.sign(dm) * np.sqrt(np.abs(dm))
for j in np.argsort(f):
    if not fmin < f[j] < fmax:
        continue
    a = vec[j] ** 2
    w = a.sum(0)
    order = np.argsort(w)[::-1]
    prof = a.sum(1)
    k = prof.argmax()
    width = np.sum(prof > 0.25 * prof[k])
    print(f"{f[j]:8.2f}  m={mn[order[0], 0]:2d}/{mn[order[1], 0]:2d}  second={w[order[1]] / w[order[0]]:.2f}"
          f"  rho_peak={rho[k]:.3f}  width={width:3d}")
