#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the western palace, 2 at a time. a south, b east, c north, d west in the frame of the throne hall; e the main gate (east), f the way behind it
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=.5585;; b) v=2.1293;; c) v=3.7001;; d) v=-1.0123;; e) v=1.7453;; f) v=.1745;; g) v=3.3161;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="hhm=e gcg=e gmm=a sjm=a jjm=a sjj=a jjj=a trj=a hsj=a ybj=a hjd=a jgd=a gmj=a jhg=a sml=ac ybr=a yct=a cht=a jjt=a sam=a cul=f jlp=a jjp=a bed=a mun=ab b_dy=a b_ej=c b_sm=a b_yr=a b_bs=a b_tr=a b_sy=a b_tn=a b_jk=a b_yb=a b_jl=a rst=a rsw=a hma=e wel=a jang=a ga=abd gb=abd go=abd ge=bcd gf=bcd ha=abcd ho=c hc=bcdfg w10=ab w5=ab w2=ab yth=a ymn=a yjj=a ytr=a yhj=a yjg=a yhs=a yjk=a yjl=a ygm=a wya=a wyb=f wyc=f"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); q=W_$k; case $k in g[abeof]) q=$q/cor;; esac; echo "$q $t 72"; [ -f $S/b/W_${k}1.npz ] && echo "W_${k}1${q#W_$k} $t 64"; done > $S/lth.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/lth.lst
