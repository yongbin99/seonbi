#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the northwest valley, 3 at a time. Each of these models stands in one direction only, so the true turn of its plot is used (letter:turn, as in jongno/js/jaha.js)
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
L="sgj=a:-.24 yyd=a:.06 chl=a:-.2 dnp=d:-2.29 okb=a:-.477 skd=a:-.72,b:1.345 dgj=a:0 sjp=c:-2.9 jtg=d:-1.5708 jst=d:-1.5708 bsk=b:1.5708 bts=b:1.5708 dch=b:1.5708 gjb=a:0 jgw=a:-.5,b:1.5708 mok=a:0 swb=b:.785,c:-2.543 rka=a:-.1,b:1.6,c:2.9,d:-2.2 rkb=a:.4,b:1.3,c:2.5,d:-1.1 bdc=a:0 bdj=a:0 bdp=a:0"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Jh_$k $t 72"; [ -f $S/b/Jh_${k}1.npz ] && echo "Jh_${k}1 $t 64"; done > $S/ltee.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltee.lst
