#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
cd $ROOT; T="N:0,S:3.142,W:1.463,E:4.604"; l(){ python3 blend/light.py "$@" 2>&1 | grep -E "verts|Error|error"; }
case $1 in
1) l bell N:0 128; l bell1 N:0; l house N:0 128; l house1 N:0;;
2) l shop+g_silk/row $T; l shop+g_cotton/row $T;;
3) l shop+g_paper/row $T; l shop+g_tabby/row $T;l shop+g_ramie/row $T;;
4) l shop+g_fish/row $T; l shop1/row $T; 
 l shop_s1/rowL SL:3.142; l shop_s1/rowR SR:3.142; l shop_s1 N0:0; l shop_s+g_brass/rowL SL:3.142; l shop_s+g_grain/rowR SR:3.142; l shop_s+g_grain N0:0;;
esac
