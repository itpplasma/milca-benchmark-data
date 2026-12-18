"""Resonant NTV torque per harmonic: MILCA's orbit spectrum against NEO-RT.

Usage: torque_compare.py RUN_DIR
RUN_DIR holds milca_torque.out (orbit_spectrum torque mode) and NEO-RT runs in
RUN_DIR (vsteps 512) and RUN_DIR/vs8192. MILCA's chart is the mirror of the
file's (phi -> -phi): MILCA's co-passing
orbits are NEO-RT's counter-passing ones and the torque changes sign.
Writes out/torque.png and out/summary.json.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib.pyplot as plt  # noqa: E402

run = Path(sys.argv[1]).resolve()
milca = np.loadtxt(run / "milca_torque.out")
mb = milca[:, 0].astype(int)
# MILCA columns co, ctr, trapped -> NEO-RT order co, ctr, trapped at mth = -mb.
t_milca = {m: (-milca[k, 2], -milca[k, 1], -milca[k, 3]) for k, m in enumerate(mb)}


def neort(path):
    d = np.loadtxt(path / "driftorbit_torque_integral.out")
    return {int(r[0]): tuple(1e-7 * r[1:4]) for r in d}


ref = neort(run / "vs8192")
coarse = neort(run)
labels = ["co-passing", "counter-passing", "trapped"]
mth = sorted(ref)
fig, axes = plt.subplots(2, 1, figsize=(7.5, 7), sharex=True, height_ratios=[2, 1])
rows = []
for c, lab in enumerate(labels):
    r = np.array([ref[m][c] for m in mth])
    mi = np.array([t_milca.get(m, (0, 0, 0))[c] for m in mth])
    co = np.array([coarse[m][c] for m in mth])
    keep = np.abs(r) > 1e-6 * max(abs(sum(ref[m][c2] for c2 in range(3))) for m in mth)
    col = f"C{c}"
    axes[0].semilogy(np.array(mth)[keep], np.abs(r[keep]), "o", color=col, mfc="none", ms=8,
                     label=f"NEO-RT, {lab}")
    axes[0].semilogy(np.array(mth)[keep], np.abs(mi[keep]), "x", color=col, ms=6,
                     label=f"MILCA, {lab}")
    rel = np.where(keep, np.abs(mi / np.where(r == 0, np.nan, r) - 1), np.nan)
    rel_c = np.where(keep, np.abs(co / np.where(r == 0, np.nan, r) - 1), np.nan)
    axes[1].semilogy(mth, rel, "x-", color=col, label=f"MILCA, {lab}")
    axes[1].semilogy(mth, rel_c, ":", color=col, label=f"NEO-RT 512 speeds, {lab}")
    for m, a, b, cc in zip(mth, r, mi, co):
        if a != 0:
            rows.append(dict(mth=m, orbits=lab, neort_8192=a, neort_512=cc, milca=b))
tot_ref = sum(sum(v) for v in ref.values())
tot_milca = sum(sum(v) for v in t_milca.values())
axes[0].set_ylabel("|dT/ds| per harmonic (N m)")
axes[0].set_title("NTV torque on deuterium, AUG-like case of NEO-RT, s = 0.5, n = -2")
axes[0].legend(fontsize=7, ncol=2)
axes[1].set_xlabel("bounce harmonic mth (NEO-RT labels)")
axes[1].set_ylabel("relative difference\nto NEO-RT, 8192 speeds")
axes[1].legend(fontsize=6, ncol=2)
axes[1].grid(alpha=0.3)
fig.tight_layout()
(run / "out").mkdir(exist_ok=True)
fig.savefig(run / "out" / "torque.png", dpi=150)
summary = dict(total_neort_8192=tot_ref, total_milca=tot_milca,
               total_relative=abs(tot_milca / tot_ref - 1), harmonics=rows)
(run / "out" / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
print(json.dumps({k: v for k, v in summary.items() if k != "harmonics"}, indent=1))
big = sorted(rows, key=lambda r: -abs(r["neort_8192"]))[:10]
for r in big:
    print(f"{r['mth']:4d} {r['orbits']:>16} NEO-RT {r['neort_8192']:+.5e} MILCA {r['milca']:+.5e} "
          f"rel {abs(r['milca']/r['neort_8192']-1):.1e}  (512: {abs(r['neort_512']/r['neort_8192']-1):.1e})")
