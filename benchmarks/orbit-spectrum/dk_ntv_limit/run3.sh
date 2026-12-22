#!/bin/bash
cd "$(dirname "$0")"
for f in k1e-03_nosrc k1e-04_nosrc; do
  ( env OMP_NUM_THREADS=10 "${NTV_PROFILE:-ntv_profile}" $f.in > $f.out 2> $f.err; echo "$f done rc=$?" ) &
done
wait
