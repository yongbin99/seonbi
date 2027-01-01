#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the east road, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/salgoji.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
H=a:1.1
L="sge=a:0,c:3.14159 sga=a:0 sgb=a:0 hwa=a:0 alt=a:0 pgt=c:2.9416 pwa=a:0 pwb=a:0 hga=$H hgb=$H hgc=$H hgd=$H hge=$H hgf=$H vga=a:0 vgb=a:0 vgc=a:0 hut=a:-.6"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Sg_$k $t 72"; [ -f $S/b/Sg_${k}1.npz ] && echo "Sg_${k}1 $t 64"; done > $S/ltjj_$$.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltjj_$$.lst; rm -f $S/ltjj_$$.lst
