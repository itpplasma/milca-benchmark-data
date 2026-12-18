#!/bin/sh
# F0 at the guiding-centre position (label = 2): no FLR -> fowpos_T<T>, ring FLR -> flrringpos_T<T>.
set -e
exe=${TAE_DRIVE:-tae_drive}
temps="50 100 150 200 250 300 400 500 600 700 800"
for t in $temps; do
    sed 's/^48 96$/48 96 0 0 16 2/' fow_T$t.in > fowpos_T$t.in
    sed 's/^48 96$/48 96 0 2 16 2/' fow_T$t.in > flrringpos_T$t.in
    for k in fowpos flrringpos; do
        $exe ${k}_T$t.in > ${k}_T$t.out
    done
done
for k in fowpos flrringpos; do
    for t in $temps; do
        printf '%s %s\n' $t "$(awk '/^P_W/ {print $4}' ${k}_T$t.out)"
    done > ${k}_scan.txt
done
