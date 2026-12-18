"""Perturbation file without repeated surfaces for MILCA's spline reader.

Usage: unique_pert.py IN OUT
The golden-record fixture repeats its last surface.
"""
import re
import sys

lines = open(sys.argv[1]).read().splitlines(keepends=True)
hdr = [i for i, ln in enumerate(lines) if ln.strip().startswith("s ") and "iota" in ln]
out, seen = lines[:hdr[0]], set()
for j, i in enumerate(hdr):
    end = hdr[j + 1] if j + 1 < len(hdr) else len(lines)
    s = float(lines[i + 2].split()[0])
    if s in seen:
        continue
    seen.add(s)
    out += lines[i:end]
for k, ln in enumerate(out):
    if ln.strip().startswith("m0b"):
        f = out[k + 1].split()
        f[2] = str(len(seen))
        out[k + 1] = "  " + "   ".join(f) + "\n"
        break
open(sys.argv[2], "w").writelines(out)
