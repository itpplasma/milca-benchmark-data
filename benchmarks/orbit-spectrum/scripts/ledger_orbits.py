"""Compare MILCA's orbit spectrum with NEO-RT's resonance ledger, root by root.

Usage: ledger_orbits.py RUN_DIR N_TOR [N_ROWS]
N_TOR is the toroidal mode in MILCA's chart (the file's n with phi turned around)
MILCA uses NEO-RT's harmonic labels.
RUN_DIR holds NEO-RT's in_file, in_file_pert, driftorbit_magfie_param.out and
ledger.txt. MILCA (MILCA_BUILD/orbit_spectrum) evaluates the same (class, eta)
orbits; the table compares omega_theta, Omega_phi, tau_b and |H|^2 at the
ledger's speed.
"""
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

run = Path(sys.argv[1]).resolve()
n_tor = int(sys.argv[2])
nrows = int(sys.argv[3]) if len(sys.argv) > 3 else 12
e, amu = 1.602176634e-19, 1.66053906660e-27
par = {}
for line in (run / "driftorbit_magfie_param.out").read_text().splitlines():
    if "=" in line:
        k, v = line.split(":", 1)[1].split("=")
        try:
            par[k.strip()] = float(v)
        except ValueError:
            pass
cols = "s species mth mph branch ux eta Omth Omph residual dres_deta taub Hmn2 att w dT istate".split()
rows = [ln.split() for ln in (run / "ledger.txt").read_text().splitlines() if not ln.startswith("#")]
rng = np.random.default_rng(1)
pick = rng.choice(len(rows), size=min(nrows, len(rows)), replace=False)
rows = [rows[i] for i in sorted(pick)]
# MILCA turns the left-handed chart around: NEO-RT co-passing is MILCA counter-passing.
cls = {"cop": 2, "ctr": 1, "trap": 3}
a_mass = float((run / "plasma.in").read_text().splitlines()[1].split()[1])
mass = a_mass * amu
vth = par["vth"] * 1e-2
mbs = sorted({int(r[2]) for r in rows})
mb_lo, mb_hi = -12, 12
inp = run / "milca_orbits.in"
with open(inp, "w") as fh:
    fh.write(f"{run/'in_file'}\n{run/'in_file_pert_unique'}\n{float(rows[0][0])} {n_tor} 128\n")
    fh.write(f"{a_mass} 1 1e19 0 1000 0 {par['Om_tE']}\n{mb_lo} {mb_hi} 3 1e-6\n{len(rows)}\n")
    for r in rows:
        fh.write(f"{cls[r[4]]} {float(r[6])*1e4!r}\n")
proc = subprocess.run([str(Path(os.environ["MILCA_BUILD"]) / "orbit_spectrum"), str(inp)],
                      capture_output=True, text=True, check=True)
out = proc.stdout.split("\n")
iota_m = float([l for l in proc.stderr.splitlines() if "B_min" in l][0].split()[-2])
chart = np.sign(iota_m / par["iota"])  # -1: MILCA turned the file's phi around
print(f"{'cls':>4} {'mth':>4} {'eta':>11} {'Omth ratio':>11} {'Omph ratio':>11} {'taub ratio':>11} "
      f"{'|H|^2':>11}")
for r, line in zip(rows, [l for l in out if l.strip()]):
    if "no orbit" in line:
        print(f"{r[4]:>4} {int(r[2]):4d} {float(r[6]):11.4e}  no MILCA orbit")
        continue
    m = np.array(line.split(), dtype=float)
    v = float(r[5]) * vth
    tau_hat, om_hat, dr_hat = m[2], m[3], m[4]
    h2 = m[5:]
    mth = int(r[2])
    omth = om_hat * v
    drift = dr_hat * mass / e * v * v
    om_te = chart * par["Om_tE"]
    if r[4] == "trap":
        omph = chart * (om_te + drift)
    else:
        omph = chart * (om_te + omth / iota_m + drift)
    ekin = 0.5 * mass * 1e3 * (v * 1e2) ** 2  # erg
    h2_ref = float(r[12]) / ekin**2
    get = lambda mm: h2[mm - mb_lo] if mb_lo <= mm <= mb_hi else np.nan
    print(f"{r[4]:>4} {mth:4d} {float(r[6]):11.4e} {omth/float(r[7]):11.6f} {omph/float(r[8]):11.6f} "
          f"{(tau_hat/v)/float(r[11]):11.6f} {get(mth)/h2_ref:11.6f}")
