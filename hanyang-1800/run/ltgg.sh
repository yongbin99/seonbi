#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Changuigung, 3 at a time. Each model stands in one direction only, so the true turn is used (letter:turn, as in jongno/js/changui.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
A=a:.09 B=b:1.6608 C=c:3.2316 D=d:-1.4808
L="hmj=$A ysh=$A ymd=$A jbk=$A usm=$A esh=$A yan=$B,$D ihj=$C iaw=$B smd=$C skp=$A,$B,$C pnd=$A gsm=$A nbg=$A nsd=$C ngs=$C nyd=$B nps=$A nso=$A ncs=$D gmx=$A vsl=$A,$D"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "V_$k $t 72"; [ -f $S/b/V_${k}1.npz ] && echo "V_${k}1 $t 64"; done > $S/ltgg.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltgg.lst
