#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the lower river, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/yanghwa.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
L="pek=a:-.53 jju=c:2.61 jca=a:-.34 jcb=a:-.36 mwj=a:-.57 syj=a:-.53 yjg=a:-.54 pol=a:-.54"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Lw_$k $t 72"; [ -f $S/b/Lw_${k}1.npz ] && echo "Lw_${k}1 $t 64"; done > $S/ltyh_$$.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltyh_$$.lst; rm -f $S/ltyh_$$.lst
