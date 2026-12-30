#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
cd $ROOT; L=$S/lt.log; A=.1047; b=a:.1047; B=b:3.2463; C=c:-1.4661; D=d:1.6755
r(){ python3 blend/light.py "$1" "$2" ${3:-96} 2>&1 | grep -v "^P_" | tr '\n' ' '; echo " $1"; }






for x in "cor $b,$B,$C,$D" "corw $B,$C,$D" "corg $C" "corh $D" "corf $b,$B,$C" "core $b,$B,$D" "cork $B,$C,$D" "corkf $B" "corke $B" "cor2 $C" "cors $C,$D" "corsa $b" "corsb $b" "corsg $B" "corsh $B"; do set -- $x; r P_$1/cor $2; r P_${1}1/cor $2 64; done
echo ALLDONE
