#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the city wall and its gates, 2 at a time. Each gate stands at its own angle; everything else is worked out for the eight directions a to h, 45 degrees apart, and the page takes the nearest
cd $ROOT; r(){ timeout 900 python3 blend/light.py "D_$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ case $1 in dni) echo a:-1.0161; return;; sou) echo a:-.8735; return;; hyh) echo a:2.1124; return;; gwh) echo a:1.3372; return;; chu) echo a:-2.0539; return;; sjg) echo a:2.3727; return;; hji|ogd) echo a:-1.3957; return;; isa) echo a:1.0064; return;; igy) echo a:1.0915; return;; esac
  o=""; for c in $(echo $2 | grep -o .); do case $c in a) v=0;; b) v=.7854;; c) v=1.5708;; d) v=2.3562;; e) v=3.1416;; f) v=-2.3562;; g) v=-1.5708;; h) v=-.7854;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
L="dni=a sou=a hyh=a gwh=a chu=a sjg=a hji=a ogd=a sta=h stb=cdfgh gdh=abef flg=cdfgh ntb=bcdgh crt=gh fwd=bcd hhb=cdgh jig=bcdfh hut=bch sye=ch psn=df bst=a bsf=a hha=e wod=e jar=g isa=a igy=a wta=acdefh wtb=acdefh wsa=abcdefgh wsb=abcdefgh wja=abcdefgh wjb=abcdefgh wma=abcdefgh wmb=abcdefgh wpa=abcdefgh wpb=abcdefgh wph=abcdefgh"
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[a-z]*//g')
for k in $P; do q=$(echo $L | tr ' ' '\n' | grep -E "^$k="); t=$(y $k ${q#*=}); n=72; case $k in dni|sou|hyh|gwh|chu|hji) n=56;; esac; echo "$k $t $n"; echo "${k}1 $t 64"; done | xargs -P2 -L1 bash -c 'r $0 $1 $2'
