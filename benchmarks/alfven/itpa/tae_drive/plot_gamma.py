"""ITPA TAE growth rate of MILCA tae_drive (zero and finite orbit width) against Koenies et al. 2018 fig. 1a."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

tz, gz = np.loadtxt("zow_scan.txt", unpack=True)
tf, gf = np.loadtxt("fow_scan.txt", unpack=True)
cas = np.loadtxt("cas3dk_zow_digitized.csv", delimiter=",", comments="#")
band = np.loadtxt("zlr_band_digitized.csv", delimiter=",", comments="#")
fig, ax = plt.subplots(figsize=(6.4, 4.4))
ax.fill_between(band[:, 0], band[:, 1], band[:, 2], color="0.85", lw=0,
                label="ZLR codes, mean ±15 % (fig. 1a)")
ax.plot(cas[:, 0], cas[:, 1], "k.", ms=6, label="CAS3D-K, zero orbit width (fig. 1a)")
ax.plot(tz, gz / 1e3, "--", color="#1f5fa8", label="MILCA, zero orbit width")
ax.plot(tf, gf / 1e3, "o-", color="#c0392b", label=r"MILCA, finite orbit width, $F(s_0)$")
tp, gp = np.loadtxt("fowpos_scan.txt", unpack=True)
ax.plot(tp, gp / 1e3, "D-", color="#6c3483", ms=5, label=r"MILCA, finite orbit width, $F_0(s)$ at the position")
tb, gb = np.loadtxt("fowbar_scan.txt", unpack=True)
ax.plot(tb, gb / 1e3, "o--", color="#c0392b", mfc="none", label=r"MILCA, finite orbit width, $F(\bar s)$")
ax.set_xlabel(r"fast-ion temperature $T_f$ [keV]")
ax.set_ylabel(r"growth rate $\gamma$ [$10^3$ s$^{-1}$]")
ax.set_xlim(0, 820)
ax.set_ylim(0, 70)
ax.grid(alpha=0.3)
ax.legend(frameon=False, loc="lower right", fontsize=9)
ax.set_title("ITPA-EP TAE, n = −6, Maxwellian deuterons, no FLR", fontsize=11)
fig.tight_layout()
fig.savefig("gamma_fow.png", dpi=150)
