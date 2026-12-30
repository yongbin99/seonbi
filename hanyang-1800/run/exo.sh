#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S
# exo.sh [files...] : data files of the ordinary houses, 2 at a time
cd $ROOT; echo ${@:-hou hma hmb hmc hmd hme hmf hmg hmh hmi hmj hmk hml hmm hmn} | tr ' ' '\n' | xargs -P2 -I{} bash -c 'python3 blend/minga_export.py {} && python3 blend/pack.py {} && rm -f jongno/data/{}.txt' 2>&1 | grep -v "^  "
