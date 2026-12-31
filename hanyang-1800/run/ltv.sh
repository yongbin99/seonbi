#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the offices between the palaces, 2 at a time. a south, b east, c north, d west
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=0;; b) v=1.5708;; c) v=3.1416;; d) v=-1.5708;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="w10=abcd w2=abcd w5=abcd gto=abd gw=abcd ra=abcd rb=abcd sta=abcd stb=abcd rf=abcd rc=abcd fod=bc rh=abcd tar=b ogg=ab ych=a crn=ad pnd=a dgb=d hdo=b wel=abd bgd=a bbh=b arc=bcd rel=c gta=b cmd=b wep=ac can=ac arm=b flg=b tgt=a nca=acd pil=ad jeh=b hrb=c slp=bcd boi=b drh=b hbd=b dna=a ggk=a mrh=a sgh=d ggd=a ocd=a bs=a bb=b bg=b bm=b bc=a bk=a bn=d bj=a ys=a yb=b yg=b ym=b yc=a yk=a yn=d yj=a"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
F=$S/ltv.$$; for k in $P; do t=$(y $(w $k)); echo "O_$k $t 72"; [ -f $S/b/O_${k}1.npz ] && echo "O_${k}1 $t 64"; done > $F
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $F
