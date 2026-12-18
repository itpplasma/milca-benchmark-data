"""Figures for the upstream STELLGAP reports.

stellgap_grid.png: STELLGAP continuum against MILCA, xmetric as released and with
the periodic grid, surface labels at (k - 1)/(ns - 1) in both, ALFVEX against MILCA
as the level at which two independent codes agree.
xmetric_brho.png: B_s on CTOK at theta = 2 pi 6/31 from xmetric's brho, as released and
corrected, against g_st B^theta + g_sz B^zeta from the covariant metric
(ctok_brho_diag.txt: ks, lower-metric B_s, brho, corrected brho, I, written by an
instrumented xmetric -itheta 32 -izeta 8 on boozmn_ctok.nc, ns = 101).
"""
import os
import sys
import tomllib
from pathlib import Path

import numpy as np

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib.pyplot as plt  # noqa: E402

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from stellgap_grid_check import errors  # noqa: E402

names = {"qa": "Landreman-Paul QA, n = 1 family", "w7x": "W7-X beta 4 %, n = 1 family",
         "ctok": "CTOK tokamak, n = 2"}
fig, axes = plt.subplots(1, 3, figsize=(14, 4), sharey=True)
for ax, key in zip(axes, ["qa", "w7x", "ctok"]):
    root = here.parent / key
    case = tomllib.loads((root / "case.toml").read_text())
    shift = case["stellgap_shift"]
    s, e_old = errors(root, case, "stellgap", shift)
    s2, e_new = errors(root, case, "stellgap_opengrid", shift)
    nh = len(case["harmonics"])
    lines = (root / "out/milca.in").read_text().split("\n")
    ns = int(lines[3 + nh])
    sm = np.array([float(x) for x in lines[4 + nh:4 + nh + ns]])
    fm = np.loadtxt(root / "out/milca.txt")[:, 1].reshape(ns, nh)
    fa = np.load(root / "out/alfvex.npz")["khz"]
    keep = sm < case.get("check_s_max", 1.0)
    ea = np.linalg.norm(fa - fm, axis=1) / np.linalg.norm(fm, axis=1)
    ax.semilogy(np.sqrt(s), e_old, "C0", label="STELLGAP, xmetric as released")
    ax.semilogy(np.sqrt(s2), e_new, "C3", label="STELLGAP, xmetric periodic grid")
    ax.semilogy(np.sqrt(sm[keep]), ea[keep], "k:", label="ALFVEX")
    ax.set_title(names[key])
    ax.set_xlabel(r"$r/a=\sqrt{s}$")
    ax.grid(alpha=0.3)
axes[0].set_ylabel("relative L2 difference of all\ncontinuum branches from MILCA")
axes[0].legend(fontsize=8, loc="lower left")
fig.tight_layout()
fig.savefig(here / "stellgap_grid.png", dpi=130)

d = np.loadtxt(here / "ctok_brho_diag.txt")[:-1]  # the last full surface lacks its outer half surface in this boozmn
s = (d[:, 0] - 1) / 100
fig, ax = plt.subplots(figsize=(6, 4))
ax.semilogy(np.sqrt(s), np.abs(d[:, 2]), "C0", label="brho as released")
ax.semilogy(np.sqrt(s), np.abs(d[:, 3]), "C3", label="brho corrected")
ax.semilogy(np.sqrt(s), np.abs(d[:, 1]), "k:", label=r"$g_{s\theta}B^\theta+g_{s\zeta}B^\zeta$")
ax.set_xlabel(r"$r/a=\sqrt{s}$")
ax.set_ylabel(r"$|B_s|$ (T m)")
ax.set_title(r"CTOK, $\theta = 2\pi\cdot 6/31$")
ax.grid(alpha=0.3)
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(here / "xmetric_brho.png", dpi=130)
