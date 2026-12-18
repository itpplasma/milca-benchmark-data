"""Precise QA of Knyazev et al. (2026): MILCA continuum and global modes against the archived STELLGAP continuum and AE3D gap band.

Usage: FAX_DIR=<ALFVEX checkout> plot_band.py GLOBAL_TXT [GLOBAL_TXT ...]   (alfven_global outputs; writes out/band.png)
"""
import os
import sys

import numpy as np

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib.pyplot as plt  # noqa: E402

fx = np.load(os.environ["FAX_DIR"] + "/tests/data/knyazev_qa.npz")  # ALFVEX fixture reduced from the Zenodo archive
cont = np.loadtxt("out/cont.txt")
fig, ax = plt.subplots(figsize=(7.5, 5.5))
for col in fx["sg_khz"].T:
    ax.plot(np.sqrt(fx["sg_s"]), col, color="0.8", lw=2.5, zorder=1)
ax.plot([], [], color="0.8", lw=2.5, label="STELLGAP continuum (archive)")
ax.scatter(np.sqrt(cont[:, 0]), cont[:, 1], s=1, color="k", zorder=2, label="MILCA continuum")
peak = lambda v: fx["ae_s"][np.argmax((v.astype(float) ** 2).sum(1))]  # noqa: E731
ax.scatter([np.sqrt(peak(v)) for v in fx["band_vec"]], fx["band_khz"], marker="s", s=28, facecolor="none",
           edgecolor="tab:blue", zorder=3, label="AE3D band modes (archive)")
ax.scatter([np.sqrt(peak(fx["global_vec"]))], [30.309], marker="*", s=120, color="tab:blue", zorder=4,
           label="AE3D global mode, 30.31 kHz")
for path, mk in zip(sys.argv[1:], ["o", "^"]):
    g = np.loadtxt(path)
    ax.scatter(np.sqrt(g[:, 4]), g[:, 0], marker=mk, s=14, color="tab:red", zorder=5, label=f"MILCA global, {path}")
ax.set_xlim(0, 1)
ax.set_ylim(15, 45)
ax.set_xlabel("r/a = √s")
ax.set_ylabel("f (kHz)")
ax.set_title("Precise QA (Knyazev et al. 2026), n = 0 mod 2, 162 harmonics")
ax.legend(fontsize=7, loc="upper right")
fig.tight_layout()
fig.savefig("out/band.png", dpi=150)
