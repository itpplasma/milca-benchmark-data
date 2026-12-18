"""MILCA against STELLGAP as released and with xmetric's angle grid made periodic.

Usage: stellgap_grid_check.py OUT.png CASE.toml...
Each case needs out/milca.{in,txt} from continuum_compare.py, stellgap/ from
run_stellgap.py and stellgap_opengrid/ from run_stellgap.py with STELLGAP_TOOLS
pointing at an xmetric whose theta, zeta grid is 2 pi k/N instead of 2 pi k/(N - 1).
"""
import json
import os
import sys
import tomllib
from pathlib import Path

import numpy as np

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib.pyplot as plt  # noqa: E402


def errors(root, case, run, shift):
    nh = len(case["harmonics"])
    lines = (root / "out/milca.in").read_text().split("\n")
    ns = int(lines[3 + nh])
    s = np.array([float(x) for x in lines[4 + nh:4 + nh + ns]])
    f = np.loadtxt(root / "out/milca.txt")[:, 1].reshape(ns, nh)
    ref = np.load(root / run / "stellgap_continuum.npz")
    sr = ref["s"] - shift
    inside = (s > sr[0]) & (s < sr[-1]) & (s < case.get("check_s_max", 1.0))
    e = np.stack([np.interp(s[inside], sr, col) for col in ref["khz"].T], axis=1)
    return s[inside], np.linalg.norm(f[inside] - e, axis=1) / np.linalg.norm(e, axis=1)


def main():
    out = Path(sys.argv[1])
    cases = [Path(p).resolve() for p in sys.argv[2:]]
    fig, axes = plt.subplots(1, len(cases), figsize=(5 * len(cases), 4), sharey=True)
    summary = {}
    for ax, path in zip(np.atleast_1d(axes), cases):
        case = tomllib.loads(path.read_text())
        root = path.parent
        shift = case["stellgap_shift"]
        rows = [("released, labels as written", "stellgap", 0.0, "C7"),
                ("released, labels (k-1)/(ns-1)", "stellgap", shift, "C0"),
                ("periodic grid, labels (k-1)/(ns-1)", "stellgap_opengrid", shift, "C3")]
        summary[root.name] = {}
        for label, run, sh, color in rows:
            s, err = errors(root, case, run, sh)
            ax.semilogy(np.sqrt(s), err, color=color, label=label)
            summary[root.name][label] = {"mean": float(err.mean()), "median": float(np.median(err)),
                                         "max": float(err.max())}
        ax.set_title(case["title"].split(",")[0].split(" (")[0])
        ax.set_xlabel("r/a = √s")
        ax.grid(alpha=0.3)
    np.atleast_1d(axes)[0].set_ylabel("relative L2 difference of the branches,\nSTELLGAP against MILCA")
    np.atleast_1d(axes)[0].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    out.with_suffix(".json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
