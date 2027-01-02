#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the Mapo road and the islands, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/mapo.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
L="okl=a:0 okm=a:0 jfa=a:0 jfb=a:0,d:-1.57 ptw=c:3.14 smj=b:1.57 smk=a:0,b:1.57 sjg=c:3.14 stb=b:1.57 nrk=b:1.57 sob=d:-1.57 hwg=b:1.57 gru=b:1.57 bym=b:1.57,d:-1.57 byn=b:1.57,d:-1.57 psu=a:0 bgy=a:0 bfa=a:.04 bfb=a:0 bfc=a:.02 swp=a:.3,b:1.2 plk=a:0 wks=a:0 brc=b:1.1 brd=a:.58,b:1.62 bgd=d:-1.57 hay=a:.4,b:1.4,c:3.14,d:-2.14 wht=b:.9 mlb=a:.4,b:1.9"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
if [ "$1" = borrowed ]; then for e in "" 1; do for q in "Sr_msm b:1.57,d:-1.57" "Sr_msn b:1.57,d:-1.57" "Sr_syg b:1.57,d:-1.57" "Sr_shr b:1.57,d:-1.57" "Sr_pfn b:1.57" "Sr_pfs b:1.57" "Sr_psd c:3.14" "Sr_wy d:-1.57" "N_oxb d:-2.4" "N_drk c:3.14" "Ga_fwd b:1.57"; do [ -f $S/b/${q%% *}$e.npz ] && echo "${q%% *}$e ${q##* } 72"; done; done | xargs -P3 -L1 bash -c 'r $0 $1 $2'; exit; fi # models of other districts in a direction they had no light for
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Mp_$k $t 72"; [ -f $S/b/Mp_${k}1.npz ] && echo "Mp_${k}1 $t 64"; done > $S/ltmp_$$.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltmp_$$.lst; rm -f $S/ltmp_$$.lst
