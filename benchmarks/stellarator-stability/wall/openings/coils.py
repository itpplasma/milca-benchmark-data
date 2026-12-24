"""Closed conductors on the surface at 1.3 times the edge of the circular tokamak, in MAKEGRID format.

coils.r10 to coils.r80: poloidal rings. coils.s12, s42, s82: 1, 4 and 8 loops around the section times 10 around the torus.
"""
import numpy as np

R0, A, PERIODS = 5.0, 1.3, 5


def write(name, curves):
    with open(name, "w") as out:
        out.write(f"periods {PERIODS}\nbegin filament\nmirror NIL\n")
        for number, (theta, phi) in enumerate(curves, 1):
            r = R0 + A * np.cos(theta)
            points = np.c_[r * np.cos(phi), r * np.sin(phi), A * np.sin(theta), np.ones_like(r)]
            points[-1, 3] = 0
            for i, row in enumerate(points):
                end = f" {number} C{number}" if i == len(points) - 1 else ""
                out.write(" ".join(f"{v:.12e}" for v in row) + end + "\n")
        out.write("end\n")


def loops(sections, around):
    width = np.pi / 2 if sections == 1 else 2 * np.pi / sections
    t, p = (width - 0.08) / 2, (2 * np.pi / around - 0.02) / 2
    s = np.linspace(-1, 1, 31)
    theta = np.r_[t * s, np.full(30, t), -t * s[1:], np.full(30, -t)]
    phi = np.r_[np.full(31, -p), p * s[1:], np.full(30, p), -p * s[1:]]
    for j in range(sections):
        for q in range(around):
            yield 2 * np.pi * j / sections + theta, 2 * np.pi * (q + 0.5) / around + phi


angle = np.linspace(0, 2 * np.pi, 121)
for count in (10, 20, 40, 80):
    write(f"coils.r{count}", [(angle, np.full(121, 2 * np.pi * (k + 0.5) / count)) for k in range(count)])
for sections in (1, 4, 8):
    write(f"coils.s{sections}2", loops(sections, 10))
