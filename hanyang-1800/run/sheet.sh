#!/bin/bash
# sheet.sh cols "model|yaw|view" ... : pictures of several models on one sheet, 2 at a time
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; cd $ROOT; c=$1; shift; i=0; rm -f $S/sh_*.png $S/b/sh_*.png
for q in "$@"; do echo "$i|$q"; i=$((i+1)); done | tr '\n' '\0' | xargs -0 -P2 -I{} bash -c 'IFS="|" read -r i m y v <<< "{}"; timeout 60 $S/bl/bin/python blend/prev.py $m sh_${i}_ $y "$v" 2>&1 | grep -E "Error" ; mv $S/b/sh_${i}_0.png $S/sh_$i.png'
python3 check/mo.py $c $(seq -f "sh_%g" 0 $(($#-1)))
