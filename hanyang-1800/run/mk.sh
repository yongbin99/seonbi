#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# mk.sh kinds... : build near and far models, 4 at a time
cd $ROOT; for k in "$@"; do echo "$k 0"; [ $k != pave ] && echo "$k 1"; done | xargs -P4 -L1 bash -c 'o=P_$0; [ $1 = 1 ] && o=P_${0}1; python3 blend/make.py palace $o "kind=\"$0\",lod=$1" 2>&1 | tail -1 | cut -c1-210'
