#!/bin/bash
# Hands every part of the whole city over from the open page (node check/keep.cjs, all areas) to $HANYANG_WORK/cy: bash unreal/city.sh, or bash unreal/city.sh areas0 ... areas6 sites houses ... (a fresh page has to load the areas first)
cd "$(dirname "$0")/.."; O="${HANYANG_WORK:-work}/cy"; mkdir -p "$O"
P=("$@"); [ $# = 0 ] && P=(areas0 areas1 areas2 areas3 areas4 areas5 areas6 now west taken shore splat1 splat2 sites houses wall ring rest dams people misc gard ponds world plants-64 plants-32 plants0 plants32 shrubs terr-3655,-4651,4097,1024,2 terr-3655,-2603,4097,1024,2 terr-3655,-555,4097,1024,2 terr-3655,1493,4097,1025,2 terr-9005,-9001,501,361,50 $(seq -f terrB%g 0 28))
for p in "${P[@]}"; do node -e '
const h=require("http"),fs=require("fs");const js="const PART="+JSON.stringify(process.argv[1])+";\n";const src=fs.readFileSync("unreal/city.js","utf8").replace(/^\/\/.*\n/,"");const body="(async()=>{"+js+"return JSON.stringify(await "+src.trim()+")})()";
const r=h.request({port:8123,method:"POST"},s=>{let b=[];s.on("data",d=>b.push(d));s.on("end",()=>{const t=Buffer.concat(b).toString();const e=t.lastIndexOf("\"")+1;let v=t.slice(0,e);try{v=JSON.parse(v)}catch(x){}fs.writeFileSync(process.argv[2],v);console.log(process.argv[1],v.length,v.slice(0,160).replace(/\n/g," "),t.slice(e,e+300))})});r.end(JSON.stringify({js:body}))' "$p" "$O/$p.json"
done
