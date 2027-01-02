#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the south road, 3 at a time. The true turn of each place is used (letter:turn, as in jongno/js/namgyo.js)
cd $ROOT; r(){ timeout 1200 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
A=a:.26
L="tma=$A syg=$A shr=$A mjs=$A msn=$A msm=$A hys=$A jmd=$A jjg=$A bga=$A bgb=$A wy=a:.26,b:1.83 tmb=$A psk=$A bdr=d:-1.57 pfn=a:.1 pfs=a:.1 pfg=a:-.7 psd=a:-.7 pgs=a:-.7 oxk=a:.2 oxq=a:.2 oxn=a:.2 shp=a:.2 shl=a:.2 gtk=a:.2 pgk=a:.2 pgl=a:.2 bst=a:0 klb=d:-1.57 kla=d:-1.57 mbj=d:-1.57 dsd=d:-1.57 tlw=b:1.57,d:-1.57 tlv=b:1.57 cpt=a:-.67,d:-1.57 clh=a:-.37,b:.83,d:-1.57 jsb=d:-1.57 tls=a:-1.57 brk=a:-1.57 ctl=a:-.2"
w(){ echo "$L" | tr ' ' '\n' | grep "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $L | sed 's/=[^ ]*//g')
for k in $P; do t=$(w $k); echo "Sr_$k $t 72"; [ -f $S/b/Sr_${k}1.npz ] && echo "Sr_${k}1 $t 64"; done > $S/ltnm_$$.lst
xargs -P3 -L1 bash -c 'r $0 $1 $2' < $S/ltnm_$$.lst; rm -f $S/ltnm_$$.lst
