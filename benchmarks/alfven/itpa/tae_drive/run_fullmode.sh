#!/bin/sh
# Full ideal-MHD TAE (full_mhd_tae.tab from ideal_alfven_vmec) with F0 at the position:
# no FLR -> fowposfull_T<T>, ring FLR -> flrringposfull_T<T>.
set -e
exe=${TAE_DRIVE:-tae_drive}
temps="50 100 150 200 250 300 400 500 600 700 800"
for t in $temps; do
    (sed 's/^48 96$/48 96 0 0 16 2/' fow_T$t.in; echo "table full_mhd_tae.tab") > fowposfull_T$t.in
    (sed 's/^48 96$/48 96 0 2 16 2/' fow_T$t.in; echo "table full_mhd_tae.tab") > flrringposfull_T$t.in
    for k in fowposfull flrringposfull; do
        $exe ${k}_T$t.in > ${k}_T$t.out
    done
done
for k in fowposfull flrringposfull; do
    for t in $temps; do
        printf '%s %s\n' $t "$(awk '/^P_W/ {print $4}' ${k}_T$t.out)"
    done > ${k}_scan.txt
done
