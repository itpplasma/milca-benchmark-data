"""Energy of the poloidal field in n = 1 (J) against the time from its passage through 0.1 J: evaluate.py

Reads jorek/*.tsv (JOREK units) and milca/*.txt (s, J) and writes energies.tsv. JOREK's energies are scaled to the
energy of the equilibrium field in MILCA.
"""
from pathlib import Path

import numpy as np

JOREK_TIME = 6.482908364e-7  # s, sqrt(mu_0 rho_0)
here = Path(__file__).parent
runs = {}
for path in sorted((here / "milca").glob("*.txt")):
    rows = np.array([x.split() for x in path.read_text().splitlines()[2:] if len(x.split()) == 7], dtype=float)
    runs[f"MILCA {path.stem}"] = rows[:, 0], rows[:, 2]
equilibrium = rows[0, 1]
for path in sorted((here / "jorek").glob("*.tsv")):
    rows = np.loadtxt(path, skiprows=1)
    runs[f"JOREK {path.stem}"] = rows[:, 0] * JOREK_TIME, rows[:, 2] * equilibrium / rows[0, 1]
times = np.arange(-2, 46, 2)
with open(here / "energies.tsv", "w") as out:
    print("run", *(f"{t} ms" for t in times), sep="\t", file=out)
    for name, (t, energy) in runs.items():
        i = np.argmax(energy > 0.1)
        start = np.interp(np.log(0.1), np.log(energy[i - 1:i + 1]), t[i - 1:i + 1])
        values = np.interp(start + 1e-3 * times, t, energy, right=np.nan)
        print(name, *(f"{x:.4f}" for x in values), sep="\t", file=out)
