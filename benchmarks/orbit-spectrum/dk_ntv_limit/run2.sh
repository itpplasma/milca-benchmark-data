#!/bin/bash
cd "$(dirname "$0")"
for f in k1e-05_adapt k1e-05_adapt_nosrc k1e-05_fine; do
  ( /usr/bin/time -v env OMP_NUM_THREADS=10 /mnt/storage/wt/MILCA/a1-continuum-20261216/build/ntv_profile $f.in > $f.out 2> $f.err; echo "$f done rc=$?" ) &
done
wait
