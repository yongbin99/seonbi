#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S
# lto.sh [kinds...] : light for the ordinary houses, 2 at a time; goods are lit inside their shop
cd $ROOT; r(){ timeout 900 python3 blend/minga_light.py $1 $2 2>&1 | grep -E "Error|verts" | cut -c1-150; }; export -f r
for k in ${@:-h0a h0b h1a h1b h2 h3 h4 h5 h6 h7 h8 h9 h10 h11 g7r g7c g7p g7v g8g g8t g8i g8m g9c g9p g9f g9s}; do case $k in g*) echo "H_$k/H_h${k:1:1} 64";; *) echo "H_$k 60"; echo "H_${k}_1 64"; echo "H_${k}_2 96";; esac; done | xargs -P2 -L1 bash -c 'r $0 $1'
