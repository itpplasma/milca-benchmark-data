#!/usr/bin/env python3
"""Repository rules that can be checked: run before every commit, CI runs it on every push and pull request.

Every tracked file has a manifest row with origin, open licence and the right number of files. No file, file name or
member of a compressed file holds a machine path, a credential or a discharge number, and no file exceeds 2 MB.
"""
import csv
import fnmatch
import io
import os
import re
import subprocess
import sys
import zipfile

LICENCES = {"CC-BY-4.0", "CC0-1.0", "MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0"}
COLUMNS = ["path", "files", "content", "origin", "licence", "producer"]
MAX_BYTES = 2_000_000
FORBIDDEN = {
    "absolute path of a machine": rb"(?<![\w.}])/(?:home|Users|mnt|scratch|proj|afs|private)/[\w.-]+",
    "credential": rb"BEGIN [A-Z ]*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}|AKIA[0-9A-Z]{16}",
    "discharge number": (
        rb"(?i)(?<![a-z])(?:shot|discharge|pulse|shot_?(?:number|no|nr)|(?:shot|discharge|pulse) (?:number|no\.?|nr\.?)"
        rb"|aug|jet|mast|tcv|kstar|diii-d|d3d|east|nstx|w7-?x)[\"']?[ \t_]*[:=#]?[ \t]*[\"'#]?0{0,2}[1-9]\d{3,5}(?!\d|\.\d)"
    ),
}
# These describe the repository. All other files are data and need a public link, or are synthetic or analytic.
OWN = (".py", ".sh", ".md", ".yml", ".gitignore", "LICENSE", "LICENSE-MIT", "MANIFEST.tsv")


def matches(path, pattern):
    if pattern.endswith("/"):
        return path.startswith(pattern)
    return fnmatch.fnmatchcase(path, pattern)


def contents(path, data):
    """Yield names and bytes to be searched, with the members of zip files such as .npz and .xlsx."""
    yield path, path.encode()
    yield path, data
    if zipfile.is_zipfile(io.BytesIO(data)):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for name in z.namelist():
                yield f"{path}:{name}", name.encode()
                yield f"{path}:{name}", z.read(name)


def main():
    root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    os.chdir(root)
    files = subprocess.check_output(["git", "ls-files", "-z"], text=True).split("\0")[:-1]
    errors = []
    with open("MANIFEST.tsv", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        if reader.fieldnames != COLUMNS:
            sys.exit(f"MANIFEST.tsv: columns must be {COLUMNS}")
        rows = list(reader)
    for row in rows:
        if None in row or any(not row[c] for c in COLUMNS):
            errors.append(f"MANIFEST.tsv: incomplete row {row['path']}")
        elif row["licence"] not in LICENCES:
            errors.append(f"MANIFEST.tsv: {row['path']}: licence {row['licence']} is not open")
    covered = {row["path"]: [] for row in rows}
    if len(covered) < len(rows):
        errors.append("MANIFEST.tsv: repeated path")
    for path in files:
        patterns = [pattern for pattern in covered if matches(path, pattern)]
        if patterns:
            covered[max(patterns, key=len)].append(path)
        else:
            errors.append(f"{path}: no row in MANIFEST.tsv")
    for row in rows:
        paths = covered[row["path"]]
        if str(len(paths)) != row["files"]:
            errors.append(f"MANIFEST.tsv: {row['path']}: {row['files']} files listed, {len(paths)} present")
        if not re.search(r"https://|\b(synthetic|analytic)\b", str(row["origin"])):
            if row["origin"] != "own" or not all(p.endswith(OWN) for p in paths):
                errors.append(f"MANIFEST.tsv: {row['path']}: data need a public link, or are synthetic or analytic")
    for path in files:
        if os.path.islink(path):
            target = os.path.realpath(path)
            if not target.startswith(os.path.realpath(root) + os.sep) or not os.path.exists(target):
                errors.append(f"{path}: link leaves the repository")
            continue
        with open(path, "rb") as f:
            data = f.read()
        if len(data) > MAX_BYTES:
            errors.append(f"{path}: {len(data)} bytes, large data belongs on Zenodo")
        if path != "scripts/check.py":
            for where, text in contents(path, data):
                for name, pattern in FORBIDDEN.items():
                    found = re.search(pattern, text)
                    if found:
                        errors.append(f"{where}: {name}: {found[0][:80].decode(errors='replace').strip()}")
    print("\n".join(errors) or f"{len(files)} files: manifest, licences and contents pass")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
