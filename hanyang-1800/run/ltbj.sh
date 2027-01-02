#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the Bojewon road, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/bojewon.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
L="npv=d:-1.57 bjg=d:-1.57 dhg=a:0 jjh=d:-1.57 hbs=b:1.57 hbt=b:1.57 wjj=a:.35 wms=a:.35 yds=a:0 yhb=a:0 cdr=a:0 spg=a:0 gjl=a:0 fnd=a:0,d:-1.45 rem=b:.85,d:-.95 spb=b:1.57 gmb=a:0 sgy=b:1.57 mjg=b:1.57 hjs=a:0 wst=d:-.83"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
if [ "$1" = borrowed ]; then for e in "" 1; do for q in "Ga_tim b:1.67" "K_drh d:-1.57" "Mp_bgd a:0" "Mp_bym a:0" "Mp_byn a:0" "Mp_gru a:0" "Ne_bll d:-1.4" "Ne_mmo b:1.57,d:-1.57" "Ne_tmq a:0" "Ne_wsp d:-.83"; do [ -f $S/b/${q%% *}$e.npz ] && echo "${q%% *}$e ${q##* } 72"; done; done | xargs -P3 -L1 bash -c 'r $0 $1 $2'; exit; fi # models of other districts in a direction they had no light for
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Bj_$k $t 72"; [ -f $S/b/Bj_${k}1.npz ] && echo "Bj_${k}1 $t 64"; done > $S/ltbj_$$.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltbj_$$.lst; rm -f $S/ltbj_$$.lst
