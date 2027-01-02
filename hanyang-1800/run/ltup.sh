#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the upper river, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/hangangjin.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
L="apj=c:-2.94 cla=c:-2.92 clb=c:-2.94 clc=a:-.34,b:1.2,c:-2.44,d:-1.3 cij=a:.5 jcr=a:.54 hjg=a:.54 lgt=c:-2.94 chk=b:2.11 plb=b:1.9"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Hk_$k $t 72"; [ -f $S/b/Hk_${k}1.npz ] && echo "Hk_${k}1 $t 64"; done > $S/ltup_$$.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltup_$$.lst; rm -f $S/ltup_$$.lst
