#!/bin/sh
# Orbit-averaged radial label of F (label = 1): no FLR -> fowbar_T<T>, ring FLR -> flrringbar_T<T>.
set -e
exe=${TAE_DRIVE:-tae_drive}
temps="50 100 150 200 250 300 400 500 600 700 800"
for t in $temps; do
    sed 's/^48 96$/48 96 0 0 16 1/' fow_T$t.in > fowbar_T$t.in
    sed 's/^48 96$/48 96 0 2 16 1/' fow_T$t.in > flrringbar_T$t.in
    for k in fowbar flrringbar; do
        $exe ${k}_T$t.in > ${k}_T$t.out
    done
done
for k in fowbar flrringbar; do
    for t in $temps; do
        printf '%s %s\n' $t "$(awk '/^P_W/ {print $4}' ${k}_T$t.out)"
    done > ${k}_scan.txt
done
