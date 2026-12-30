#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Sungnyemun and Chilpae, 2 at a time. In the market a faces the road from the north, c from the south, b east, d west; the gate stands at its own angle
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in g) c=a;v=-0.745;; h) c=b;v=0.826;; p) c=a;v=-0.187;; a) v=-0.25;; b) v=1.32;; c) v=2.89;; d) v=-1.82;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="gat=g stp=g wka=g wkb=g wkc=g gdh=h flg=g pnl=p hsa=ac hsb=ac hsc=ac hsd=ac hse=ac hst=ac hha=abcd hhb=abcd hhc=abcd wpo=ac sta=ahc stb=ac stc=ahc std=ac ste=ac stf=ahc stg=ac sth=acd drk=a gsp=ac psn=ac ldd=acd mwl=ab mws=ab sgt=ac stk=ac oxa=acd oxb=ac pny=ac dga=ac hns=a crt=ac jig=ac cut=ac ntb=ac jar=acd wel=a ra=abd rb=abd rc=abd rf=abcd rg=a"
w(){ echo "$L" | tr ' ' '\n' | grep -E "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); n=72; [ $k = gat ] && n=56; echo "N_$k $t $n"; [ -f $S/b/N_${k}1.npz ] && echo "N_${k}1 $t 64"; done > $S/ltm.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/ltm.lst
