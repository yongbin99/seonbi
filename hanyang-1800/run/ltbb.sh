#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the shrines and altars outside the walls, 2 at a time. a faces south, b east, c north, d west
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.06;; b) v=1.49;; c) v=3.08;; d) v=-1.65;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="dgh=a dwt=a hdg=ad dsh=bd dog=a nig=ab sid=a eom=ad stl=a nhl=b npa=a npb=c nst=ac nbp=a fla=b flb=b lan=b snd=a snt=a snj=a y10=ab y5=ab y2=ab cgd=a fua=a fub=a plw=b sbx=a sil=a ymh=a ymo=a ysh=a ysg=a yna=a yja=a yjt=a"
w(){ echo "$L" | tr ' ' '\n' | grep -F "$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); n=72; echo "Oe_$k $t $n"; [ -f $S/b/Oe_${k}1.npz ] && echo "Oe_${k}1 $t 64"; done > $S/ltbb.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/ltbb.lst
