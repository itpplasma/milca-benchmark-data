# NN2 scaling measurements, 2026-10-22

Timings and memory of the non-nested equilibrium solver of
[MILCA](https://github.com/itpplasma/milca) on its synthetic helical-coil
island case. No machine equilibrium or coil data is included.

## Provenance

The development base is ff665b0 on `islands/v3scale`. The dependency pins are:

- FortFEM: 7e3e2d281887081c7280b5c4fafc050be7c633b1, adding only the identity forms to the original pin.
- FortNum: 1cfe3cba327e9a32743ed10292e75a1311a6ced4.
- FortSparse: 4f716f68152a1db44e4b7c58521b52535d6585fa.

Local builds use GNU Fortran 16.2.1, RelWithDebInfo (`-O2 -g`), OpenMP,
`-fno-fast-math -ffp-contract=off`, and an AMD Ryzen 9 5950X. Each run sets
OPENBLAS_NUM_THREADS=1 and at most eight solver threads, unsets DISPLAY and
limits virtual memory to 25165824 KiB. Cluster builds use the guarded native
CMake preset, the installed conda Fortran compiler and system C compiler.
The cluster measurements below ran on the same node, with eight solver threads.
Local and cluster timings are not interchangeable.

| Summary | Machine |
|---|---|
| local-dense.tsv | local, 8 threads |
| local-threads.tsv | local, 1/2/4/8 threads |
| local-krylov.tsv | local, 8 threads |
| scluster-dense.tsv | cluster, 16 cores |
| scluster-krylov.tsv | cluster, 8 cores |
| scluster-dense-highchi.tsv | cluster, 16 cores |

The first cluster dense run stops at the rejected P3, nr = 16 vacuum seed after
nine successful coupled solves. The high-anisotropy run covers the remaining
ratio-100 cells and every ratio-1e6 cell. Individual failures are kept in the
tables.

## Reading the TSVs

`seconds` sums same-named wall-time samples across the solve, including
the terminal Jacobian rebuild. Parent and child phases overlap.
`max_end_rss_KiB` is the largest RSS sampled at that phase's end, while
`max_process_hwm_KiB` is cumulative process HWM, not an isolated phase peak.
`process-total` uses `/usr/bin/time -v`. Zero RSS there means no phase sample,
not zero process memory. Failed setup has solve_status `unavailable`.

The Krylov arrays include the terminal Newton slot, so a trailing zero is
not a zero-iteration linear solve. Early failures print only attempted slots.
Chi scans in `*-krylov.tsv` hold g_parallel/g_perp=100. Dense and thread
scans use chi=g=100; `chi1e6-*` dense cases use chi=g=1e6.

## Reproduce

Run from the source checkout. The following limits local work to eight threads and 24 GiB:

```sh
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
unset DISPLAY
ulimit -v 25165824
cmake --preset dev-fast -B work/build \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo
cmake --build work/build -j8 --target \
  test_nonnested_island test_nonnested_coupled test_nonnested_leaves
scripts/study_nonnested_scaling.sh work/build \
  work/local local
scripts/summarize_nonnested_scaling.py work/local
ctest --test-dir work/build -j8 --output-on-failure \
  -R '^(nonnested_matrixfree_.*|nonnested_symbolic_derivatives_and_d3_identity|nonnested_coupled_fourier_reduction_p[23]|kin6d_layering)$'
```

The focused CTest command is expected to retain the documented P3/N=1
failure. Use the driver's `threads` scope for strong scaling and `krylov`
scope for all N and chi ratios. For large dense cases, export the source
to sCluster and submit `scripts/study_nonnested_scaling_scluster.sbatch`
with arguments SOURCE RUN MEM_GUARD; do not run those cases locally.

CPU sampling, separate from wall-time benchmarking:

```sh
gprofng collect app -p 1 -o work/dense.er \
  work/build/test_nonnested_island profile 2 8 2 1e2 dense
gprofng display text -functions work/dense.er
gprofng display text -lines work/dense.er
```
