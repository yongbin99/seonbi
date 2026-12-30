#!/bin/bash
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="${HANYANG_WORK:-$ROOT/work}"; export ROOT S; mkdir -p "$S/b"
# (re)start the page checker that I run myself
 cd "$S"; [ -f kp.pid ] && kill -9 $(cat kp.pid) 2>/dev/null; sleep 1; nohup node "$ROOT/check/keep.cjs" > keep.log 2>&1 & echo $! > $S/kp.pid; for i in $(seq 1 60); do grep -q "ready\|Error" $S/keep.log && break; sleep 1; done; head -3 $S/keep.log
