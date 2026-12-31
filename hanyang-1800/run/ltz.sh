#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the western quarter, 2 at a time. a faces south, b east, c north, d west
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.06;; b) v=1.49;; c) v=3.08;; d) v=-1.65;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="sgd=a jjd=a msr=a syc=a gcj=a cls=a bowm=d arrm=d fdy=b gunyd=a rui=a myd=c bn=b bg=a bs=c bh=a bm=a bt=a bi=a bw=b bu=a bo=a ym=a yn=a yg=a yt=a ys=c yi=a yh=a yw=b yu=a yo=a"
w(){ echo "$L" | tr ' ' '\n' | grep -F "$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); n=72; echo "Se_$k $t $n"; [ -f $S/b/Se_${k}1.npz ] && echo "Se_${k}1 $t 64"; done > $S/ltz.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/ltz.lst
