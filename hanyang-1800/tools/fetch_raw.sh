#!/bin/bash
# download the CC0 texture scans that are not kept in the repository (about 230 MB), and unpack the terrain
cd "$(dirname "$0")/../raw"; mkdir -p ph acg
sed -nE 's/^(.*)_([0-9]+k)\.(jpg)$/\1 \2/p' ph_files.txt | while read -r n r; do [ -s "ph/${n}_$r.jpg" ] || echo "$n $r"; done | \
 xargs -P 6 -L1 bash -c 'n=$0; r=$1; id=$(echo "$n" | sed -E "s/_(ao|diff|disp|nor_gl|rough|arm|metal|spec|translucent|col_?[0-9]*|coll?[0-9]*)$//"); curl -sSf -m 90 -A texture-fetch/1.0 "https://dl.polyhaven.org/file/ph-assets/Textures/jpg/$r/$id/${n}_$r.jpg" -o "ph/${n}_$r.jpg" || echo "missing $n $r"'
[ -s sharp_files.txt ] && while read -r f; do [ -s "ph/$f" ] || { n=${f%_2k.jpg}; id=$(echo "$n" | sed -E "s/_(diff|nor_gl)$//"); echo "https://dl.polyhaven.org/file/ph-assets/Textures/jpg/2k/$id/$f $f"; }; done < sharp_files.txt | xargs -r -P 6 -L1 bash -c 'curl -sSf -m 90 -A texture-fetch/1.0 "$0" -o "ph/$1" || echo "missing $1"'
while read -r z; do [ -s "acg/$z" ] || curl -sSfL -m 90 "https://ambientcg.com/get?file=${z%.zip}_1K-JPG.zip" -o "acg/$z" || echo "missing $z"; done < acg_files.txt
for g in *.hgt.gz; do [ -s "${g%.gz}" ] || gunzip -k "$g"; done
