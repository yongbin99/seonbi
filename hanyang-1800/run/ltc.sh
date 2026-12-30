#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Changgyeonggung, 2 at a time. a south, b east, c north, d west
cd $ROOT; r(){ timeout 118 python3 blend/light.py "Y_$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=.0575;; b) v=1.6283;; c) v=3.1991;; d) v=4.7699;; w) v=.7647;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="hong=b okc=b mjm=b mye=b brd=a bny=b sung=b ham=a hwan=a gyc=b yang=a yeo=a jib=a jag=b sug=a ton=a tpo=a hwa=a hwb=a hwc=a rt=b rts=b gca=a sip=ac hcj=a mun=a mung=a sei=b wol=w bedk=b jang=a pgate=ab w10=abd w5=abd w2=abd ga/cor=ac gb/cor=ac go/cor=ac ge/cor=ac gf/cor=ac gi/cor=d gie/cor=d gif/cor=d gje/cor=a gjf/cor=c wsu/cor=ac hg/cor=bcd hgk/cor=cd hge/cor=bcd hgf/cor=cd hgo/cor=c hg3e/cor=bc hg3f/cor=cd hgb=abcd hg3b=abcd"
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g;s#/cor##g')
for k in $P; do q=$(echo $L | tr ' ' '\n' | grep -E "^$k(/cor)?="); n=${q%%=*}; t=$(y ${q#*=}); echo "$n $t 72"; echo "${n/$k/${k}1} $t 64"; done | xargs -P2 -L1 bash -c 'r $0 $1 $2'
