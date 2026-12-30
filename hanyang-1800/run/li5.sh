#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
cd $ROOT; l(){ nice -n 8 python3 blend/light.py "$@" 2>&1 | grep -E "verts|Error|error"; }
l shop_s1/rowL SL:3.142; l shop_s1/rowR SR:3.142; l shop_s1 N0:0; l shop_s+g_brass/rowL SL:3.142; l shop_s+g_grain/rowR SR:3.142; l shop_s+g_grain N0:0; echo done
