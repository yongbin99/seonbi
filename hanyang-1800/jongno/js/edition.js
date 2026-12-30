// true in the full version that runs on your own computer. tools/light_copy.py writes false into the lighter copy, which has no tex/sharp folder.
export const LOCAL=true;
// pictures that the lighter copy keeps as WebP: the same name, another ending
export const pic=u=>!LOCAL&&/^tex\/(art|h_art|h_alb)\.jpg$/.test(u)?u.replace('.jpg','.webp'):u;
