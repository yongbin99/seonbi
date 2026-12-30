#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# pv.sh model yaw view... : render previews 2 at a time -> m.png
 m=$1; y=$2; shift 2; n=$#; h=$(( (n+1)/2 )); cd $ROOT
rm -f $S/pva*.png $S/pvb*.png $S/b/pva*.png $S/b/pvb*.png
(timeout 115 $S/bl/bin/python blend/prev.py $m pva $y "${@:1:$h}" 2>&1 | grep -E "Error|error" & [ $n -gt $h ] && timeout 115 $S/bl/bin/python blend/prev.py $m pvb $y "${@:$((h+1))}" 2>&1 | grep -E "Error|error" & wait)
mv $S/b/pva*.png $S/b/pvb*.png $S/ 2>/dev/null; python3 $ROOT/check/mo.py 2 $(cd $S; ls pva*.png pvb*.png 2>/dev/null | sed 's/.png//')
