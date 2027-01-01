#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the valleys under Inwangsan, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/utdae.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
C=b:1.5708 G=a:-.417,c:2.725
L="tgj=$C cpg=a:0 pds=$C tgs=$C nys=$C hsd=$C dmr=$C bsr=$C ssw=a:-.395 iie=a:-.35 grk=a:-.395 chw=a:-.56 okr=a:-.56 grg=b:1.154 sga=$G sgb=$G sgf=b:.95 prd=b:1.2 pic=a:.3,b:1.2 apb=a:0,b:1.2 ta=$C tb=$C tc=$C"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Ut_$k $t 72"; [ -f $S/b/Ut_${k}1.npz ] && echo "Ut_${k}1 $t 64"; done > $S/lthh.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/lthh.lst
