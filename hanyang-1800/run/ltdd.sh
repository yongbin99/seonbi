#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the west road, 3 at a time. Each of these models stands in one direction only, so the true turn of its plot is used (letter:turn, as in jongno/js/seogyo.js)
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
L="bow=c:3.73 shd=a:.741 pjm=d:-.830 sam=a:.741 gpg=a:.741 pvo=a:.741 pdo=a:.741 sau=a:.741 ban=a:.741 mij=c:2.38 yak=b:2.312 jsn=b:2.312 awa=c:2.38,d:4.10 awb=b:2.312 kyo=a:.67,b:2.09,c:2.52 yem=c:3.858 mhg=b:2.157 mst=b:2.157 cyj=b:2.267 tnt=b:2.267 swj=d:-.875"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Wr_$k $t 72"; [ -f $S/b/Wr_${k}1.npz ] && echo "Wr_${k}1 $t 64"; done > $S/ltdd.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltdd.lst
