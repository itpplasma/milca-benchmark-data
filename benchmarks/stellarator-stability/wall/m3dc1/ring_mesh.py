"""Disc, wall ring and vacuum of a circular plasma for M3D-C1.

ring_mesh.py RW THICKNESS ROUT OUT REFINEMENT X0 FINE: writes OUT.txt (model) and OUT.tri (triangles for tri2smb).
RW middle of the wall, ROUT outer edge, X0 centre in R, radial step 15 mm/REFINEMENT from 0.82 m to FINE.
"""
import sys, numpy as np
from scipy.interpolate import make_interp_spline
rw, d, rout, out = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
ref, X0, fine = (float(a) for a in sys.argv[5:8])
r1, r2 = rw - d/2, rw + d/2
def seg(a, b, h): n = max(1, int(np.ceil((b - a)*ref/h))); return list(np.linspace(a, b, n + 1)[1:])
radii = seg(0, .72, .08) + seg(.72, .82, .035) + seg(.82, fine, .015) + seg(fine, r1, .03) + seg(r1, r2, d/2)
r, h = r2, .04
while r < rout - 1e-9:
    h *= 1.35; r += h/ref
    if rout - r < .7*h/ref: r = rout
    radii.append(r)
radii = np.array(radii); walls = {round(r1, 9): 0, round(r2, 9): 1, round(rout, 9): 2}
x, y, cls, par, tris, edges = [0.], [0.], [(2, 1)], [0.], [], []
face = 1; prev = None
for k, r in enumerate(radii):
    n = 2*int(round(min(6*(k + 1), 96*ref if r < 1.3 else max(40, 96*ref*(1.3/r)**.5))/2))
    loop = walls.get(round(r, 9)); ids = []
    for i in range(n):
        ids.append(len(x)); t = 2*np.pi*i/n; x.append(r*np.cos(t)); y.append(r*np.sin(t))
        if loop is None: cls.append((2, face)); par.append(0.)
        else:
            half = 0 if 2*i < n else 1
            if i in (0, n//2): cls.append((0, 2*loop + 1 + half)); par.append(0.)
            else: cls.append((1, 2*loop + 1 + half)); par.append(2*i/n - half)
    if loop is not None:
        for i in range(n): edges.append((ids[i], ids[(i + 1) % n], 2*loop + 1 + (0 if 2*i < n else 1)))
    if prev is None:
        for i in range(n): tris.append((0, ids[i], ids[(i + 1) % n], face))
    else:
        a, b, na, nb = 0, 0, len(prev), n
        while a < na or b < nb:
            if b < nb and (a == na or (b + 1)/nb <= (a + 1)/na + 1e-12):
                tris.append((prev[a % na], ids[b], ids[(b + 1) % nb], face)); b += 1
            else:
                tris.append((prev[a], ids[b % nb], prev[(a + 1) % na], face)); a += 1
    if loop is not None: face += 1
    prev = ids
area = sum((x[b]-x[a])*(y[c]-y[a]) - (x[c]-x[a])*(y[b]-y[a]) for a, b, c, _ in tris)/2
assert min((x[b]-x[a])*(y[c]-y[a]) - (x[c]-x[a])*(y[b]-y[a]) for a, b, c, _ in tris) > 0
print('vertices', len(x), 'triangles', len(tris), 'area/pi rout^2', area/np.pi/rout**2)
with open(out + '.tri', 'w') as f:
    f.write(f'{len(x)} {len(edges)} {len(tris)}\n')
    for i in range(len(x)): f.write(f'{x[i] + X0:.16g} {y[i]:.16g} {cls[i][0]} {cls[i][1]} {par[i]:.16g}\n')
    for e in edges: f.write('%d %d %d\n' % e)
    for t in tris: f.write('%d %d %d %d\n' % t)
with open(out + '.txt', 'w') as f:
    f.write('3 -1 1 2 3\n')
    for l, r in enumerate((r1, r2, rout)):
        f.write(f'{l+1} 2\n{2*l+1} {X0 + r:.12f} 0.0 0.0\n{2*l+2} {X0 - r:.12f} 0.0 0.0\n')
        for half in (0, 1):
            u = np.linspace(0, 1, 17); t = np.pi*(u + half); dt = np.pi
            der = lambda s: np.array([-r*np.sin(s)*dt, r*np.cos(s)*dt])
            sp = make_interp_spline(u, np.c_[r*np.cos(t), r*np.sin(t)], k=3, bc_type=([(1, der(t[0]))], [(1, der(t[-1]))]))
            f.write(f'{2*l+1+half} {2*l+1+half} {2*l+2-half} 3\n4 {len(sp.c)} ' + ' '.join(f'{v:.14g}' for v in sp.t) + ' ' + ' '.join(f'{X0 + p[0]:.14g} {p[1]:.14g}' for p in sp.c) + '\n')
    f.write('3\n1 1 1\n2 2 1 2\n3 2 2 3\n')
