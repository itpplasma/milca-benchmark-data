# MILCA benchmark data

Reference results, comparator outputs and run inputs that MILCA
([itpplasma/milca](https://github.com/itpplasma/milca)) reads for its
benchmarks and its documentation figures. Paths mirror MILCA's tree, so MILCA
reads them with `-DMILCA_DATA_DIR=<this checkout>` (CMake) or `MILCA_DATA_DIR`
(scripts). Tests and benchmarks that need them are registered only when the
directory is given.

Everything here is our own computation or comes from public, openly licensed
sources. Each case directory names its inputs and their origin in `SOURCE` or
`README.md`. Large files that the scripts regenerate (VMEC and booz_xform
output, `.bc` conversions, STELLGAP work files) are not tracked, see
`benchmarks/alfven/.gitignore`.

`MANIFEST.tsv` lists the files carried over from MILCA's history with their
category and the MILCA commit they were taken from:

| category | content |
|---|---|
| A | VMEC++ reference surfaces of the standard public decks |
| T | timing and scaling records measured on the workstation and sCluster |
| C | computed fixtures and references of public codes on synthetic or public inputs (SFINCS, FreeGS, CHEASE, SPECTRE, pp fusion) and the data behind the docs figures |

Later additions (`benchmarks/alfven`, `benchmarks/orbit-spectrum`,
`benchmarks/stellarator-stability`) carry their
provenance in their own `SOURCE` or `README.md` files.

## Licence

Our own results, scripts and figures: CC-BY-4.0 (`LICENSE`). Third-party
inputs keep their licences, named in the `SOURCE` file of their directory
(for example the VMEC decks of vmecpp and simsopt, MIT, the NEO-RT golden
record, MIT, and the Knyazev et al. data, CC-BY-4.0).
