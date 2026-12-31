#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the harbours, 2 at a time. a faces south, b east, c north, d west
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.06;; b) v=1.49;; c) v=3.08;; d) v=-1.65;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="jos=ad rsa=ad rja=ad rwo=ad rup=d sma=ad fer=ad fsh=ad raf=ad gpk=ad net=a slt=a jry=a fwd=a tim=a shl=a ich=a icl=a"
w(){ echo "$L" | tr ' ' '\n' | grep -F "$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); echo "Ga_$k $t 72"; [ -f $S/b/Ga_${k}1.npz ] && echo "Ga_${k}1 $t 64"; done > $S/ltcc.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/ltcc.lst
