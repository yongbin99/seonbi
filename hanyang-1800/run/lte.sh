#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Heunginjimun and Ihyeon, 2 at a time. On the streets a faces south, b east, c north, d west; the gates and the wall stand at their own angles. The gate and its curved wall are solved together
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $2 | grep -o .); do case $c in g) v=1.7356; case $1 in chi) v=2.07;; iga) v=1.843;; oga|tor) v=1.77;; wk?) v=1.8;; esac;; h) v=3.306;; a) v=.05;; b) v=1.62;; c) v=3.19;; d) v=-1.52;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="gat+ong=g stp=g wka=g wkb=g wkc=g chi=g oga=g iga=g tor=g gdh=h flg=g ntb=a rf=ac tga=a tgb=a tgc=a vga=ac hsc=ac hsd=abc hse=ac smi=ac hst=ac vgs=ac vgt=ac tof=ac bsk=ac stf=a ste=a std=a stg=c sth=c stc=ac vgg=ac fwd=d brw=a oxa=abd crt=ab coo=c jig=ac pny=bd dga=a psn=ac ldd=a mwl=ab mws=ab sgt=a hha=a hhb=d stk=ab jar=a hns=a wel=a hhc=a rai=a cow=bc hrs=cd gsp=c hut=a"
w(){ echo "$L" | tr ' ' '\n' | grep -F "$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $k $(w $k)); n=72; [ $k = gat+ong ] && n=44; echo "E_${k/+/+E_} $t $n"; k1=${k/+/1+E_}; [ -f $S/b/E_${k%%+*}1.npz ] && echo "E_${k1}1 $t 64"; done > $S/lte.lst
xargs -P2 -L1 bash -c 'r $0 $1 $2' < $S/lte.lst
