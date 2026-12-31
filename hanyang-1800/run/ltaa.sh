#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the northern sites, 2 at a time. a faces south, b east, c north, d west
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.06;; b) v=1.49;; c) v=3.08;; d) v=-1.65;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="dbt=a dbw=a dtf=a dbo=d dkg=b djj=a dhr=a dwl=a dbr=a pln=a ync=a yss=a shs=a sjm=a njg=a njj=b bch=b bcl=a bcs=a ahd=a scr=b scb=ab sct=b dgt=a dcj=b dgb=a dak=b jrs=b oxt=cd t10=a t5=a t2=a tst=a by=a bs=a bg=a bj=a bn=a yyo=a yyi=a ysh=a yjn=a yns=a ysj=a"
w(){ echo "$L" | tr ' ' '\n' | grep -F "$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); n=72; echo "Nb_$k $t $n"; [ -f $S/b/Nb_${k}1.npz ] && echo "Nb_${k}1 $t 64"; done > $S/ltaa.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/ltaa.lst
