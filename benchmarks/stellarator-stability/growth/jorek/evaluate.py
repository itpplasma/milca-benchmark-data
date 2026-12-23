"""Growth rates of JOREK runs: evaluate.py RUNS_DIR

Reads RUNS_DIR/<case>-<run>/macroscopic_vars.dat for the runs in runs.tsv, writes history/<run>.tsv (time, magnetic and
kinetic energy of toroidal mode number 1, JOREK units) and growth.tsv. The growth rate is that of the amplitude,
0.5 d ln(E_mag)/dt in 1/s, over the time span `window` before t_end, which
lies in the linear phase. drift is its change from the span before.
"""
import csv
import sys
from pathlib import Path

import numpy as np

TIME_UNIT = {"w7a": 6.482912854e-7, "ell": 6.482433e-7}  # s, sqrt(mu0 rho0) of the runs

here = Path(__file__).parent
(here / "history").mkdir(exist_ok=True)
with open(here / "runs.tsv") as f:
    runs = list(csv.DictReader(f, delimiter="\t"))
rows = []
for run in runs:
    data = []
    for line in open(Path(sys.argv[1]) / f"{run['case']}-{run['run']}" / "macroscopic_vars.dat"):
        word = line.split()
        if word[:1] == ["@energies:"] and "%" not in line:
            value = [float(w) for w in word[1:]]
            modes = (len(value) - 1) // 2
            data.append((value[0], value[2], value[2 + modes]))
    # Mode 1 exists in the full-torus part of a run only.
    t, magnetic, kinetic = np.array([d for d in data if d[1] > 0]).T
    np.savetxt(here / "history" / f"{run['run']}.tsv", np.c_[t, magnetic, kinetic], fmt="%.6g", delimiter="\t",
               header="time\tmagnetic_energy\tkinetic_energy", comments="")

    def rate(t1, t0):
        return 0.5 * np.log(np.interp(t1, t, magnetic) / np.interp(t0, t, magnetic)) / (t1 - t0) / TIME_UNIT[run["case"]]

    end, span = float(run["t_end"]), float(run["window"])
    assert t[-1] >= end
    last, before = rate(end, end - span), rate(end - span, end - 2 * span)
    rows.append([*run.values(), f"{last:.4g}", f"{abs(last - before):.1g}"])
with open(here / "growth.tsv", "w") as f:
    print(*runs[0], "growth_rate", "drift", sep="\t", file=f)
    for row in rows:
        print(*row, sep="\t", file=f)
