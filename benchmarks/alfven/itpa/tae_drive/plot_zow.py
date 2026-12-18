"""ZOW growth rate of the ITPA TAE against the CAS3D-K (ZOW) line of Koenies et al. 2018."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

t, g = np.loadtxt("zow_scan.txt", unpack=True)
ref = np.loadtxt("cas3dk_zow_digitized.csv", delimiter=",", comments="#")
fig, ax = plt.subplots(figsize=(6.0, 4.2))
ax.plot(t, g / 1e3, "o-", color="#1f5fa8", label="MILCA tae_drive, zero orbit width")
ax.plot(ref[:, 0], ref[:, 1], "k.", ms=7, label="CAS3D-K (ZOW), Könies et al. 2018 fig. 1a")
ax.set_xlabel(r"fast-ion temperature $T_f$ [keV]")
ax.set_ylabel(r"growth rate $\gamma$ [$10^3$ s$^{-1}$]")
ax.set_xlim(0, 820)
ax.set_ylim(0, 100)
ax.grid(alpha=0.3)
ax.legend(frameon=False, loc="lower right")
ax.set_title("ITPA TAE, n = −6, thin-orbit fast-ion drive", fontsize=11)
fig.tight_layout()
fig.savefig("zow_gamma.png", dpi=150)
