#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Jungchon, 2 at a time. a south, b east, c north, d west; e and f the two sides of the druggists' road
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=0;; b) v=1.5708;; c) v=3.1416;; d) v=-1.5708;; e) v=.0417;; f) v=3.1833;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="hdg=a mgm=a jmn=a yjg=b bgd=ac chu=a pnd=a cla=bcd gto=acd nu=a nj=c nd=d nh=c ng=c rws=c cl3=abd cl2=c jof=d sto=a clr=a mnt=d fra=a nca=c cln=c hrb=bd boi=c drh=c sch=c hbd=c msk=ac dna=c awn=c orc=c geg=c prh=d ins=b smg=c pgd=a ptp=a stl=a isr=a anl=a rks=bc vgt=d wod=d yak=ef yk2=ef ra=abcd rb=abc rc=abc rh=a rf=abcd gw=abcd ogg=acd wel=acd jng=ac plt=c w10=abcd w5=abcd w2=abcd yu=a yj=c yd=a yh=c yg=c yw=a yi=d"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
F=$S/ltk.$$; for k in $P; do t=$(y $(w $k)); echo "K_$k $t 72"; [ -f $S/b/K_${k}1.npz ] && echo "K_${k}1 $t 64"; done > $F
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $F
