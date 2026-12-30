#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# light for the street of ministries, 2 at a time. a south, b east, c north, d west. The furniture of an office is lit inside its hall, before the hall itself
cd $ROOT; r(){ timeout 600 python3 blend/light.py "$1" "$2" $3 2>&1 | grep -E "Error|verts" | tr '\n' ' '|cut -c1-150; echo "$1"; }; export -f r
y(){ o=""; for c in $(echo $1 | grep -o .); do case $c in a) v=0;; b) v=1.5708;; c) v=3.1416;; d) v=-1.5708;; esac; o="$o,$c:$v"; done; echo ${o#,}; }
F="fij=d fhs=d fgr=d fye=b fjc=b fsh=b fbj=b fhj=b fgj=b fho=d"
L="ra=abcd rb=abcd rc=abcd rd=bd re=acd rg=bd rh=b rf=abcd gta=bd dna=bd dnb=d nca=acd ncb=bd dji=bd pdq=bd ysg=a plt=bd drn=b brs=b hit=bd ntb=bd scr=bd chh=bd jst=b jal=c arm=a ldg=a tim=c wla=ab wlb=ab ogg=ac wel=bd jar=acd nui=d nij=d nhs=d nho=d ngr=d nye=b njc=b nsh=b nbj=b nhj=b ngj=b"
w(){ echo "$F $L" | tr ' ' '\n' | grep -E "^$1=" | sed 's/.*=//'; }
[ -n "$1" ] && P="$@" || P=$(echo $F $L | sed 's/=[a-z]*//g')
for k in $P; do t=$(y $(w $k)); if echo " $F" | grep -q " $k="; then h=dna; [ $k = fho ] && h=dnb; echo "U_$h+U_$k $t 40"; else n=72; case $k in dna|dnb|nca|gta) n=56;; esac; echo "U_$k $t $n"; [ -f $S/b/U_${k}1.npz ] && echo "U_${k}1 $t 64"; fi; done > $S/ltu.lst
grep "+" $S/ltu.lst | xargs -P2 -L1 bash -c 'r $0 $1 $2'; grep -v "+" $S/ltu.lst | xargs -P2 -L1 bash -c 'r $0 $1 $2'
