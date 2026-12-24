"""Scale the precise-QA coils of simsopt: coils.py biot_savart_opt.json coils.qa"""
import sys

from simsopt._core.optimizable import load

LENGTH = 1.7/0.16667  # m, minor radius 1.7 m
FIELD = 5.86          # T per unit field of the file
coils = load(sys.argv[1]).coils
with open(sys.argv[2], "w") as f:
    f.write("periods 2\nbegin filament\nmirror NIL\n")
    for coil in coils:
        points = coil.curve.gamma()*LENGTH
        current = coil.current.get_value()*LENGTH*FIELD
        for k in range(len(points) + 1):
            end = k == len(points)
            f.write("%.14e %.14e %.14e %.14e%s\n" % (
                *points[k % len(points)], 0.0 if end else current, " 1 modular" if end else ""))
    f.write("end\n")
