// true in the full version that runs on your own computer. tools/light_copy.py writes false into the lighter copy, which has no tex/sharp folder.
export const LOCAL=true;
// pictures that the lighter copy keeps as WebP: the same name, another ending
const WEBP=/^(tex\/(art|h_art|h_alb|h_nrm|h_gn|h_mis|normal|normal_1k|albedo|albedo_1k)\.jpg|data\/(splat[12]\.jpg|(height|outer_h|outer_s|noplant|bank)\.png))$/;
export const pic=u=>!LOCAL&&WEBP.test(u)?u.replace(/\w+$/,'webp'):u;
