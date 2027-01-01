#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# mkhh.sh kinds... : near and far models of the valleys under Inwangsan, 4 at a time
cd $ROOT; for k in "$@"; do echo "$k 0"; echo "$k 1"; done | xargs -P4 -L1 bash -c 'o=Ut_$0; [ $1 = 1 ] && o=Ut_${0}1; timeout 110 python3 blend/make.py utdae $o "kind=\"$0\",lod=$1" 2>&1 | grep -v "^  File\|^    " | tail -2 | cut -c1-230'
