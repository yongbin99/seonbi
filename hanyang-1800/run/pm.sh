#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# pm.sh "MODEL yaw view" ... : one view of each of several models, 2 at a time -> m.png (3 columns)
 cd $ROOT; i=0; rm -f $S/pm_*.png; L=""
for a in "$@"; do printf '%s %s\n' pm_$((100+i)) "$a"; L="$L pm_$((100+i))"; i=$((i+1)); done | xargs -P2 -L1 bash -c 'SPP=${SPP:-6} timeout 110 '$S'/bl/bin/python blend/prev.py $1 $0 $2 "$3" 2>&1 | grep -E "Error" ; mv '$S'/b/$00.png '$S'/$0.png'
python3 $ROOT/check/mo.py 3 $(cd $S; ls pm_*.png | sed 's/.png//')
