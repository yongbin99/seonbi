#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# mko.sh kinds... : near, middle and far models of the ordinary houses, 4 at a time (goods of the shops, g..., only near)
cd $ROOT; for k in "$@"; do echo "$k 0"; [ ${k:0:1} = g ] || { echo "$k 1"; echo "$k 2"; }; done | xargs -P4 -L1 bash -c 'o=H_$0; [ $1 != 0 ] && o=H_${0}_$1; timeout 170 python3 blend/make.py minga $o "kind=\"$0\",lod=$1" 2>&1 | grep -v "^  File\|^    " | tail -2 | cut -c1-230'
