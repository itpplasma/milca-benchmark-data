"""Growth rates of the MILCA runs of milca.tsv: python3 collect.py

Reads milca/<run>.txt and writes growth.tsv, one row per mode. A resistive run prints
Gamma = gamma R0/v_A, an ideal one Lambda = -Gamma^2. rate_unit is v_A/R0 in 1/s for W7-A and
QH and B0/R0 in the units of M3D-C1 (1 T, 1 m, unit density) for QA.
"""
import csv
import re
from pathlib import Path

here = Path(__file__).parent
number = r"(-?\d\.\d+E[-+]\d+)"
resistive = re.compile(rf"Gamma\s+{number}\s+{number}, residual\s*(\S+), dominant \(m, n\)\s*(-?\d+)\s*(-?\d+), share\s*(\S+),")
ideal = re.compile(rf"Lambda\s+{number}, dominant \(m, n\)\s*(-?\d+)\s*(-?\d+), share\s*([\d.]+)")
with open(here / "milca.tsv") as f, open(here / "growth.tsv", "w") as out:
    out.write("run\tgrowth_rate\tfrequency\tm\tn\tshare\n")
    for run in csv.DictReader(f, delimiter="\t"):
        text = (here / "milca" / f"{run['run']}.txt").read_text()
        unit = float(run["rate_unit"])
        modes = [(float(g) * unit, float(w) * unit, m, n, share) for g, w, _, m, n, share in resistive.findall(text)]
        modes += [((-float(v)) ** 0.5 * unit, 0.0, m, n, share) for v, m, n, share in ideal.findall(text) if float(v) < 0]
        for g, w, m, n, share in modes:
            w = 0.0 if abs(w) < 1e-6 * abs(g) else w
            out.write(f"{run['run']}\t{g:.4g}\t{w:.2g}\t{m}\t{n}\t{share}\n")
