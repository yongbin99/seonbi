#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
cd $ROOT; for k in silk cotton tabby ramie paper fish; do [ blend/goods.py -nt $S/b/g_$k.npz ] && python3 blend/make.py goods g_$k "kind='$k'"; done
