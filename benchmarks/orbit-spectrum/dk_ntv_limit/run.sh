#!/bin/bash
cd "$(dirname "$0")"
for f in k1e-04_L120 k1e-04_L240 k1e-05_L120 k1e-05_L240; do
  ( /usr/bin/time -v env OMP_NUM_THREADS=8 "${NTV_PROFILE:-ntv_profile}" $f.in > $f.out 2> $f.err; echo "$f done rc=$?" ) &
done
wait
