#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the south-east, 2 at a time. a faces south, b east, c north, d west
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.06;; b) v=1.49;; c) v=3.08;; d) v=-1.65;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="gta=ad gw=bc rb=abcd wep=abcd ra=abcd sta=bc rf=abcd rc=abcd w2=ab w10=ab w5=ab dsc=a smh=a nca=a wel=a prv=abc sac=a awn=a tg2=c bst=a hay=d rel=a cab=a rh=abcd bar=abc can=cd cmd=a arm=ab flg=a tgt=cd ogg=ab frg=ab brl=a stk=a lof=bd lou=d lob=d slg=a vat=a wod=a pow=a dry=a coo=d mig=d mag=ac gto=ad eth=bc lye=a bol=a hit=a mrh=a slp=bd bh=a bd=a bn=d bx=d bk=a yh=a yd=a yn=a yk=a"
w(){ echo "$L" | tr ' ' '\n' | grep -F "$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); n=72; echo "I_$k $t $n"; [ -f $S/b/I_${k}1.npz ] && echo "I_${k}1 $t 64"; done > $S/ltr.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/ltr.lst
