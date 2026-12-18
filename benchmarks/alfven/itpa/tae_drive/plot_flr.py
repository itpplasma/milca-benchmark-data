"""ITPA TAE growth rate of MILCA tae_drive with finite Larmor radius against Koenies et al. 2018 fig. 1b."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

tf, gf = np.loadtxt("fow_scan.txt", unpack=True)
tj, gj = np.loadtxt("flrj0_scan.txt", unpack=True)
tr, gr = np.loadtxt("flrring_scan.txt", unpack=True)
band = np.loadtxt("flr_band_digitized.csv", delimiter=",", comments="#")
fig, ax = plt.subplots(figsize=(6.4, 4.4))
ax.fill_between(band[:, 0], band[:, 1], band[:, 2], color="0.85", lw=0,
                label="FLR codes, mean ±20 % (fig. 1b)")
ax.plot(tf, gf / 1e3, ":", color="0.4", label="MILCA, finite orbit width, no FLR")
ax.plot(tj, gj / 1e3, "s--", color="#1f5fa8", ms=4, label=r"MILCA, FLR by $J_0(k_\perp\rho_L)$")
ax.plot(tr, gr / 1e3, "o-", color="#c0392b", ms=4, label=r"MILCA, FLR by gyro-ring average, $F(s_0)$")
tp, gp = np.loadtxt("flrringpos_scan.txt", unpack=True)
ax.plot(tp, gp / 1e3, "D-", color="#6c3483", ms=4, label=r"MILCA, gyro-ring, $F_0(s)$ at the position")
tb, gb = np.loadtxt("flrringbar_scan.txt", unpack=True)
ax.plot(tb, gb / 1e3, "o--", color="#c0392b", mfc="none", ms=4, label=r"MILCA, gyro-ring, $F(\bar s)$")
ax.set_xlabel(r"fast-ion temperature $T_f$ [keV]")
ax.set_ylabel(r"growth rate $\gamma$ [$10^3$ s$^{-1}$]")
ax.set_xlim(0, 820)
ax.set_ylim(0, 40)
ax.grid(alpha=0.3)
ax.legend(frameon=False, loc="upper left", fontsize=9)
ax.set_title("ITPA-EP TAE, n = −6, Maxwellian deuterons, with FLR", fontsize=11)
fig.tight_layout()
fig.savefig("gamma_flr.png", dpi=150)
