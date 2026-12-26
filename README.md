# MILCA benchmark data

Reference results, outputs of comparison codes and run inputs of
[MILCA](https://github.com/itpplasma/milca), a code for plasma equilibrium,
stability and transport. MILCA reads them in tests, benchmarks and documentation
figures. Paths mirror MILCA's tree:

```sh
git clone https://github.com/itpplasma/milca-benchmark-data
cmake --preset cpu -DMILCA_DATA_DIR=$PWD/milca-benchmark-data   # in MILCA's source directory
```

Scripts read the environment variable `MILCA_DATA_DIR`. Tests that need the data
exist only when it is given.

| Directory | Content |
|---|---|
| `benchmarks/stellarator-stability` | ideal and resistive stability of LHD, W7-X, W7-A, precise QA and QH with MILCA, TERPSICHORE, M3D-C1 and JOREK |
| `benchmarks/alfven` | Alfvén continua and modes with MILCA, ALFVEX and STELLGAP |
| `benchmarks/orbit-spectrum` | toroidal torque with MILCA, NEO-RT and NEO-2 |
| `benchmarks/equilibrium-anisotropic` | stellarator with anisotropic pressure in ANIMEC |
| `benchmarks/flux-map-standard`, `benchmarks/label-qa` | VMEC++ surfaces of public equilibria |
| `benchmarks/freegs`, `benchmarks/gs-phase1` | axisymmetric equilibria |
| `benchmarks/equilibrium-gpu`, `error-control`, `nn2_scaling`, `ntv` | timings and error measurements |
| `docs/data` | data of documentation figures |
| `test` | references of MILCA's tests |

`MANIFEST.tsv` gives origin, licence and producer of every file. A row with a
directory or pattern covers all files under it, and the longest matching row
applies. `files` is the number of files a row applies to, so every new file needs
an edit of the manifest.

## Licence

Data, text and figures are [CC BY 4.0](LICENSE), scripts are [MIT](LICENSE-MIT).
Third-party files keep their licence, see [THIRD_PARTY.md](THIRD_PARTY.md).
Attribution: "MILCA contributors, milca-benchmark-data" with a link to this
repository.

## Contributions

Only open data with a public origin is accepted. The rules are in
[CONTRIBUTING.md](CONTRIBUTING.md).
