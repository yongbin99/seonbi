#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Bukchon, 2 at a time. a south, b east, c north, d west in the frame of the mansion; e f g h the same for the other plots
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=.32;; b) v=1.8908;; c) v=3.4616;; d) v=-1.2508;; e) v=.06;; f) v=1.6308;; g) v=3.2016;; h) v=-1.5108;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="hgt=be rks=acdg rgs=dg rc=dh rd=dg ra=aceg rb=cdg rg=ae rf=abcdefgh srm=a anm=a byd=a sdg=ae smg=ae hym=abefh bbk=d hwg=a dol=a jng=ae wel=ae wod=bf w10=abef w5=abef w2=abef vgt=ae hcs=beg hct=eg hsm=e cng=ae bsp=a hit=de srs=e anl=e brk=e gcd=e gsh=e gis=e fnc=ef ya=a yc=e yd=e ye=e yf=e"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
F=$S/ltb.$$; for k in $P; do t=$(y $(w $k)); echo "B_$k $t 72"; [ -f $S/b/B_${k}1.npz ] && echo "B_${k}1 $t 64"; done > $F
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $F
