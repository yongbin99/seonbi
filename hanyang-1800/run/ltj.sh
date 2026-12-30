#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Jongmyo, 2 at a time. a south, b east, c north, d west in the shrine's frame; e f g the same for the second hall; h the incense house; w the main gate
cd $ROOT; r(){ timeout 118 python3 blend/light.py "Z_$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=-.4014;; b) v=1.1694;; c) v=2.7402;; d) v=-1.9722;; e) v=-.5064;; f) v=1.0644;; g) v=-2.0772;; h) v=-1.3614;; w) v=.2269;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="ha/cor=a hb/cor=a hm/cor=a he/cor=a vm/cor=e vw/cor=e ve/cor=e sr=a wo=d wx=b vo=g vx=f el/cor=abd sl/cor=abd eu/cor=abd su/cor=a w10=ab w5=ab w2=ab l10=ab l5=ab mg=w sg=a eg=b vg=e og=abd gsd=c cst=c agc=a sbb=b jsc=a wga=b wgb=d well=a cmd=a ssw=a ajs=a sjs=d bth=b hdc=h mml=h gmd=w spm=w hma=w oru=a orl=a jang=a pa=a pb=a pc=a"
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g;s#/cor##g')
for k in $P; do q=$(echo $L | tr ' ' '\n' | grep -E "^$k(/cor)?="); n=${q%%=*}; t=$(y ${q#*=}); echo "$n $t 72"; echo "${n/$k/${k}1} $t 64"; done | xargs -P2 -L1 bash -c 'r $0 $1 $2'
