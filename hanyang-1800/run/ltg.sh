#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the stream and its bridges, 2 at a time. a faces south, b east, c north, d west
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.06;; b) v=1.49;; c) v=3.08;; d) v=-1.65;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="gwt=a sup=a bra=a brb=a brc=a gau=a ema=ac emb=ac emc=ac ems=ac gba=ac gbb=ac wsh=ac dry=ac pca=bd pcb=bd pcc=bd sca=bd scb=bd msh=bd pba=bd pbb=bd pbc=bd pbd=bd pbe=bd rf=bd dre=ab stm=ab hut=ac"
w(){ echo "$L" | tr ' ' '\n' | grep -F "$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); n=72; echo "G_$k $t $n"; [ -f $S/b/G_${k}1.npz ] && echo "G_${k}1 $t 64"; done > $S/ltg.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/ltg.lst
