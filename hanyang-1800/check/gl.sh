#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# gl prefix cols "x,z,h,tx,tz,dy,w[,hour]"... in the palace frame of Gyeongbokgung
. $ROOT/check/k.sh
gl(){ local p=$1 c=$2;shift 2;local a=();for v in "$@";do a+=("$(python3 - "$v" <<'P'
import sys,math
q=sys.argv[1].split(',');r=-.047;C,S=math.cos(r),math.sin(r);f=lambda a,b:(-530+a*C+b*S,-948-a*S+b*C)
a=f(float(q[0]),float(q[1]));b=f(float(q[3]),float(q[4]));print(','.join(['%.2f'%a[0],'%.2f'%a[1],q[2],'%.2f'%b[0],'%.2f'%b[1],*(q[5:]+['1'] if len(q)<7 else q[5:])]))
P
)");done;kv $p $c "${a[@]}"; }
