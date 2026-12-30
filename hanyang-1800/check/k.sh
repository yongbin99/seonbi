#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# k js [name] : run in the open page.  kv prefix cols view... : pictures
k(){ node -e "const h=require('http');const r=h.request({port:8123,method:'POST'},s=>{s.pipe(process.stdout)});r.end(JSON.stringify({js:process.argv[1],f:process.argv[2],reload:process.argv[3]==='1'}))" "$1" "$2" "$3"; }
kv(){ local p=$1 c=$2 i=0;shift 2;for v in "$@";do IFS=, read -r x z h tx tz dy w hr <<< "$v";k "(()=>{hy.setHour(${hr:-9.5},1);hy.go($x,$z,$h,[$tx,$tz,$dy],$w===1);if($w===2){const Q=hy.S;Q.fly=false;Q.vy=0;Q.x=$x;Q.z=$z;Q.y=hy.city.ground($x,$z,terr($x,$z)+$h);Q.yaw=Math.atan2(($x)-($tx),($z)-($tz));Q.pitch=Math.atan2(hy.city.ground($tx,$tz,Q.y+1)+$dy-Q.y-1.6,Math.hypot(($tx)-($x),($tz)-($z)))}return hy.grab(5)})()" $p$i|cut -c1-700;i=$((i+1));done;python3 $ROOT/check/mo.py $c $(seq -f "$p%g" 0 $((i-1))); }
