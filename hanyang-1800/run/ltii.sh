#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for Noryang, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/noryang.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
P_=c:2.86 T=c:2.9 X=b:1.186,d:4.328 N=a:-.385
L="brd=c:2.757,$N bsb=$X bsm=$X bss=$X gbt=$X emp=$N fa=a:.3 fb=a:.3 fc=a:.3 fd=a:.3 fe=a:.3 hsm=c:2.757 ldg=c:2.757,$N ybj=$P_ sto=$P_ tnt=$N scr=$P_ sod=a:-.3,c:2.8 tma=$T tmb=$T tmc=$T tmd=$T tme=$T sdb=$T mjs=$T scs=$T gda=$T gdb=$T"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "No_$k $t 72"; [ -f $S/b/No_${k}1.npz ] && echo "No_${k}1 $t 64"; done > $S/ltii_$$.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltii_$$.lst; rm -f $S/ltii_$$.lst
