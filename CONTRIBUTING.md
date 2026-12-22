# Rules

This repository is public. A push cannot be taken back, so every rule holds
before the first commit of a file, also on a branch. The origin of the data is
confirmed before the push, not in the review.

## Allowed data

1. **Our own results** from open codes on open inputs. An input is open when its
   first public source is known and its owner published it there. A copy in an
   open repository is not enough.
2. **Third-party files** whose public source grants CC BY 4.0, CC0, MIT, BSD or
   Apache 2.0.
3. **Published values**, cited by DOI: numbers from tables and points read off
   figures.
4. **Synthetic cases and analytic solutions.**

## Excluded data

- Device data that is not published: equilibria, profiles, coil currents,
  diagnostics and discharge numbers.
- Anything received from a partner or project that is not public, also when it is
  converted, scaled, smoothed, renamed or without its label.
- Results from which such data can be reconstructed.
- Output of codes whose licence forbids publication, and source text of closed
  codes.
- Files with an unknown origin. An open licence on a copy does not replace the
  origin.

If a file is in doubt, it stays out until the owner of the data has agreed in
writing to publication under one of the licences above.

## Every change

1. **Origin.** A row in `MANIFEST.tsv` names the number of files, the public
   source as a link, the licence and the command, script or page that produced the
   data. Data without a public input are marked `synthetic` or `analytic`. `own`
   alone is for scripts and texts. A `SOURCE` or
   `README.md` in the directory gives versions and settings.
2. **Reproducibility.** Inputs, code version and command are public. Paths are
   relative. Programs and data outside the repository come from environment
   variables. A run of a modified code comes with its patch. A diagnostic run
   whose patch is lost is marked "not reproducible" in `SOURCE` and is not used
   as a reference.
3. **Licence.** Our data, text and figures are CC BY 4.0, our scripts are MIT.
   Third-party files keep their licence and are listed in `THIRD_PARTY.md` with
   their copyright notice.
4. **Check.** `python3 scripts/check.py` passes. CI repeats it on every push.
5. **Review.** A person who knows the origin of the data confirms it in the pull
   request. The check cannot recognise confidential numbers.

Files above 2 MB go to Zenodo and are linked here.

## Data published by mistake

Make the repository private, tell the owner of the data, remove the file from the
history and from all forks, and only then publish again. Deleting the file in a
new commit is not enough.
