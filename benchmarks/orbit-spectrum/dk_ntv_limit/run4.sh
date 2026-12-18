#!/bin/bash
cd "$(dirname "$0")"
for f in k1e-04_w0.5_src1 k1e-04_w0.5_src0 k1e-04_w2_src1 k1e-04_w2_src0; do
  ( env OMP_NUM_THREADS=7 /mnt/storage/wt/MILCA/a1-continuum-20261216/build/ntv_profile $f.in > $f.out 2> $f.err; echo "$f done rc=$?" ) &
done
wait
