#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# tour.sh i j k ... : one still per tour stop -> t<i>.png (paused render, 3 browsers at a time)
 a=(); n=$#; k=0; b=("" "" ""); for i in "$@"; do b[$((k%3))]+="{f:'t$i',js:\"hy.S.hold=1;hy.begin();document.getElementById('fade').style.display='none';hy.step(0,$i).then(()=>hy.grab())\"},"; k=$((k+1)); done
W=${W:-900} H=${H:-560} $S/par.sh index.html "[${b[0]}]" "[${b[1]}]" "[${b[2]}]"
