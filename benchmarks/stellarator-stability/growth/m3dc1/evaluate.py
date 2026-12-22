"""Growth rates of M3D-C1 runs: evaluate.py RUNS_DIR

Reads RUNS_DIR/<run>/C1.h5 for the runs in runs.tsv, writes history/<run>.tsv (time, kinetic energy) and growth.tsv.
The growth rate is that of the amplitude, 0.5 d ln(E)/dt, over the last ten time units. drift is its change from the
ten time units before.
"""
import csv
import sys
from pathlib import Path

import h5py
import numpy as np

here = Path(__file__).parent
(here / "history").mkdir(exist_ok=True)
with open(here / "runs.tsv") as f:
    runs = list(csv.DictReader(f, delimiter="\t"))
rows = []
for run in runs:
    with h5py.File(Path(sys.argv[1]) / run["run"] / "C1.h5") as f:
        s = f["scalars"]
        t = s["time"][:].astype(float)
        energy = sum(s[name][:].astype(float) for name in ("E_KP", "E_KT", "E_K3"))
    np.savetxt(here / "history" / f"{run['run']}.tsv", np.c_[t, energy], fmt="%.6g", delimiter="\t",
               header="time\tkinetic_energy", comments="")

    def rate(t1, t0):
        return 0.5 * np.log(np.interp(t1, t, energy) / np.interp(t0, t, energy)) / (t1 - t0)

    end = t[-1]
    last, before = rate(end, end - 10), rate(end - 10, end - 20) if end >= 20.5 else np.nan
    rows.append([*run.values(), f"{end:g}", f"{last:.4f}", f"{last - before:.1e}"])
with open(here / "growth.tsv", "w") as f:
    f.write("\t".join([*runs[0], "t_end", "growth_rate", "drift"]) + "\n")
    f.writelines("\t".join(r) + "\n" for r in rows)
