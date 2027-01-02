#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the north-east, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/northeast.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
L="tmk=b:1.57 tmq=b:1.57 jjw=b:1.57 bgj=b:1.57 bgu=b:1.57 bwi=b:1.57 gcb=d:-1.57,d:-2.11 mmo=a:0,c:3.14 shu=a:0,c:3.14 bkg=a:0 blc=a:-.2,b:1.35 bld=a:-.22,b:1.31 bll=a:-.22 mej=b:1.57,d:-1.57 mjb=c:3.14 mjm=c:3.14 flr=a:-.34 fls=a:.03 pfr=a:0,b:1.57,c:3.14,d:-1.57 pbk=a:.3,b:1.4,d:-1.5 wsp=a:.2"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
if [ "$1" = borrowed ]; then for e in "" 1; do for q in "N_gsp b:1.25" "Ga_tim c:3.14" "Jh_bsk a:-.24" "Sr_tma b:1.57" "Sr_syg c:3.14" "Sr_shr c:3.14" "Sr_mjs b:1.57" "Sr_msn c:3.14" "Sr_msm c:3.14" "Sr_hys b:1.57" "Sr_jmd b:1.57" "Sr_jjg b:1.57" "Tm_sgd a:0" "Tm_gts a:0"; do [ -f $S/b/${q%% *}$e.npz ] && echo "${q%% *}$e ${q##* } 72"; done; done | xargs -P3 -L1 bash -c 'r $0 $1 $2'; exit; fi # models of other districts in a direction they had no light for
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Ne_$k $t 72"; [ -f $S/b/Ne_${k}1.npz ] && echo "Ne_${k}1 $t 64"; done > $S/ltne_$$.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltne_$$.lst; rm -f $S/ltne_$$.lst
