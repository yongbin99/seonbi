#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Sajik, 2 at a time. a south, b east, c north, d west in the frame of the altars
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.478;; b) v=1.0928;; c) v=2.6636;; d) v=-2.0488;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="als=a alg=a hsa=abcd hsb=abd hsc=c wst=b est=b pwi=a yeg=a sns=c ahc=a jce=bd bjs=c agc=c agg=b cjg=a jsc=b jgi=a jmg=c jgu=d jsj=a cmd=b sgd=a sbb=a opn=a mng=b wel=a hma=b jng=a wod=a rb=c rc=c rg=a rf=bd hym=ab w10=ab w5=ab w2=ab v10=ab v5=ab v2=ab ya=a yk=a yy=a yg=a ys=a wa=a wb=a wc=a"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
F=$S/lta.$$; for k in $P; do t=$(y $(w $k)); echo "J_$k $t 72"; [ -f $S/b/J_${k}1.npz ] && echo "J_${k}1 $t 64"; done > $F
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $F
