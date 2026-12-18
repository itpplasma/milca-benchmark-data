#!/bin/sh
# Finite Larmor radius scans: flr = 1 (J0) -> flrj0_T<T>, flr = 2 (ring, 16 points) -> flrring_T<T>.
set -e
exe=${TAE_DRIVE:-tae_drive}
for t in 50 100 150 200 250 300 400 500 600 700 800; do
    sed 's/^48 96$/48 96 0 1 16/' fow_T$t.in > flrj0_T$t.in
    sed 's/^48 96$/48 96 0 2 16/' fow_T$t.in > flrring_T$t.in
    for k in j0 ring; do
        $exe flr${k}_T$t.in > flr${k}_T$t.out
    done
done
for k in j0 ring; do
    for t in 50 100 150 200 250 300 400 500 600 700 800; do
        printf '%s %s\n' $t "$(awk '/^P_W/ {print $4}' flr${k}_T$t.out)"
    done > flr${k}_scan.txt
done
