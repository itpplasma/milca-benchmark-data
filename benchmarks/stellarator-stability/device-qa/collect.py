"""Write rates.tsv from the outputs in runs/."""
import re
from pathlib import Path

here = Path(__file__).parent
with open(here / "rates.tsv", "w") as out:
    print("run", "s", "growth_rate", "m", "n", sep="\t", file=out)
    for path in sorted((here / "runs").glob("*.txt")):
        text = path.read_text()
        if m := re.search(r"^growth rate\s+(\S+) 1/s, dominant \(m, n\)\s+(-?\d+)\s+(-?\d+)", text, re.M):
            print(path.stem, "", *m.groups(), sep="\t", file=out)
        for s, rest in re.findall(r"^s\s+(\S+): (.*)", text, re.M):
            m = re.search(r"growth rate\s+(\S+)", rest)
            print(path.stem, s, m.group(1) if m else 0, "", "", sep="\t", file=out)
