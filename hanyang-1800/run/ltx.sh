#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Gyeongbokgung, 2 at a time. a south, b east, c north, d west in the palace's frame
cd $ROOT; r(){ timeout 118 python3 blend/light.py "X_$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.047;; b) v=1.5238;; c) v=3.0946;; d) v=-1.6178;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="gwh=a gcm=bcd smd=a wa=ab wb=ab wc=ab we=ab ter=a cra=ab crb=ab gjm=a pla=a plb=a pnd=a twr=a egr=a yjg=a rva=a rvb=ac rvc=c rvd=ac gan=a iyd=a stl=a stm=a chd=a wjs=a sgg=d shd=a rwl=a ogg=ad jar=a gwa=ab gwb=ab fen=ab vga=a vgb=a rba=ab rbb=ab rod=bd tgt=a"
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do q=$(echo $L | tr ' ' '\n' | grep -E "^$k="); t=$(y ${q#*=}); n=72; case $k in pnd|twr|ter|gwh) n=48;; esac; echo "$k $t $n"; echo "${k}1 $t 64"; done | xargs -P2 -L1 bash -c 'r $0 $1 $2'
