"""VMEC deck -> wout (VMEC++) -> boozmn (booz_xform, all half surfaces) -> .bc (libneo).

Usage: make_boozer.py INPUT OUT_DIR MBOZ NBOZ
LIBNEO_PYTHON points at libneo's python/ directory with booz_xform_to_bc,
LIBNEO_INTERPRETER at a Python with libneo installed.
"""
import os
import sys
from pathlib import Path

import booz_xform
import vmecpp

deck, out, mboz, nboz = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), int(sys.argv[3]), int(sys.argv[4])
out.mkdir(parents=True, exist_ok=True)
name = deck.name.removeprefix("input.")
wout = out / f"wout_{name}.nc"
if not wout.exists():
    result = vmecpp.run(vmecpp.VmecInput.from_file(deck))
    result.wout.save(wout)
b = booz_xform.Booz_xform()
b.read_wout(str(wout), True)  # flux=True: without it phi_b and phip_b stay zero
b.mboz, b.nboz = mboz, nboz
b.compute_surfs = list(range(b.ns_in))  # every half surface, the edge included
b.run()
boozmn = out / f"boozmn_{name}.nc"
b.write_boozmn(str(boozmn))

# libneo's .bc writers need its compiled extension: the installed interpreter.
import subprocess  # noqa: E402
subprocess.run([os.environ.get("LIBNEO_INTERPRETER", "/usr/bin/python3"), "-c",
                "import sys, libneo; libneo.__path__.insert(0, sys.argv[1]);"
                "from libneo.booz_xform_to_bc import main; main(sys.argv[2:])",
                os.path.join(os.environ["LIBNEO_PYTHON"], "libneo"), str(boozmn), str(out / f"{name}.bc")],
               check=True)
print(wout, boozmn, out / f"{name}.bc")
