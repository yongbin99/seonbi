#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the academy, 2 at a time. a south, b east, c north, d west in the academy's frame; e f g the same for the hall in the pines
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=.2094;; b) v=1.7802;; c) v=3.351;; d) v=-1.3614;; e) v=.3664;; f) v=1.9372;; g) v=-1.2044;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="dsj=a mru=bd mrd=a dor=bd din=d kit=d wod=bd jgg=a yig=a jrc=a hgc=a hgw=bd srr=d srb=d yhg=d yha=d jsc=a jgi=b sbb=d bcd=e sid=fg mpb=a tpb=a hma=a bsg=a stp=a wel=a drm=a gks=a cow=d jng=a smg=a dsm=b hym=abd w10=ab w5=ab w2=ab ya=a yb=a yc=a yd=a ye=a wa=a wb=a wc=a"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); echo "S_$k $t 72"; [ -f $S/b/S_${k}1.npz ] && echo "S_${k}1 $t 64"; done > $S/lts.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/lts.lst
