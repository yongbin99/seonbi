#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# yl prefix cols "office,s,v,h,ts,tv,dy,w[,hour]"... : pictures in the frame of one office (s along the street, v back from it)
. $ROOT/check/k.sh
yl(){ local p=$1 c=$2;shift 2;local a=();for v in "$@";do a+=("$(python3 - "$v" "$ROOT" <<'P'
import sys,math,re
q=sys.argv[1].split(',');t=open(sys.argv[2]+'/jongno/js/offices.js').read();o=re.search(r'\b'+q[0]+r':\[([^\]]*)\]',t).group(1).split(',');r=math.pi/2*(1 if o[4]=='O' else -1);x,z,d=float(o[0]),float(o[1]),float(o[3])
f=lambda s,v:(x+s*math.cos(r)+(d/2-v)*math.sin(r),z-s*math.sin(r)+(d/2-v)*math.cos(r))
a=f(float(q[1]),float(q[2]));b=f(float(q[4]),float(q[5]));print(','.join(['%.2f'%a[0],'%.2f'%a[1],q[3],'%.2f'%b[0],'%.2f'%b[1],*q[6:]]))
P
)");done;kv $p $c "${a[@]}"; }
