#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the garden models, 2 at a time (each uses several threads)
cd $ROOT; r(){ timeout 100 python3 blend/light.py "R_$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '; echo "$1"; }; export -f r
B=.4014; E=1.9722
L="juh=$B buy=$B yhd=2.0595 seo=$E hui=$B che=$B eos=$B ter=$B bte=$B bup=$B ste=$E yeg=3.5430 gae=3.5430 aep=.005 ary=.005 wsp=.005 eoh=1.576 bul=1.552 jon=.1047 hmp=.1047 npp=.1047 sqp=.1047 rnp=.1047 sq2=.1047 brg=.1047 pye=.5237 chg=.4712 cwg=.5407 nhj=.1047 chh=-.2093 soy=.3837 tae=.1745 pdy=.2047 nsj=-1.4661 oam=.1047 w10=.1047,b:3.2463,e:1.6755"
for q in ${@:-$L}; do [[ $q == *=* ]] || q=$(echo $L | tr ' ' '\n' | grep "^$q="); echo "${q%%=*} a:${q#*=} 72"; echo "${q%%=*}1 a:${q#*=} 64"; done | xargs -P2 -L1 bash -c 'r $0 $1 $2'
