#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# getph.sh res map id... : download Poly Haven (CC0) maps into raw/ph
r=$1;m=$2;shift 2;mkdir -p "$ROOT/raw/ph"; cd "$ROOT/raw/ph"
printf '%s\n' "$@" | xargs -P 6 -I{} sh -c "[ -s {}_${m}_$r.jpg ] || curl -sSf -m 60 -A texture-fetch/1.0 https://dl.polyhaven.org/file/ph-assets/Textures/jpg/$r/{}/{}_${m}_$r.jpg -o {}_${m}_$r.jpg || echo miss {} $m"
