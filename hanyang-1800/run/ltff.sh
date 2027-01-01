#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the temples outside the walls, 3 at a time. Each of these models stands in one direction only, so the true turn of its plot is used (letter:turn, as in jongno/js/sacha.js)
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
L="bwd=a:0 ujg=a:0 lrb=a:0 yoa=b:1.5708 omd=a:0 cld=d:-1.5708 tfh=c:3.1416 tfo=c:3.1416 ama=a:.1,d:-1.5708 gtm=a:0 yob=a:0,b:1.745,c:3.1416,d:-1.48 sgd=b:1.5708 gts=b:1.5708 cnd=a:.1745 lru=a:.1745 jgb=a:.1745 sng=a:.1 bmd=b:1.5708 mtd=b:1.5708 gtb=b:1.5708 tap=b:1.5708 dmr=c:-2.75 bdo=a:0 spr=a:0,b:1.5708 lin=a:0,b:1.5708 tr6=a:0,b:1.5708,d:-1.5708 tr3=a:0,b:1.5708,d:-1.5708 trs=a:0,b:1.5708,d:-1.5708"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Tm_$k $t 72"; [ -f $S/b/Tm_${k}1.npz ] && echo "Tm_${k}1 $t 64"; done > $S/ltff.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltff.lst
