#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
cd $ROOT; A=.1047; a=a:.1047; b=b:3.2463; c=c:-1.4661; d=d:1.6755; e0=e0:-.2443; e1=e1:2.8973; e2=e2:1.3265; e3=e3:-1.8151; s=s:-.0523; g=g:-.1393; j=j:-.1043; jb=jb:3.0373
r(){ [ $# = 3 ] || echo bad; python3 blend/light.py "$1" "$2" $3 2>&1 | grep -v "^Q_" | tr '\n' ' '; echo " $1"; }
for x in "hui $a" "dae $e0" "jing $e0" "seong $s" "jung $j" "jip $e0" "gwan $g"; do set -- $x; r Q_$1 $2 72; r Q_${1}1 $2 64; done
for x in "hg $b,$c,$d,$e1,$e2,$e3,$jb" "hg3e $b,$e1" "hg3f $b,$e1" "hge $d,$e2,$jb" "hgf $c,$e3,$jb" "hgk $e3" "hgo $b,$jb" "hgs $e1"; do set -- $x; r Q_$1/cor $2 96; r Q_${1}1/cor $2 64; done
for x in "w10 $a,$c,$e0,$e2" "w5 $a,$c,$e0,$e2" "pgate $a,$c,$e0,$e2" "bedk $e0" "jang $e0" "gi $j" "yeon $a"; do set -- $x; r Q_$1 $2 96; r Q_${1}1 $2 64; done
echo ALLDONE
