"""Growth rates of the M3D-C1 runs of runs.tsv and runs_free_field.tsv: evaluate.py [RUNS_DIR]

With RUNS_DIR the energies are read from RUNS_DIR/<run>/C1ke into history/<run>.tsv. growth.tsv holds the growth
rates of the amplitude, half the slope of ln(energy), over the last tenth of the run, from the kinetic and from the
magnetic energy. The run is in the linear phase when both agree.
"""
import csv
import re
import sys
from pathlib import Path

import numpy as np

here = Path(__file__).parent
runs = []
for name in ("runs.tsv", "runs_free_field.tsv"):
    with open(here / name) as f:
        runs += [r["run"] for r in csv.DictReader(f, delimiter="\t")]
(here / "history").mkdir(exist_ok=True)
for run in runs if len(sys.argv) > 1 else []:
    if not (Path(sys.argv[1]) / run / "C1ke").exists():
        continue
    # Fortran drops the E of a three-digit exponent.
    lines = (re.sub(r"(\d)([-+]\d{3})(?=\s|$)", r"\1E\2", x).split() for x in open(Path(sys.argv[1]) / run / "C1ke"))
    # Columns 7 and 8 are the poloidal and toroidal magnetic energy, 4 to 6 the parts of the kinetic energy.
    energies = [[float(x[1]), float(x[2]), float(x[7]) + float(x[8])] for x in lines]
    np.savetxt(here / "history" / f"{run}.tsv", energies, fmt="%.6g",
               delimiter="\t", header="time\tkinetic_energy\tmagnetic_energy", comments="")
with open(here / "growth.tsv", "w") as out:
    print("run", "t_end", "growth_rate", "growth_rate_magnetic", sep="\t", file=out)
    for run in runs:
        t, *energies = np.loadtxt(here / "history" / f"{run}.tsv", skiprows=1).T
        last = t > 0.9 * t[-1]
        print(run, f"{t[-1]:g}", *(f"{np.polyfit(t[last], np.log(e[last]), 1)[0] / 2:.4g}" for e in energies),
              sep="\t", file=out)
