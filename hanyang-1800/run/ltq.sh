#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the eastern quarter, 2 at a time. a faces south, b east, c north, d west
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.06;; b) v=1.49;; c) v=3.08;; d) v=-1.65;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="mh=b te=b ia=b ig=b eg=b pan=b alt=b tnt=b pit=b wpa=c wpb=a scr=ac ilm=d tnr=b cor=d bat=d clp=d g3=c ajs=a mml=a hdc=c jsc=b wga=c agc=c ins=b wel=ab hma=bd stp=bcd og=bc v10=bc v5=bc v2=bc l10=bc l5=bc l2=bc pdh=a pat=c lot=b cl3=d jal=ad frg=bcd bar=bd cmd=a wep=abd can=abd tgt=bd arm=a flg=a sta=acd gto=abc gtc=b gta=ad gw=abcd bp=a be=a ra=abcd rb=abcd rc=abcd re=abcd rh=abcd rf=abcd nca=bd bgd=a hit=ab ogg=ab w10=ab w5=ab w2=ab yg=b yh=b ym=b yi=b yo=b yp=a ye=a lou=abcd lob=abcd loc=abcd lof=abcd mig=abcd hwa=cd opn=abcd nih=a oeh=a dsc=ab smh=abd hxp=c gkt=a sam=a by=d pn1=a pn2=a pn3=a jrs=a prv=d jyr=b jb=b wed=ab uhg=b gyh=b"
w(){ echo "$L" | tr ' ' '\n' | grep -F "$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); n=72; echo "L_$k $t $n"; [ -f $S/b/L_${k}1.npz ] && echo "L_${k}1 $t 64"; done > $S/ltq.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/ltq.lst
