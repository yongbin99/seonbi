#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the palace offices, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/naegak.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
T=a:.1047; B=b:1.6755; C=c:3.2463; W=d:-1.4661
L="gbj=$T swj=$T imw=$T dyj=$T sjw=$T sgw=$T gyg=$T csr=$T gdh=$T,$C gds=$T chb=$T,b:1.6755 smt=b:1.6755 spr=$T gmh=d:-1.3963 dbm=a:.3487 pna=a:.0575 pnb=$T bna=$T bok=$T byb=$T bbc=$T bsu=$T bsg=$C bjy=$W bch=$T bnb=$T bsj=$T bbk=$T bhw=$B"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Cg_$k $t 72"; [ -f $S/b/Cg_${k}1.npz ] && echo "Cg_${k}1 $t 64"; done > $S/ltkk_$$.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltkk_$$.lst; rm -f $S/ltkk_$$.lst
