"""Growth rate of each toroidal harmonic of linear M3D-C1 runs: harmonics.py RUNS_DIR

Compares the pressure perturbation in the last two time_NNN.h5 of each run in runs.tsv and writes harmonics.tsv: toroidal
mode number n over the full torus, its share in the mean square of the perturbation, its largest poloidal mode number m
and its growth rate 0.5 d ln(mean square)/dt between the times t0 and t1. The runs use VMEC coordinates.
"""
import csv
import sys
from pathlib import Path

import h5py
import numpy as np

SUB = 4  # toroidal samples per element


def harmonics(path):
    """Time, n and complex amplitude of each toroidal harmonic at the poloidal points x, y."""
    with h5py.File(path) as f:
        field, elements = f["fields/P"][:].astype(float), f["mesh/elements"][:]
        planes, periods = int(f["mesh"].attrs["nplanes"]), int(f["mesh"].attrs["nperiods"])
        time = float(f.attrs["time"])
    # An element holds a polynomial in two poloidal coordinates (20 terms) times a cubic in the angle. The first
    # poloidal term is the value at its corner (x, y). The axis is at (0, 0) and the plasma edge at radius 1.
    count, depth = len(field) // planes, elements[0, 8]
    powers = (depth * np.arange(SUB) / SUB)[:, None] ** np.arange(4)
    values = np.empty((planes * SUB, count))
    for p in range(planes):
        block = slice(p * count, (p + 1) * count)
        assert np.allclose(elements[block, 4:6], elements[:count, 4:6]) and np.isclose(elements[block, 9][0], p * depth)
        values[p * SUB:(p + 1) * SUB] = powers @ field[block][:, ::20].T
    amplitude = np.fft.rfft(values, axis=0)[1:planes // 2 + 1]
    return time, periods * np.arange(1, len(amplitude) + 1), amplitude, elements[:count, 4], elements[:count, 5]


def poloidal(amplitude, x, y):
    """Largest poloidal mode number where the amplitude is largest, in rings of width 0.05."""
    ring = np.minimum((np.hypot(x, y) * 20).astype(int), 19)
    power = [np.mean(np.abs(amplitude[ring == r]) ** 2) if np.sum(ring == r) > 60 else 0 for r in range(20)]
    inside = ring == np.argmax(power)
    m = np.arange(-24, 25)
    basis = np.exp(1j * np.outer(np.arctan2(y, x)[inside], m))
    return m[np.argmax(np.abs(np.linalg.lstsq(basis, amplitude[inside], rcond=1e-3)[0]))]


here = Path(__file__).parent
with open(here / "runs.tsv") as f, open(here / "harmonics.tsv", "w") as out:
    print("run", "n", "m", "share", "t0", "t1", "growth_rate", sep="\t", file=out)
    for run in csv.DictReader(f, delimiter="\t"):
        early, late = sorted((Path(sys.argv[1]) / run["run"]).glob("time_*.h5"))[-2:]
        t0, _, before, _, _ = harmonics(early)
        t1, n, after, x, y = harmonics(late)
        power0, power1 = (np.sum(np.abs(a) ** 2, axis=1) for a in (before, after))
        for k in range(len(n)):
            m, sign = poloidal(after[k], x, y), 1
            if m < 0 or (m == 0 and n[k] > 0):
                m, sign = -m, -1
            rate = 0.5 * np.log(power1[k] / power0[k]) / (t1 - t0)
            print(run["run"], sign * n[k], m, f"{power1[k] / power1.sum():.3f}", f"{t0:g}", f"{t1:g}", f"{rate:.4f}",
                  sep="\t", file=out)
