# Hanyang 1800 — working notes (resume here)
Goal: walkable three.js reconstruction of Seoul (Hanyang), early summer 1800 (Jeongjo 24, before the king's death).
Decisions: origin = Jongnu bell 126.9830E 37.5700N; x=east, y=up, z=south (m). Inner terrain 8192 m @4 m centred 126.988,37.575; outer 32 km.
- tools/ = offline Python (data, textures, sign atlas) -> site/data, site/tex ; site/ = page (index.html + js modules + vendored three)
- raw/ = SRTM (skadi) + Overture/OSM 2026-12-16 extracts
- Honesty: every place has certainty: surveyed | documented (approx. position) | conjectural
- 1800 facts: Gyeongbokgung ruin since 1592; Tongmyeongjeon burnt 1790 (rebuilt 1834); Jongmyo Jeongjeon 15 chambers (19 in 1836), Yeongnyeongjeon 12; no Nakseonjae/Yeongyeongdang (1847/1828); Wongaksa pagoda top 3 tiers on ground; Six licensed shops after 1794: 입전 면포전 면주전 지전 저전 포전; Jangyongyeong exists 1793-1802; no Buddhist monks in walls; 1789 census 22,094 households in / 21,835 out.
Checklist: [x] geo data (tools/geo1.py then geo2.py) [x] textures (tools/tex.py) [x] signs+art atlas (tools/art.py) [ ] engine/terrain [ ] building kit [ ] houses+interiors [ ] monuments [ ] people [ ] UI/tour [ ] test+publish
Progress (js): core.js, kit.js, hall.js (buildings+12 house types), land.js (terrain/streams/flora/sky), mon.js (monuments), city.js (placement, LOD, ground/collide), people.js done & screenshot-checked. Test pages site/_*.html (do NOT publish), tools/shot.js takes screenshots.
DONE: main.js, text.js, sound.js, index.html, style.css written; 19 tour stops, 112 places, phone/720px layouts, walking, talk, lamps checked. Publishing next.

== V2 (far more realistic textures/graphics, natural people, trees & shrubs through the city, fix walls/gates with no opening) ==
Sources: npm ara3d-data (MakeHuman CC0 data only) -> raw/mh; ez-tree (MIT; bark and leaf textures only, own generator) -> raw/ez; scanned surfaces from Poly Haven and ambientCG (CC0).
Order: [x]1 (tools/walls.py + tools/audit.js/.py; work gs.sh for gate sheets) walls/gates audit [ ]2 people (tools/people.py -> skinned instanced, draped hanbok) [ ]3 trees+planting [ ]4 renderer (IBL, cascades, GTAO, bloom, AgX) [ ]5 scanned materials [ ]6 test+republish (slug above; base_version = live)

== V2 pipeline (done) ==
Surfaces: tools/getph.sh -> raw/ph, raw/acg; `python3 tools/scan.py` (20 s) -> site/tex/albedo(_1k).jpg, normal(_1k).jpg. Layer 29 = macro noise, not a surface.
Streams: tools/mouths.py (run once from raw/*_pre backups). Walls/gates: tools/walls.py; check with `node tools/audit.js` then `python3 tools/audit.py` (0 gates sealed, 6 small closed gaps left on purpose).
Plants: tools/trees.py (tree meshes), tools/leaftex.py (leaf atlas), tools/plant.py (positions; needs work colliders.json from audit.js; rerun after any house/wall change).
People: tools/build_people.py -> tools/export_people.py -> site/data/people.bin; site/js/rig.js draws them.
Picture: site/js/post.js (AO samples must be snapped to depth texel centres or flat ground shows bands).
Credits: site/licenses.txt and SOURCES in site/js/text.js.
Packing: python3 tools/pack.py turns data/*.bin into the *.txt files the page loads (.bin is not served on public links; publish only the .txt).

== V3 study: Jongno crossroads rebuilt (jongno/, separate copy; site/ = live v2, untouched) ==
Models: blend/*.py own geometry kit (roof tiles, brackets, lattice, stones, goods) -> blend/make.py -> light.py bakes sky + sun bounce at 5 hours + lamps per vertex (Embree) -> export.py -> data/jong.txt.
Blender 5.3.1 (bpy in a venv) = reference renders and the cloth simulation of the people (blend/hsim.py). The page itself holds no Blender code.
Order: scratch mk.sh (models), li.sh 1-4 + li5.sh (light), export.py. Light tags N/S/W/E = facing; SL/SR/N0 = small shops with a neighbour on one side or none.
People: hspec.py (ten people) -> hb.py (body, motion, garment shells) -> hprep.py (pins) -> hsim.py (Blender cloth, 5-20 min each) -> hfin.py (collars, ties, hair, hats, shoes, sky, movement compression) -> folk.py -> data/folk.txt. New hands on people whose cloth is already simulated: `python3 blend/hb.py hands NAME...`, then hfin.py. Fingers bend towards PALM() in tools/mh.py, the side on which the thumb lies; the simple figures (tools/build_people.py, tools/export_people.py, then `blend/pack.py people`) use the same function. js/folk.js plays them; inside the area old walkers are shown as new ones (AS map), unmatched kinds turn back at the edge.
Page: js/jong.js (materials, sites, toggle, key B). Computers load it at start; phones on request.
Merchant trousers: hsim with ONLY=pants (held near fitted place), then simulated folds blended back to the fitted cloth wherever the knee pushed through.
Walk: blend/gait.py solves leg angles for planted feet -> gait.json.

## Palace rebuild (jongno/, December 2026)
- Geometry: `blend/palace.py` (KIND table) on `blend/pkit.py`; build with `make.py palace P_<kind> 'kind="<kind>",lod=0|1'`.
- Light: `blend/light.py P_<kind>[/cor] tag:yaw`; ground grids have their own half size (HALF) and also measure terrace and floor levels.
- Export: `python3 blend/export.py pal` -> data/pal.txt; `python3 blend/folk.py pal` -> data/pfolk.txt. Without `pal` they write the Jongno files.
- Page: `js/palace.js` (layout in `plan()`, metres from the throne hall), class Rebuilt holds both places and the shared people.
- The ground under the courts is levelled in `grade()` in city.js, so both versions stand on the same terrain.
- Terraces block from the side (`g.plat`); they are climbed by their steps.

## Royal living quarters (jongno/, December 2026)
- Geometry: `blend/nae.py` (KIND table; reuses pkit.py and palace.py); build with `make.py nae Q_<kind> 'kind="<kind>",lod=0|1'`; court earth = kinds yh yd yp ys yj (lod 0 only).
- Light: `light.py Q_<kind> tag:yaw`; export `python3 blend/export.py nae` -> data/nae.txt + nae2.txt (one stream cut at 20 MiB, 32 MiB per file is the limit).
- Page: `js/nae.js` (class Nae extends Palace; frames FR, court heights YH, zones), `js/rebuilt.js` holds the three areas and the shared people. Terrain pads and old-wall removal: LQ and inLQ() in city.js.
- Painted ceiling panels must stop short of the beams (coffers in pkit.py), otherwise their corners measure no light and the ceiling is black.
- Rooms: the eye opens by the open sky measured at the visitor (uIn in main.js, exposure in post.js).
- Vertex arrays are freed after upload (jong.js part()).
- Still the earlier version: rear garden, Changgyeonggung.

## Rear garden (Huwon)
- Models: `blend/huwon.py` (kinds, prefix `R_`), boards and dragon ceiling `blend/art3.py`; light `blend/light.py`; data `python3 blend/export.py won` -> `jongno/data/won.txt` + `won2.txt` (~32 MB).
- Page: `jongno/js/garden.js` (layout, ground, stream, paths, pond openings), `jongno/js/won.js` (placement, people, `trees`), hooks in main, city, land, flora, rebuilt, core.
- Collision and candle lights of a rebuilt building use the new building's position (`o.nS`), not the old one's.
- Conjectural: Eosudang, Yeolgogwan/Gaeyuwa forms, the two square ponds and round pond (places and sizes), terrace planting, furniture, door patterns. Left out: Simchujeong, Cheoknoedang, Mangchunjeong, Cheonhyanggak. Later than 1800 and so absent: Yeongyeongdang, Uidumgak, Gwallamjeong, Seungjaejeong, greenhouse, big Chundangji.
- Known: thin light streaks on eave rafters at night.

## Changgyeonggung
- Models: `blend/chang.py` (kinds, prefix `Y_`; reuses palace.py, nae.py, huwon.py), name boards `blend/art4.py`; light `blend/light.py Y_<kind>[/cor] tag:yaw` with a south, b east, c north, d west, w Wolgeunmun; data `python3 blend/export.py cha` -> `jongno/data/cha.txt`, `cha2.txt`, `cha3.txt` (45 MB). Light is stored only for the directions in use (table in export.py).
- Page: `jongno/js/court.js` (frame with the throne hall as origin, x east, z south; court levels, terrain pads, courts), `jongno/js/cha.js` (placement, people, trees). Old partition walls that would cross a new court are switched off with the area (`oldWall`, `lq` 2 in city.js).
- Openings in the ground for ponds are switched per area (`openings` in garden.js); woodland masks of several areas add up (`addGarden` in flora.js).
- Conjectural: Hwanchwijeong place and form, galleries and walls of the inner courts, the ranges for palace women and offices, furniture, planting, instrument on Gwancheondae, Jagyeongjeon facing east.

## Jongmyo, the royal shrine (rebuilt)
Models `blend/jongmyo.py` (prefix `Z_`), boards `blend/art5.py`, light `blend/light.py`, export `python3 blend/export.py jmy` -> `jongno/data/jmy.txt`, `jmy2.txt` (24 MB). Layout and ground levels `jongno/js/shrine.js`, buildings and people `jongno/js/jmy.js`.
- Recorded: main hall 7 chambers (1395), 11 (1608), 15 (1726), 19 (1836); second hall 12 chambers until 1836; two-bay side rooms, open east arm, closed west arm, plank doors, brick rear wall, round columns, gabled roofs, plain red and green paint; the pavilion Mangmyoru alone has a hip-and-gable roof. Outer halls and gates stand where the surveyed map has them.
- Main hall: 15 chambers of 3.8 m; the surveyed hall is shortened by four chambers at its east end, so its middle moves 7.4 m west.
- Guesses: terrace sizes, court walls, south gate on the axis, size of ministers' hall, kitchens and musicians' halls in 1800, pond outlines, all furniture, west gate of the main court, place of the inspection platforms.
- Imagined: the rehearsal with 36 dancers (six rows of six was the rule for a king). Performers wear dark everyday robes. Tablets carry no names.
- Fifteenth chamber empty: Jeongjo was still alive in early summer 1800.
- What is stored (`blend/export.py`): light in steps `STEPS` (written into the file as `lq`, one list of values per channel; `lit()` in js/jong.js looks them up), positions to half a millimetre (`STEP`), numbers of one kind next to each other. About two thirds of an area is light, and most of that is noise of the calculation, so the steps decide the size (since then it is packed by `blend/fields.py`, see below). Sky light needs fine steps in the dark: uniform steps of 4 gave smudges on the ceilings of dim rooms. Finer steps for the sun hours cost 12-20% more and hardly change the picture (measured on `nae`). All areas together went from 169.5 to 118.5 MB.
- `apart()` in export.py moves faces that lie back to back in one place .75 mm outward each; before, they flickered (railing panels of the thrones).
- Data sets travel as lossless PNG containers. `blend/pack.py NAME` (after `blend/export.py`) compresses with LZMA and stores the bytes in the picture; `js/lzma.js` unpacks them in the page (made by `blend/lzgen.py`). One file per area, about 40% smaller than before; every file has a fingerprint in `check/data_sha256.json`. The `.txt` files in `data` are only the input for pack.py and are not shipped. One artifact version may hold 256 MiB.
- Stored light and the movement of people are packed another way: `blend/fields.py` (needs the Python package numba; page: `js/fields.js`, called by `unpack()` in core.js). The light of a point in all directions and hours is turned onto axes of its own (one matrix a part), rounded to `STEP` in units of the export steps, told from a neighbouring point on the surface and sent through an adaptive range coder. Light and movement lie behind the LZMA stream in the same picture (chunk `fiLd`); the page fills them into the usual layout, so nothing else had to change. Files without that chunk still load.
- This loses a little: light is off by about 2 to 3 of 255 (the noise of the calculation is 4), warm tint by 7, movement by .2 mm. So never pack a finished file a second time from its own contents: `pack.py` refuses; export again instead. Everything else (positions, colours, triangles) stays exact. The matching of Python and page is checked with `node check/un.cjs jongno NAMES`: it unpacks in Chromium and compares fingerprints. The page is the one that counts: rounding must be written the same way in both (`floor(x+.5)`, same order of sums).
- `export.py` now writes light in plain 0-255 (`lv:1` in the header) and leaves the rounding to fields.py; the light of repeated pieces (`i`) still uses the steps in `lq`.
- The weeds for Unreal are called `M_wd0` to `M_wd6`. They were `W_w0` to `W_w6` once and had replaced two walls of Gyeonghuigung of the same name (`W_w2`, `W_w5`); those walls were made again with `run/mkh.sh w2 w5`.
- What the shapes still take can hardly shrink further: byte planes, other LZMA settings and zigzag change it by less than 1%.
- `tools/light_copy.py` packs again, always from the local file, never from an earlier light copy: stored light in steps of `STEP` 2 instead of 1.6, with a tolerance that follows the surface (`BYSIZE`, `loose()` in fields.py: tight on everything from 40 cm on, on joints in floors and in the dark, loose on brackets, tiles and laths), movement in steps of .3 mm, the points of people in steps of .15 mm and their places on the cloth in steps of a thousandth of the picture (`PLACE`, `CLOTH`: fields.py takes them along, entries `e` with chances of their own from `OWN` on), and street goods with surface direction and sky light in steps of three (`rounded()`). `world.json`, `houses.json` and `art.json` travel as PNG there (`PACKED`; `J` in core.js). Only changed files are packed again, so after a change of these numbers delete the packed files in `work/light/data` first; all of them take a quarter of an hour. Check: `node check/un.cjs work/light NAMES`.
- Coarser light everywhere (`STEP` 3.2) saves 7 MiB more but leaves patches on floors and ceilings of dim rooms; the earlier 2.4 had them too. Compare rooms such as the queen's bedroom in Daejojeon (tour stop 192) with the local version after a change, always from the same spot: on the first visit the viewer stands a little lower, before the floor is there.
- Measured, not worth trying again: the coder of fields.py for street goods or for the shapes of buildings (they repeat so often that LZMA does better), finer or coarser places on the texture, rounded colours (dark ones change visibly).
- `tools/light_copy.py` turns the pictures in `WEBP` into WebP, asked for through `pic()` in js/edition.js (keep the two lists alike). The heights of the ground and the small maps are kept without loss (quality 0). Do not add `normal*.jpg` or `splat1.jpg`: they hold separate values in the three colours, and WebP halves the sharpness of colour.
- Lattice bars of these windows stand 1.5 mm clear of the paper (`Hs.BZ`); in the other areas they nearly touch it and can flicker from inside.

## Gyeongbokgung ruins
- Models `blend/gyeongbok.py` (prefix `X_`), light with `blend/light.py`, export `python3 blend/export.py gbg`, pack `python3 blend/pack.py gbg` (gbg.png, gbg2.png).
- `jongno/js/ruins.js`: palace frame (throne hall at -530,-948, turned -.047), pads, stream (`BED`, own depth per point `dd`, cut into the ground by `D.dig`), wall lines, gates, marks grid (1 grass only, 2 clear). `jongno/js/gbg.js`: layout, trees, people, far wall pieces (one mesh per ~90 m beyond 230 m).
- The old broken wall is in its own city cells (`lq` 4) and hidden while the rebuilt version shows. The stream and levelled ground are shared by both versions.
- Pond openings: `uPa` in js/land.js (20 places).
- Tour stops carry `g:1`; the area loads two stops before.
- Unchecked against the source: broken pillars (8), broken bridge, islet pines, anglers, archery (memory of Yu Deukgong 1770). Hangyeong jiryak puts Ganuidae south of Gyeonghoeru; the model has it north.

## Street of the Six Ministries (Yukjo-geori)
- Models `blend/yukjo.py` (prefix `U_`): `run/mku.sh kinds...` builds near and far versions, `run/ltu.sh kinds...` lights them, then `python3 blend/export.py yuk` and `python3 blend/pack.py yuk` (yuk.png, yuk2.png). The kinds and their light directions are listed in `run/ltu.sh`. mku.sh hides most Python messages: check that every kind prints a line, also the far one (`...1`), or an old model stays in use. `blend/art6.py` adds the board of Yeongsugak.
- `jongno/js/offices.js`: plots, levels and `plan()` (everything placed, one table row per office). Office frame: s along the street, v back from the street front. `jongno/js/yuk.js`: trees, people, ponds.
- The avenue runs from z -60 to -640, about 60 m wide, centre x -538. Kitchen gardens are kept off it in the ground shader (js/land.js).
- Ponds: `uPa` has 20 places (P5 in js/garden.js).
- Tour stops carry `y:1`; place them with `c.yj(office,s,v,h,ts,tv,th[,floor])`.
- Checks: `check/yl.sh` (pictures in an office frame), `check/wy.js` (walks, and places that must stop you).
- Documented: which offices, their order and side; the width of the street; the gate of the Inspectorate (excavated: one bay of 5.12 m, three deep) and stone drains; Taxation (Takjiji 1788: hall of 12 bays with verandas all round, 125 bays of stores, square pond with a T-shaped pavilion); Justice (Chugwanji 1781: hall of 10 bays, two stones in the front court, lotus pond at the back); Yeongsugak of the Club of Elders (1719).
- Guessed: plot sizes and court plans, all other halls, furniture, notice boards, the petition writer. State Council: no source found for its state in 1800; the three halls follow the 1860s. Sources were read as search summaries, not in full.

## Sungnyemun, the South Pond and Chilpae
- Models `blend/namdae.py` (prefix `N_`): `run/mkm.sh kinds...` builds near and far versions, `run/ltm.sh kinds...` lights them, then `python3 blend/export.py sun` and `python3 blend/pack.py sun`. Kinds and light directions are listed in `run/ltm.sh`; `run/sheet.sh` puts previews of several models on one sheet.
- `jongno/js/nammun.js`: gate, pond and market frames (`gt`, `pt`, `to`), levelled ground, the city wall bent to the gate, and `plan()`. `jongno/js/sun.js`: wall sections beside the gate, stairs, trees, people.
- Tour stops carry `m:1`; place them with `c.sg('g'|'p'|'r',x,z,h,tx,tz,ty[,floor])`: gate (along the wall, outwards), pond, market road (metres west, metres north).
- People who pass under a building with an upper floor need the walker option `low`, otherwise they are put on the upper floor. Street people start at most 4.5 m above the ground.
- Checks: `check/wn.js` (walks up the wall, into the pavilion and upstairs, through the arch and the yard; places that must stop you).
- Recorded: gate of five by two bays on two floors, base about 12 m deep, arch about 5 m wide, wall attached on both sides, lotus pond outside, market with rice, cloth and fish. Guessed: length of the base, bay widths, size of the pond, every shop, stall, house, the watch post and the wholesaler's yard. Sources were read as search summaries, not in full.
- `blend/pkit.py`: the corner beam under a hipped roof is now shorter, because the long one showed through steep roofs. Models of other areas keep the old one until they are rebuilt.
- In the Unreal version the stalls, goods and crowd of this market and of Ihyeon come from `unreal/fairs.py` instead (see `unreal/README.md`); shops, gate, pond and carts stay as placed here.

## Heunginjimun, the water gates and Ihyeon
- Models `blend/dongdae.py` (prefix `E_`): `run/mke.sh kinds...` builds near and far versions, `run/lte.sh kinds...` lights them, then `python3 blend/export.py heu` and `python3 blend/pack.py heu`. Kinds and light directions are listed in `run/lte.sh`. The gate and its curved wall are lit together (`gat+ong`). The pavilion reuses `gat()` of `blend/namdae.py` with other measures. Boards: `blend/art8.py`.
- `jongno/js/dongmun.js`: frames for the gate, both water gates, the market, the two roads and the horse yard; it bends the city wall to the known stone, levels the ground, raises the two hills of sand, leads the stream from Namsan through Igansumun, and holds `plan()`. `D.digs` lists the squares where the map of open ground is read again after a stream has moved.
- `jongno/js/heu.js`: solid curve of the outer wall (`segs`, not boxes), trees, people, walkers.
- Tour stops carry `h:1`; place them with `c.hm(frame,a,b,h,ta,tb,ty[,floor])`; frames g gate, o and i water gates, m market, j and u roads, h horse yard, b bastion (a along, b outwards).
- Checks: `check/we.js` (up the wall, round the curved wall, onto the bastion, upstairs, through the arch and the gap, over the stones at Ogansumun; places that must stop you).
- Recorded: gate of five by two bays on two floors, the only great gate with a curved outer wall, about 6 m high, way in on the north side; the present building is of 1869, when ground and base were raised by eight cheok; Ogansumun with five arches and iron bars, long stones for the guards; Igansumun excavated in 2008 with two arches; bastion of 1753; hills of dredged sand with willows; Ihyeon as one of three great markets, known for vegetables; the horse dealers at Majeongyo.
- Guessed: the height, base and painting of the gate in 1800, how its board looked then, the measures of the Ogansumun arches, size of the hills, place of the stone tortoises, every shop, stall, house and yard. Sources were read as search summaries, not in full.

## Gaecheon, the stream and its bridges
- Models `blend/gaecheon.py` (prefix `G_`): `run/mkg.sh kinds...`, `run/ltg.sh kinds...`, then `python3 blend/export.py gae` and `python3 blend/pack.py gae`. Bridges: local x along the stream, z across, y=0 at the top of the bank; the light solver puts the ground plane on the bed (`WET`, `LIFT` in `blend/light.py`). Pictures and shop boards: `blend/art9.py` (draws into free room of `h_art.jpg`; run it on a sheet without them).
- `jongno/js/gaechon.js`: frames of the seven bridges, `mid(x)` and `bank(x,side,back)` for places along the stream, mouths of the smaller streams, the trodden way on both banks (also in `D.W.roads`), log bridges over the mouths, `plan()`. The channel is given the width of each abutment near the bridges. `HUT` widens the sand for a shelter.
- `jongno/js/land.js`: bed of the main stream (`BED`, `tint`): shallow water in the middle, sand along the walls. `ground()` uses the same profile.
- `jongno/js/gae.js`: willows, people, washers (`washer` in folk, its own squatting movement), walkers. Tour stops carry `b:1`; `c.st(bridge,a,b,h,ta,tb,ty[,floor])` and `c.bk(x,side,back,h,...)`.
- All bridges of the map were lengthwise in their streams until this change; the yaw `r` in `world.json` is now that of the span.
- Checks: `check/wb.js` (over every bridge, all steps, both banks, railings that must stop you).
- Recorded: Gwangtonggyo and Supyogyo with their measures, pillars and dredging years; the queen's stones; the gauge; 1760 and 1773; names and order of the bridges; pictures sold on Gwangtonggyo; the storyteller going from bridge to bridge. No stone railing on Supyogyo before the 1890s.
- Guessed: lengths of the other bridges, steps, washing places, shelters, shops, log footbridges. Sources were read as search summaries, not in full.

## Seonggyungwan, the academy
- Models `blend/seonggyun.py` (prefix `S_`): `run/mks.sh kinds...`, `run/lts.sh kinds...`, then `python3 blend/export.py sgk` and `python3 blend/pack.py sgk`. Boards and the texts of the stele and the White Deer rules: `blend/art10.py` (draws into free room of `h_art.jpg`). People: `student`, `studentw` (walking), `reader` in `blend/hspec.py` and `blend/hfin.py`.
- Open halls of the older areas have a black gable on the inside, because the corners of that one large face lie inside other timber and take no light. Here `gable_` in `seonggyun.py` lays a finely divided inner face in front of it. Use it for new areas.
- `jongno/js/academy.js`: frame `G` (origin = middle of the shrine hall, a east, b south, turned by the surveyed axis), levels `L`, both arms of the Bansu stream (`WS`, `ES`; pushed into the plan's streams with `nat:1`), bridges, lanes, levelled ground, `taken()` for the plain houses in the way, `plan()` with every position.
- `jongno/js/sgk.js`: ground pieces, trees, people, rounds. The two ginkgos are the large tree models, scaled up. Ground pieces must not carry stored ground light (`S.gk=''`), or they darken the earth in their middle. Tour stops carry `a:1`; `c.ac(a,b,h,ta,tb,ty[,floor])`.
- Checks: `check/wa.js` (every gate, hall, stair and lane; walls that must stop you).
- Recorded: bays, dates and names of the halls; stele of 1742 and its text; ginkgos; drum, roll and points; Banchon and its butchers; Bicheondang of 1664. Position of the two halls, side halls, dormitories: survey.
- Guessed: levels, eastern court (sources disagree), stream course, small bridges, furniture, roof over the stele, the students' robes. Sources were read as search summaries, not in full.

## Gyeonghuigung, the western palace
- Models `blend/gyeonghui.py` (prefix `W_`): `run/mkh.sh kinds...`, `run/lth.sh kinds...`, then `python3 blend/export.py ghg` and `python3 blend/pack.py ghg` (2 minutes). Boards: `blend/art11.py`. `trj`, `ybj`, `sml`, `ybr` and `mun` are used for several buildings; their name boards are separate small parts (`b_..`), given in the seventh argument of `a()` in `plan()`.
- `dapo(..., only=True)` in `pkit.py` puts bracket sets on the columns only (jusimpo). The inner bracket sets go through the wall; `export.py` takes their light from the middle of their vertices for this area, otherwise they glow inside dark halls. Older areas still have this, hidden in the row of sets.
- `jongno/js/westpal.js`: frame `G` (origin = middle of the throne hall, a east, b south) and `M` (origin = main gate, first axis east), levels `L`, stream `WS`, lanes, yards `YARD`, offices `OFF`, the ring of the outer wall, `plan()`. Everything of the plain city inside the outer wall is hidden (`gone()` in ghg.js, wall group 7 in city.js); the outer wall itself is the plain city's. Walls are stored in 256 m cells (`o.dam`), so never hide them by their centre in `gone()`: that removed most of the ring once.
- Platforms between .55 and .66 m high can be walked into from the side (step height .55, side stop from .66 in city.js). Keep terraces below .55 or above .66 m over the ground.
- Tour stops carry `z:1`; `c.gh(a,b,h,ta,tb,ty[,floor])`. Checks: `check/wh.js`.
- Recorded: bays and form of throne hall and council hall; gate with hipped roof, facing east; bridge of 1619; names and neighbours of the halls; rock and spring; dates. Survey or excavation: throne hall, council hall, portrait hall, rock, bridge, first site of the gate. Guessed: most positions to some tens of metres, levels, galleries, offices, stream above the bridge, furniture. Sources were read as search summaries, not in full.

## Jungchon, the middle quarter
- Models `blend/jungchon.py` (prefix `K_`): `run/mkk.sh kinds...`, `run/ltk.sh [kinds...]`, then `python3 blend/export.py jun` and `python3 blend/pack.py jun`. Pictures and lettering: `blend/art15.py` (draws into free room of `h_art.jpg`; run it only once).
- `jongno/js/jungchon.js`: seven plots with their own frames `F` (u State Tribunal, j prison, h People's Clinic, d Bureau of Painting, g Music Institute, w Wongaksa pagoda, i interpreter's house), `plan()` with every position, `oldJw(x,z)` = old compound walls that disappear (they carry `lq` 10 in `city.js`). `gw` closes a range where it meets its gate.
- `jongno/js/jun.js`: ground pieces, trees, people. Tour stops carry `q:1`; `c.ju(plot,a,b,h,ta,tb,ty[,floor])` in the frame of a plot, `c.js(kind,i,a,b,h,ta,tb,ty)` in the frame of a building.
- People: warder, runner, councillor, held, accused, uinyeo in `jongno/data/jfolk.png` (`blend/folk.py` mode `jun`), loaded with the district.
- The tribunal's pond is one of the 24 openings in `js/garden.js`; the stables' pond is another. Past 24 the limit in js/land.js and js/garden.js has to grow.
- Checks: `check/wq.js` (gates, halls, yards, cells' yard, shops; walls, pond, pagoda and drum that must stop you).
- Recorded: the tribunal after the albums of its officers (three gates on one line, Hodugak, cells on three sides, shrine, pond); the prison's round wall, number of bays, plank floors and low locks; the top three storeys of the pagoda on the ground beside it. Guessed: the inner arrangement of the prison, the plans of the clinic, the painters' bureau and the Music Institute (whose plot is far smaller here than the recorded 10,000 pyeong), the interpreter's house, all people. Sources: section "Jungchon" in `js/text.js`.

## The eastern quarter
- Models `blend/dongbu.py` (prefix `L_`): `run/mkq.sh kinds...`, `run/ltq.sh [kinds...]` (list `L` = light directions: a south, b east, c north, d west), then `python3 blend/export.py don` and `python3 blend/pack.py don`. Pictures and name boards: `blend/art17.py` (draws into free room of `h_art.jpg`; run it once only).
- `jongno/js/dongbu.js`: plots with their own frames `F` (g Gyeongmogung, h Hamchunwon, y Jangyongyeong, e Eoyeongcheong, p Left Police Bureau, u Eouigung), their outlines `PLOT` (polygons, the camp is not a rectangle), `plan()` with every position. `run()` lays a wall between any two points, `line()` a row of ranges at any angle. Old walls that go are group `lq` 12.
- The main road to Hyehwamun was moved (`OLD`, `NEW`): it ran through the shrine. Houses within 20 m of either line change places in `dongbu()`; goods, people and walkers of the streets do the same in `unreal/moved.py`, which reads the lines from dongbu.js. After a change of the lines: `python3 blend/street_web.py pack && python3 blend/pack.py str`. The old line is kept as a lane, so that the lanes beside it still lead somewhere.
- The palace stream leaves its old bed at (1313,-325) and joins it again at (1382,20) (`BED`); the bridge of Jongno went with it. The height of its stones is also in `DECK` in unreal/moved.py.
- `D.open(x,z)`: no planted tree of the first version stands on the new road, a lane or the stream.
- `jongno/js/don.js`: the class, ground patches, trees, people. Ponds are `P10` in js/garden.js. Tour stops carry `r:1`; `c.ea(plot,a,b,h,ta,tb,ty)`.
- Check: `check/wx.js`.

## The south-east
- Models `blend/dongnam.py` (prefix `I_`, builds on dongbu.py): `run/mkr.sh kinds...`, `run/ltr.sh [kinds...]`, then `python3 blend/export.py dna` and `python3 blend/pack.py dna`. Name boards: `blend/art18.py` (run once only).
- `jongno/js/dongnam.js`: plots `h` office of Hullyeonwon, `q` its open ground (no wall, houses cleared), `d` Hadogam, `n` Yeomchocheong, `s` Namsoyeong, `m` its powder magazine, `k` the East School. All ground plans are guessed. Old walls that go are group `lq` 13. `lift(x,z)`: goods, people and walkers of the streets near a plot stand on the levelled ground, not at their stored height.
- `D.turf` covers the training ground with short grass, except the shooting line, the riders' track and the fields.
- `jongno/js/dna.js`: the class, trees, people; `herd` = horses on the riders' track (drawn by js/str.js, as for the royal stables). Tour stops carry `i:1`; `c.se(plot,a,b,h,ta,tb,ty)`.
- Check: `check/wse.js`.
- Unreal: `unreal/city.js now` hands over streams, roads and plots as they are after all areas have changed them, `splat1` and `splat2` the painted ground; `unreal/land.py` uses these, not the first map in `world.json`. In `gard.npy` 4 means trodden grass (`onGrass`). New ground levels need a new `unreal/lift.npz`, see `unreal/README.md`.

## Namchon and Namsan
- Models `blend/namchon.py` (prefix `Na_`, two letters: `blend/export.py` and later the Unreal scripts must allow for that): `run/mky.sh kinds...`, `run/lty.sh [kinds...]`, then `python3 blend/export.py nac` and `python3 blend/pack.py nac`. Walls, ranges, gates and halls are borrowed from the east and south-east (`BOR` in export.py: model and the directions in which it is lit). Name boards and pictures: `blend/art19.py` (run once only). It made `h_art.jpg` 200 rows higher, so the factor for art coordinates is now .32375 in `js/jong.js` and `blend/bake.py`; `unreal/export.py` still cuts the picture at row 3010. For an Unreal package the new rows (v above 2.905) need a layer of their own.
- `jongno/js/namchon.js`: plots `y` Yeonghuijeon, `j` Jeogyeonggung, `c` Nambyeolyeong with its stream (`brook(b)`), `n` and `s` the stores, `w` the magazine, `a` South School, `d` garden of Jeong Yak-yong, `o` Heosaeng, `g` mountain shrine, `k` wrestling ground. All ground plans are guessed. Old walls that go are group `lq` 14. Houses of the first map above 104 m on Namsan are taken away and pine wood is painted there (`wood`); one hut stays near the beacons.
- `jongno/js/nac.js`: the class, ground patches, trees, people. Tour stops carry `f:1`; `c.na(plot,a,b,h,ta,tb,ty)`.
- Check: `check/wna.js`. For the lighter copy start the page server with `HANYANG_PAGE=<folder of the copy> node check/keep.cjs`.
- Not from 1800, so left out: the pavilion Noinjeong. The shrine on Namsan stands inside the wall near the beacons, on the nearest level ground.

## The western quarter
- Models `blend/seobu.py` (prefix `Se_`): `run/mkz.sh kinds...`, `run/ltz.sh [kinds...]`, then `python3 blend/export.py seo` and `python3 blend/pack.py seo`. Name boards and pictures: `blend/art20.py` (run once only).
- `jongno/js/seobu.js`: plots with their own frames `F`: `m` Myeongnyegung, `n` Nambyeolgung, `g` Gungisi, `t` Taepyeonggwan, `s` Seonhyecheong, `i` Sayeogwon, `h` new camp of the Training Command, `w` West School, `u` Right Police Bureau, `o` Bongsangsi. Old walls that go are group `lq` 15. For Nambyeolgung the zones, the gates and the numbers of bays are recorded (1819); all other ground plans are guessed.
- `jongno/js/seo.js`: the class, ground patches, trees, people. Tour stops carry `t:1`; `c.we(plot,a,b,h,ta,tb,ty)`.
- Check: `check/wwe.js`.

## The northern sites
- Models `blend/bukbu.py` (prefix `Nb_`): `run/mkaa.sh kinds...`, `run/ltaa.sh [kinds...]`, then `python3 blend/export.py nob` and `python3 blend/pack.py nob`. Name boards: `blend/art21.py` (run once only).
- `jongno/js/bukbu.js`: plots with their own frames `F`: `d` Daebodan with `e` its house of fasting, `q` the kitchens on the western slope and `c` the guards' room, `y` Yuksanggung, `s` Seonhuigung, `j` Naejasi, `n` Naesusa, `g` Sujingung, `b` Banchon, `v` Samcheong-dong. `LV` holds the heights of the terraces. Old walls that go are group `lq` 16. The stream of Daebodan and the open run of the Samcheong stream are made there too.
- `jongno/js/nob.js`: the class, ground patches, trees, people. Tour stops carry `N:1`; `c.no(plot,a,b,h,ta,tb,ty)`.
- Check: `check/wno.js`.
- Terrace walls (`t10`, `t5`, `t2`) are built downwards from their top edge. `LIFT` in blend/light.py raises them for the light, or they come out black.
- The gate `ig` of Gyeongmogung is built for ground that is 1.2 m higher behind it. On level ground place it with `y:-1.2`.
- Recorded: the measures of Daebodan. Guessed: the ground plans of the offices, the courts of both shrines, all houses in Banchon, the rock and the pavilion of Samcheong-dong. The list is in the About panel.

## The outer shrines
- Models `blend/oegwak.py` (prefix `Oe_`): `run/mkbb.sh kinds...`, `run/ltbb.sh [kinds...]`, then `python3 blend/export.py oes` and `python3 blend/pack.py oes`. Name boards and paintings: `blend/art22.py` (run once only; it made the sheet h_art.jpg 3456 rows high, so the factor for the upper part in js/jong.js and blend/bake.py is 0.299769).
- Statues: `blend/stat.py` dresses bodies in cloth and armour and writes `blend/stat.npz`; `guan`, `zhou`, `wang`, `ping`, `zhao` and `maid` in oegwak.py give them colours, hats and arms.
- The two joined roofs (`tworoofs`) are made of two ordinary roofs cut off at the gutter; `linkr` adds the short roof between the ridges of Dongmyo.
- `jongno/js/oegwak.js`: plots with their own frames `F`: `m` Dongmyo, `s` Nammyo, `n` Seonnongdan with the royal field, `j` Seonjamdan; levels `LV`. Old houses there are in group `lq` 17. `jongno/js/oeg.js`: the class, ground patches, trees, people. Tour stops carry `O:1`; `c.oe(plot,a,b,h,ta,tb,ty)`.
- Check: `check/woe.js`.
- `room()` in js/people.js limits the walkers to what the roads near by can hold; before that all 250 crowded on one path in the fields.
- Simplified or guessed: the right hand of Guan Yu (recorded at his beard) lies on his knee; the house south of the inner gate of Nammyo; the size of the courts, the platforms at the field, all keepers' houses. The altars are laid out as on the day of the rite and the field as at a royal ploughing, although the day of the page is in early summer.

## The river harbours
- Models `blend/gang.py` (prefix `Ga_`): `run/mkcc.sh kinds...`, `run/ltcc.sh [kinds...]`, then `python3 blend/export.py han` and `python3 blend/pack.py han`. `build()` shifts the wood colours, because the wood grain looks far more orange in the page than in Blender: judge them in the page.
- Ground: `tools/geo3.py` writes `jongno/data/bank.png`, five squares of 4 m cells (height, sand, trodden ground) along the bank. `bankAt` in js/core.js blends them into the old ground; `D.shore` in js/hangang.js levels roads and yards there. The surface of the river lies at 1.9 m. It is cut into small pieces, because two very large triangles are drawn at the wrong depth close to the eye.
- `jongno/js/hangang.js`: the plan, with frames `F` (a along the bank, b towards the water): `m` Mapo, `y` Yongsan with `k` its granary, `s` Seogang with `g` Gwangheungchang, `b` Seobinggo with `i` the ice stores, `d` Dumopo; `VILL` the villages. `jongno/js/han.js`: the class, trees, people. Tour stops carry `H:1`; `c.hn(plot,a,b,h,ta,tb,ty)`.
- Check: `check/wha.js`. One can go aboard the ferries and, over the gangway, the grain ship.
- Recorded: length and width of the grain ship, the trades of each harbour, the number of ice stores (eight), where the stores stood in outline. Guessed: every plan on the banks, the place of the granary at Yongsan, the villages, the sizes of all other boats and of the rafts, masts and sails, the ice stores as buildings, the number of boats. Dongbinggo is left out, because the sources disagree about its place.

## The road to the west
- Models `blend/seogyo.py` (prefix `Wr_`): `run/mkdd.sh kinds...`, `run/ltdd.sh kinds...`, then `python3 blend/export.py wro` and `python3 blend/pack.py wro`. Name boards and shop writing: `blend/art23.py` (run once only).
- `jongno/js/seogyo.js`: the plan, with frames `F`: `g` the governor's office, `b` its guest hall, `k` its horse office, `j` the clerks across the road, `p` West Pond and camp (long axis first), `y` Yeongeunmun, `h` Mohwagwan and its ground; `road(s,d)` counts along the great road from the city gate. `fore()` keeps the ground before the main gate free. `jongno/js/wro.js`: the class, trees, people and the governor's procession (`lane()`, walkers with the fixed speed `o.v`). Tour stops carry `R:1`; `c.wr(frame,a,b,h,ta,tb,ty)`.
- The walls and bridges of the first version there are in group `lq` 18 and `br.wro`. The goods of the street version that stood in the way are moved with the road (`shift()` in js/str.js).
- `ALT` in js/folk.js names who stands in for a kind of person without a figure of its own, `STEP` who walks in place of a figure that can only stand. Before that such people were left out or slid along the ground.
- Check: `check/wwr.js`.
- Recorded or drawn: the parts of the office and how they lie to each other (twelve-fold screen of the office), the two shops with writing on their walls, the date and the board of Yeongeunmun, the pond with Cheonyeonjeong. Guessed: all measures of the houses, the order of the shops, the plan of the camp, the archery ground. Simplified: the governor walks, because there is no figure of a rider, and the archers rest beside their bows. Donuimun stands perhaps 50 to 80 m too far to the north-west.

## The valley outside Changuimun
- Models `blend/jaha.py` (prefix `Jh_`): `run/mkee.sh kinds...`, `run/ltee.sh kinds...`, then `python3 blend/export.py jah` and `python3 blend/pack.py jah`. Name boards: `blend/art24.py` (run once only). If a make run stops in the carved letters (`yyd`, `chl`), several processes shared the cache of letter shapes: run those two again alone.
- `rock()` there lays the picture on from the side each face looks to, closes the seam and the two poles, and can cut a flat top or a flat face.
- `jongno/js/jaha.js`: the plan, with frames `F`: `s` Segeomjeong, `r` the awning rock, `y` the carved rock, `t` the hill, `c` the camp, `a` the shooting pavilion, `j` the paper works, `p` the granaries, `w` the fall, `o` the white Buddha. Plot `x` is the shooting range. `BRI` holds the bridges, placed by themselves wherever a lane crosses water; `WASH` the washing places. `jongno/js/jah.js`: the class, trees, orchards, people. Tour stops carry `T:1`; `c.jh(frame,a,b,h,ta,tb,ty)`, frame `m` = plain map coordinates.
- Streams: a stream with `sl` (two numbers per point, how far out the foot of each bank lies) has sloping banks of gravel instead of walls. The upper part of Hongjecheon and the surveyed part are two entries of `W.streams`; `co` names the partner and `pre`/`post` the neighbouring point, so that they join without a gap. Anything that adds points to such a stream must add to `dd` and `sl` too (see js/seong.js).
- The walls of the first version there are in group `lq` 19, the bridges have `br.jah`.
- Jongmyo, Changgyeonggung, the rear garden, Gyeonghuigung, the city wall, Seonggyungwan and Sajikdan now take their common models from com.png and cob.png too.
- Check: `check/wjh.js`.
- Recorded or surviving: the plan of the pavilion (rebuilt in 1977 after a fan painting), the order of the places along the stream on old maps, the two stones, the words on the rock, the figure. Guessed: the plans of camp, paper works and granaries, the shooting pavilion, the bridges, the fall, the new houses and orchards. The place of the white Buddha may be off by some dozen metres. The washing of the Annals' drafts is only told, because none took place between 1781 and 1805.

## The temples outside the walls
- Models `blend/sachal.py` (prefix `Tm_`): `run/mkff.sh kinds...`, `run/ltff.sh kinds...` (each model is lit only for the directions it stands in), then `python3 blend/export.py tem` and `python3 blend/pack.py tem`. Name boards: `blend/art25.py` (run once only). The seated figures are cut from `blend/bud.npz`, made by `blend/bud.py`.
- `seal()` closes the joints between beams inside the walls, `halve()` cuts narrow faces in the middle of a wall: light is stored at the corners of a face, so one that runs from outside to inside shows a bright edge in the room. The older buildings of `pav` in huwon.py still have both faults, faintly.
- A large plaster face needs corners of its own every 30 cm or so; the gable of `bmd` was black with light only at its rim.
- `jongno/js/sacha.js`: the plan, frames `F`: `b` Bongwonsa, `h` Sinheungsa, `c` Cheongnyongsa with the stele, `d` the rock on Dongmangbong, `o` Bomunsa, `m` Mitasa beside it; `u` Mitasa above Dumopo with the small houses `v`, `w`; `l` Cheongnyangsa, `n` the nuns' house beside it. The upper courts of `b`, `h`, `o`, `u`, `l` follow the 4 m grid of the ground; the slope behind each retaining wall lies under paving that belongs to the wall. `keep()` raises the hill without losing its trees.
- `jongno/js/tem.js`: layout, trees, people. Its figures are in `tfolk.png` (`python3 blend/folk.py tem`, `python3 blend/pack.py tfolk`), loaded only with this area. Shoulder robe, shaved head and hats are in `hfin.py`; figures that borrow the movement of another (`sim` in hspec.py) must be finished from the body of that one, not from a body built anew, or the cloth tears.
- Check: `check/wtem.js`. Years and sources: the About panel in `text.js`.
- Cheongnyangsa lies outside the 8 km map, on the sixth square of finer ground (`q` in `tools/geo3.py` and `BANK` in core.js; no river, only the natural slope). Roads and trodden earth there are painted in `D.shore`, the wood on the hill is a list of trees in `tem.js`, and `noPlant` in flora.js asks `D.open` outside the map. The corner of a square must be 1 more than a multiple of 4, so that its points fall on those of the map; `d` was moved by a metre for this. `pad()` used to wrap round the edge of the map and level ground on the far side; it no longer does.
- A disc in `lathe` with two points must be given from the rim to the middle, or it faces down and looks black in the page (previews do not show it).
- Name boards of the two: `blend/art26.py` (run once only). The sheet has room only for boards up to 30 points high now.
- Recorded for Mitasa at Dumopo: the statues of 1707 and 1769, the gildings of 1744 and 1757, its nuns. For Cheongnyangsa: the duty to make bean curd from 1793, the poverty in 1813, the place until 1897. Monks live there in our picture because the map of about 1861 tells the temple and the house of nuns apart; who lived there in 1800 is not recorded.
- Unreal: those who share a path at the two nunneries take the same time for a round (`yards.py`), so nobody walks through another. The woods of `city.py` reach 7 km to the east now. Three patches of ground about 8 km east of the harbours Seogang and Mapo, cut by the old fault in `pad()`, are whole again there too. `ends()` in `touch.py` closes the open ends of the vegetable and herb beds; the web version still has them open.
- Unreal: figures `mon0` `moh0` `mop0` `mor0` `abb0` `mow0` `nov0` `nun0` `nup0` `nuw0` `nus0` in `unreal/life.py`, 9,900 points each so that they fit in the last free rows of the movement sheet.

## Changuigung, the house of King Yeongjo
- Models `blend/changui.py` (prefix `V_`): `run/mkgg.sh kinds...`, `run/ltgg.sh kinds...`, then `python3 blend/export.py cug` and `python3 blend/pack.py cug`. Name boards: `blend/art27.py` (run once only; the sheet `h_art.jpg` is full now, the next board needs a taller sheet).
- `jongno/js/changui.js`: ground, lanes, moved houses, `plan()`. Positions are written in pixels of the old plan drawing (`px(x,y)`), so they can be compared with it directly; frame `F`, turned .09. `green(x,z)` = back gardens with grass, `inPlot`, `onLane`.
- `jongno/js/cug.js`: trees, people, rounds. Tour stops carry `C:1`; `c.cu(x,y,h,tx,ty,th)` takes pixels of the drawing too.
- Houses of the city that stood on the plot are moved to free ground nearby; walls and houses of the far view that go are in group `lq` 20.
- The white pine of Bukchon (`bsp`), its flower terrace and the jar racks are shared now and live in `cob.png`; `B_dol` and `B_rks` moved to `com.png`.
- Check: `check/wcu.js` (gates, courts, halls and the rounds of the walkers; then walls, pond, altar and well).
- Recorded: the plan with its courts, the uses and bays of the buildings, the shrines and the portrait hall. The drawing itself names only a few halls; the others are placed after the study of 2022. Guessed: heights, furniture, goods, trees except the white pine, people. Sources: the About panel in `text.js`.

## The valleys under Inwangsan (Utdae)
- Models `blend/utdae.py` (prefix `Ut_`): `run/mkhh.sh kinds...`, `run/lthh.sh kinds...`, then `python3 blend/export.py utd` and `python3 blend/pack.py utd`. The true turn of each model stands in `run/lthh.sh`; change it there when the turn in `utdae.js` changes. `ta tb tc` are the terrace walls of `bukbu.py` (`t10 t5 t2`) with pale earth behind them.
- `jongno/js/utdae.js`: frames `F` (c Cheongpunggye, s Songseogwon, o Cheonghwigak, i Jang Hon's house, w the gorge, p Pirundae, q Sesimdae), ground, paths, three new streams, bridges, houses moved or added, `plan()`. The upper part of the old straight stream is replaced; the lower part keeps its stone walls. The old street of the map (it lies over the covered stream) is laid anew as `MAIN`.
- A stream may carry `rk`: 1 for every point where bed and sides are bare rock (`land.js`). In the gorge the channel is about 7 m wide and the rocks `sga`/`sgb` stand in it. For Unreal, `gorge()` in `unreal/land.py` lays a surface of its own over bed and sides there (`C_bed39r`), with the picture of the rock running along the slope instead of straight down.
- `jongno/js/utd.js`: trees, apricot groves, people, rounds. Tour stops carry `W:1`; `c.ut(frame,a,b,h,ta,tb,th)`, frame `''` takes places on the map.
- `Jh_rka/rkb/skd`, `V_pnd` and `Nb_tst` are shared now and live in `cob.png`.
- The lighter copy keeps `normal`, `normal_1k` and `albedo` as WebP too (`tools/light_copy.py`, `js/edition.js`).
- Check: `check/wut.js` (all paths, gates, pavilions, the stone bridge; then ponds, walls, cliffs).
- Recorded: what stood in Cheongpunggye and what beside what (account of 1766); the poets' club and its picture of 1791; the size of the gorge and its bridge. Guessed: distances and heights, the household yard, the spots of Songseogwon, Cheonghwigak and Jang Hon's house, the course of the Ongnyudong stream, people. Sources: the About panel in `text.js`.

## Noryang and the bridge of boats
- Models `blend/noryang.py` (prefix `No_`): `run/mkii.sh kinds...`, `run/ltii.sh kinds...`, then `python3 blend/export.py nor` and `python3 blend/pack.py nor`. The true turn of each model stands in `run/ltii.sh`. The hulls are those of `gang.py` with `edge=True` (boards over the corners).
- `jongno/js/noryang.js`: frames `F` (b bridge, from the south bank northward; p palace; t graves and Minjeolseowon; s Sachungseowon), `BR` (36 shares of 9.36 m, slope to the middle, height of the deck), levels `LV`, ground, roads, village, `plan()`. `jongno/js/nor.js`: trees, people, rounds. Tour stops carry `Y:1`; `c.ny(frame,a,b,h,ta,tb,th,top)`, `top` 1 stands on the deck and not under it.
- The ground of a terrace changes level 1.1 m behind the face of its wall: the mesh of the ground is coarser than the step, and the walls `ta tb tc` have a top 4.6 m deep that covers the slope. The walls run on behind the stairs. Lengths of such walls are sums of 10, 5 and 2.5 m.
- The fine ground of the banks has three more squares, `n o t` (`tools/geo3.py`, `BANK` in `core.js`); where squares overlap, each is blended over the one before it, in the page and on the graphics card alike. So does `unreal/land.py`. Squares that belong together fade into the old ground only towards the rim of all of them taken together (`inn()` in `tools/geo3.py`, `rim()` and `outer()` in `unreal/land.py`): with the rim of the single square, a bar of the old ground stays in the middle of every joint. It once dammed the Jungnang stream with a hill 12 m high.
- `blend/light.py`, `LIFT`: models built downward from their top need an entry, otherwise they are lit as if buried and turn black. `Nb_t10`, `Nb_tst`, `Ut_ta/tb/tc` had none and were lit again, which also brightens the terraces of the northern sites and under Inwangsan.
- Check: `check/wny.js` (roads, the whole bridge both ways, tents, palace up to the hall, sheds, graves, both academies; then rails, terraces, walls).
- Recorded: number and order of the boats, width, parts, turf, gates and landings of the bridge (king's text of 1790, rules of 1793); crews, flags, tents and banks as on the painting of 1795; numbers of rooms of the palace; the four stones; the years of the academies. Guessed: that the bridge stands at all in early summer 1800 (it was put up for the journeys only, last early in 1800), plans of palace and academies, the spot of Sachungseowon, sheds, village, people. Sources: the About panel in `text.js`.

## The east road, Salgoji and Ttukseom
- Models `blend/salgoji.py` (prefix `Sg_`): `run/mkjj.sh kinds...`, `run/ltjj.sh [kinds...]`, then `python3 blend/export.py sal` and `python3 blend/pack.py sal`. Bridge parts have y=0 at the top of the deck: `sga` four bays, `sgb` three bays, `sge` the abutment. Both bridges are made of them: Salgoji 22 bays of 76/22 m, Yeongdogyo nine.
- `jongno/js/salgoji.js`: frames `F` (b bridge, y Yeongdogyo, f vegetable plots, m altars, n tavern, g gate of the pasture, h pavilion, u shore of Ttukseom), roads (`HILL` and `PAST` carry the height of the graded road), `WALL`, `HORSE`, villages (each new house gets a level yard, otherwise its footing hangs free on a slope), `plan()`. `jongno/js/sal.js`: trees, people, rounds. Tour stops carry `S:1`; `c.sl(frame,a,b,h,ta,tb,th,top)`.
- Seven more squares of fine ground, `g h i j k u v` (`tools/geo3.py`, `BANK` in `core.js`), carry the lower city stream and the Jungnang stream down to the Han. The surveyed line of the Jungnang stream in the fine map (stream `중랑천`) is moved out of sight and its channel filled. Sixteen squares make a texture 8192 high; that is the limit of many graphics cards, so further ones need another arrangement. Above (5650,340) the lower city stream begins on the coarse ground, and its first 170 m are dry.
- Plants stay out of water deeper than about 12 cm in all squares (`D.open` in salgoji.js, `wet()` in land.js).
- Check: `check/wsa.js`.
- Recorded: place, length, width, rows and pillars of the bridge; pasture with walls, gates, villages and willows (map of 1789 to 1802); year, square plan, size and roof of Hwayangjeong, and the old zelkova; size and steps of the altars; timber, rafts, tax office and ferry at Ttukseom; Yeongdogyo of stone; crops of Wangsimni. Guessed: bends of the streams, roads, line of the wall, gate, places of the altars, size of Yeongdogyo, height and inside of the pavilion, tavern, villages, the yards and office at Ttukseom, number of horses, people.

## The south road, from Cheongpa to the tile works
- Models `blend/namgyo.py` (prefix `Sr_`): `run/mknm.sh kinds...`, `run/ltnm.sh [kinds...]`, then `python3 blend/export.py sro` and `python3 blend/pack.py sro`. Halls, sheds and carts come from the older areas; the list is at the end of `jongno/js/namgyo.js`, and twenty of them are now in the common files.
- `jongno/js/namgyo.js`: frames `F` (t tomb of the crown prince, u his mother's, c post station, i lodge, j Jeonsaengseo, n Namdan, w tile works, b Baedari), `PLOT`, `LANE`, `BRI`, `VILL`, `plan()`. The old straight Manchocheon below z 2050 and its bank are taken away and the ground there is filled in again between the two sides; a new bed winds down to the Han, and `low()` lowers the valley beside it. `jongno/js/sro.js`: trees, people, rounds. Tour stops carry `G:1`; `c.sr(frame,a,b,h,ta,tb,th)`. Generic bridges that carry `sro` are left out (`gone()`).
- The fine map ends at z 3541. South of it lie three more squares of fine ground, `A B C` in `core.js`. They hold no measured heights: `fillBank()` computes them from the coarse ground when the page starts (`MEAS` = number of squares with their own data). The bank textures now have columns of 16 squares (`BC`, `bk()` in land.js), which leaves the height at 8192. Pure magenta in `D.shore` means: no ground here (channel).
- `low()` opens the valley bit by bit between z 2050 and 2290. It used to begin at once, which left a step five metres high across the road. `unreal/gather.py` takes the twelve computed squares (`A`–`C`, `D`–`G` of the upper and `H`–`L` of the lower river) from the page as it does the measured ones; `unreal/land.py` paints nothing where the picture of the shore is magenta.
- Things that lie on a slope (`lie()`: nets, ladders, firewood, stone ways) tilt both ways. `unreal/city.js` hands over both tilts, the second as the last number of each place in `sites.json`. When a stream is made shorter, delete its old `C_bed*` and `C_water*` in the work folder: `unreal/city.py` places every piece it finds.
- The cliffs `cla` and `clb` are open shells without a back. `shut()` in `unreal/touch.py` closes them for Unreal; in the page their upper edge must not stand above the ground behind it.
- `settle()` in `unreal/city.py` lifts everyone onto the floor, deck or terrace they stand on. Only paved terraces (`C_p_*`) may be up to 2.6 m high, everything else 1.7 m: more is an awning or the eaves, and people ended up on top of them.
- `reb.list` in `rebuilt.js` must name every new area, otherwise it never loads by itself.
- Check: `check/wsr.js`. The older tests `wa wg wh wn wy` need their area loaded first (`await hy.fetchArea(hy.sgk)` and so on), otherwise they walk through the simple stand-ins.
- Recorded: that these places stood here; which tomb lay beside which and its stones, hall, stele house and red gate; measures of the altar Namdan; rank of the station; animals kept by Jeonsaengseo; that the king's processions crossed at Baedari. Uncertain: exact spots, known only from wards, a park and the stones in the Yongsan base. Guessed: course of the stream and roads, all yards, walls, houses and distances in them, form of the wooden bridge, pens, kilns, words on the boundary stone, people.

## The upper river, from Hangangjin to Apgujeong
- Models `blend/upriver.py` (prefix `Hk_`): `run/mkup.sh kinds...`, `run/ltup.sh [kinds...]`, then `python3 blend/export.py upr` and `python3 blend/pack.py upr`. Boats, taverns, sheds and walls come from the older areas; the list is in `BOR` (`blend/export.py`) and in `OF` (`jongno/js/hangangjin.js`).
- `jongno/js/hangangjin.js`: frames `F` (h landing, g garrison, j Jecheonjeong, t Cheoniljeong, s Sapyeong on the south side, p Apgujeong, q the lower house; letter m = plain map places), `PLOT`, `LANE`, `VILL`, `plan()`. Four more computed squares `D E F G` in `core.js`. `hangangjin()` runs after `namgyo()`, which fills the computed squares; do not call `fillBank()` again, it would undo the shaping of both.
- The bank as it was before land was filled in about 1970 is a guess: `south()` brings the water to the foot of Apgujeong, `north()` cuts the landing, `hill()` is the hill with a steep face, `isle()` Jeojado. The rocks are two models (`cla`, `clb`) which overlap in front of that face; move them together with the line `t` in `hill()`.
- `jongno/js/upr.js`: trees and people. Tour stops carry `U:1`; `c.up(frame,a,b,h,ta,tb,th[,1])`.
- `clear(/regex/)`: an expression that matches the empty name hides every nameless bridge in the city as soon as the area loads (`han.js` did). Use `/(?!)/` for none.
- Check: `check/wup.js`.
- Recorded: the ferry, its garrison and its boats (fifteen under King Yeongjo, five moved to Seobinggo); Jecheonjeong and the fire of 1624; the owners of Cheoniljeong and its form in the 19th century; Apgujeong, its builder and name; the paintings by Jeong Seon and Kim Seok-sin; paper mulberries on Jeojado. Uncertain: what stood at Jecheonjeong in 1800 and where exactly; where Jeojado lay. Guessed: the banks, all measures, yards, gates, the guards' shed, Sapyeong, villages, trees, people.

## The lower river, Yanghwajin to Seonyubong
- Models `blend/lowriver.py` (prefix `Lw_`): `run/mkyh.sh kinds...`, `run/ltyh.sh [kinds...]`, then `python3 blend/export.py lwr` and `python3 blend/pack.py lwr`. Ten kinds of boats, ice stores, sheds, rocks and the villa gate come from the harbours and the upper river.
- After `python3 blend/common.py` with new shared models export and pack **both** `com` and `cob`, and the districts the models came from. If one is left out the new district stays empty ("reading 'geo'" in the console).
- `jongno/js/yanghwa.js`: frames `F` (h landing, g garrison, c ice stores, j Jamdubong, v villa, m Mangwonjeong, p Seonyubong, u Samyujeong, s south landing). Five computed squares `H`–`L` in `core.js`.
- Seonyubong is one model (`pek`) over ground of the same form. `peak(a,b)` stands in `yanghwa.js` and in `lowriver.py` and must be the same in both. The ground lies 1.7 m deeper than the stone so that it does not show through; `rockTop()` gives the walking height (used in `City.ground`). The mesh must face upward: `facing ok` only compares triangles with normals, it does not notice a surface that is inside out (then the baked light is black).
- `crag(...,big_=)` in `upriver.py` makes larger, calmer blocks with smaller plates on them, dark joints and lichen; `flat=` leaves a smooth place for letters.
- `jongno/js/lwr.js`: trees and people. Tour stops carry `V:1`; `c.yh(frame,a,b,h,ta,tb,th[,1])`.
- Check: `check/wlw.js`.
- Recorded: the ferry and the road to Ganghwa, the garrison of 1754 with a hundred soldiers and ten boats, the ice of 1789; Jamdubong and its names; Mangwonjeong, its two names and its visitors; three pictures by Jeong Seon; the letters on Seonyubong, the fishing families, the small arm of the river, Samyujeong. Uncertain: who wrote the letters; whether Samyujeong and the villa still stood in 1800; the exact place of Mangwonjeong. Guessed: the banks, the form of the rocks, all plans and measures, the place and number of the ice stores, villages, trees, people.

## The north-east, Bukjeokdong, Jeongneung and Uireung
- Models `blend/northeast.py` (prefix `Ne_`): `run/mkne.sh kinds...`, `run/ltne.sh [kinds...]` (`ltne.sh borrowed` bakes the turns that models of other districts need here), then `python3 blend/export.py nea` and `python3 blend/pack.py nea`.
- `mound()` in `namgyo.py` makes the grass mounds of all tombs (`Sr_tma`, `Sr_tmb`, `Ne_tmk`, `Ne_tmq`). Its surface was inside out until this district, so the shaded side was black. A model can pass `facing ok 1.000` and still be inside out: look at the baked sky light (`.L.npy`) of surfaces that should see the sky, near 0 means inside out.
- `pfr` is the fruit of one peach tree. Its places are read from the leaves of flora tree 6, so it must stand on a tree of that kind with the same turn (`PEACH` in `northeast.js`, used by `nea.js`).
- `jongno/js/northeast.js`: frames `F` (n Bukdun, b bleaching field, j bean sheds, r rocks, t Jeongneung, k its keepers, g Bongguksa, u Uireung, v its keepers). One more computed square, `M`, in `core.js`. `VAL` clears the later town out of the valley. Bridges take the height of the higher bank at either end, because lanes cross the streams at a slant.
- `jongno/js/nea.js`: trees and people. `hill()` plants the woods round the tombs, because square `M` lies outside the fine forest map. `SEE` keeps trees out of the tour views. Tour stops carry `X:1`; `c.nu(frame,a,b,h,ta,tb,th)`.
- Check: `check/wne.js`.
- Recorded: the names of the valley, the army post of 1765, bleaching (1767) and bean blocks (1768) as the villagers' work, peaches, clear stream and flat rocks; Jeongneung moved in 1409, restored in 1669, its stone of 1770 and its stone figures; the two mounds of Uireung of 1724 and 1730, the railings, the hall of eight bays, the bent way and the brook. Uncertain: whether the way at Jeongneung bent already in 1800; where the keepers' houses stood; the name and form of Bongguksa before the fire of 1882; the exact words on the stone of Uireung. Guessed: the plan of the army post, the sheds and boiling house, upper stream and brooks, lanes, bridges, houses, orchards, people.
- Unreal does not have this district yet: `unreal/land.py` must learn square `M` (the thirteenth computed one) before the next package.

## The offices inside Changdeokgung, the dowagers, the old Crown Prince's court
- Models `blend/naegak.py` (prefix `Cg_`): `run/mkkk.sh kinds...`, `run/ltkk.sh [kinds...]`, then `python3 blend/export.py cgk` and `python3 blend/pack.py cgk`. Name boards `b..` hang on the gates `gto` as children (`f:[...]`) and are lit for the direction of their gate.
- `jongno/js/naegak.js`: everything in metres east and south of the throne hall (frame `F.g`; `F.s` is the ruin of Simindang, in the axis of Changgyeonggung). `Y` lists the 24 yards with their height and slope; `ring()` walls a yard and hangs its gates; `LANE` the ways between; `oldNg()` and the filter on `W.dams` take away the invented halls (전각(추정)) and their walls. `jongno/js/cha.js` leaves its own fillers out where the yards S, P, C lie. `jongno/js/cgk.js`: trees, people, rounds. Tour stops carry `Q:1`; `c.cgk('g',u,v,h,tu,tv,th)`. (`k` is no flag: every stop has a title `k`. `c.cg` belongs to Changgyeonggung.)
- Two ponds more in `jongno/js/garden.js` (`P12`): all 28 openings of the ground shader are now in use.
- Halls of other districts stand in for offices whose look nobody recorded: `O_sgh` Okdang and the censors, `O_bbh` the ministers' hall, `O_jeh` the pharmacy, `Q_jip` Sujeongjeon, `L_dsc` Yangjidang and two consorts' houses, `L_oeh` the kitchen, `U_nca` Bogyeongdang, Yemungwan, Sanguiwon.
- Check: `check/wcg.js` (all lanes, every gate, into the halls, plant house, ruin; then walls, ponds, hedge, jars).
- Recorded: names and order of the offices (palace painting of 1824 to 1830), the move of the library office in 1781, its board, the room on posts over the stream, the fir; nine by four bays of Seonwonjeon and its two portraits about 1800; years and base stones of Gyeongbokjeon; Sujeongjeon as house of Queen Dowager Jeongsun, six by three bays, court closed on all sides, gate Yeonghunmun; years of the fires; plan, direction, pond and gate of Simindang; plant house, springs, straw huts and trained hedges. Guessed: every wall and side range, distances, the site of Sujeongjeon, the wall with Geonyangmun, furnishing, people. Not shown: Jeoseungjeon and Nakseondang (site not known exactly), Jeongjo's rule boards (wording not traced). Sources: the About panel in `text.js`.
- The online copy is at 245.0 of 256 MiB (January 2027), which leaves room for about three to six districts of the recent size.

## Models shared between districts
- Walls, ranges, gates and stores that several districts have in the same form are kept once, in `jongno/data/com.png` and `cob.png`. `blend/common.py` finds them and writes `blend/common.json`; `open()` in js/jong.js joins them again. Bukchon, the market at Sungnyemun, Heunginjimun and the ministries take part too. `common.py` keeps the names it gave before, so that finished districts stay as they are. After a change to such a model run `common.py`, then `export.py` and `pack.py` for com, cob and every district that uses it.
- The walk tests in `check/` need their area loaded first: `await hy.fetchArea(hy.<area>)`. Without that some of them stop with an error and others report false blocks. (wa sgk, wb gae, we heu, wg gbg, wh ghg, wj jmy, wn sun, wy yuk; the others load it themselves.)

## The offices between the palaces
- Models `blend/gwana.py` (prefix `O_`): `run/mkv.sh kinds...`, `run/ltv.sh [kinds...]`, then `python3 blend/export.py gwa` and `python3 blend/pack.py gwa`. Pictures and name boards: `blend/art16.py` (draws into free room of `h_art.jpg`; run it once only).
- `jongno/js/gwana.js`: eight plots with their own frames `F` (s Royal Stables, b Defence Council, g Royal Guards, m Palace Medical Office, c merit subjects, k Central School, n censors, j Royal Clan), `plan()` with every position, `oldGw(x,z)` = old compound walls that go (group `lq` 11; city.js drops the whole wall when its middle lies in a plot), `gwana()` levels the ground and removes the old offices.
- `jongno/js/gwa.js`: the class, ground patches, trees, people. `herd` is the round of led horses in the yard of the stables; `crowd()` in js/str.js draws horse, groom and rope. The ponies are the pony of the streets in five coats (`COAT`, `HERD`, `coats()`); the horses in the stalls belong to the models.
- The pond is `P9` in js/garden.js. The ground shader now takes 24 openings.
- Tour stops carry `x:1`; `c.gw(plot,a,b,h,ta,tb,ty)` = a place in the frame of a plot.
- Check: `check/wv.js` (walks through every gate and hall, and against walls, pond and troughs).
- `laid()` in blend/jungchon.py: the stones that hold a sheet down must not cover its corners, or the whole sheet turns black, because a drawing has light at its corners only.
- Recorded: the plan of the stables after the picture of 1843; the size of Gyeonggeundang and its side halls (rebuilt 1866); Gigonggak with the portraits; duties and staff of all eight; the wine of the censors. Guessed: the plans of the other offices, rooms, furniture, field guns, coats and number of horses, people. Left out: Sujingung, and the pond and pavilion that may belong to the Defence Council.

## Bukchon, the quarter of the great houses
- Models `blend/bukchon.py` (prefix `B_`): `run/mkb.sh kinds...`, `run/ltb.sh kinds...`, then `python3 blend/export.py buk` and `python3 blend/pack.py buk` (1 minute). Pictures and lettering: `blend/art12.py` (draws into free room of `h_art.jpg`; run it only once).
- `jongno/js/bukchon.js`: five plots with their own frames `F` (m princess's mansion, p minister's house, c brick house, o observatory, y cottages; origin, turn), lanes, stream, `plan()` with every position (`pl` = plot), `hP(kind,i)` = place and turn of a building.
- `jongno/js/buk.js`: ground pieces, trees, people, rounds. Tour stops carry `u:1`; `c.bu(plot,a,b,h,ta,tb,ty[,floor])` in the frame of a plot, `c.bs(kind,i,a,b,h,ta,tb,ty)` in the frame of a building.
- Joints between the bricks of `brk` borrow 80 % of the light of the bricks beside them (`export.py`), otherwise they show as black or bright lines.
- Recorded: princess, husband and dates, dig of 2016, house at Namyangju, white pine, platform, brick house of 1796, mass of 1795. Guessed: plan of the mansion, exact spot of the brick house, minister's house, all interiors, all people. Sources were read as search summaries, not in full.

## Sajikdan, the altars of Soil and Grain
- Models `blend/sajik.py` (prefix `J_`): `run/mka.sh kinds...`, `run/lta.sh kinds...`, then `python3 blend/export.py saj` and `python3 blend/pack.py saj`. Name boards: `blend/art13.py` (draws into free room of `h_art.jpg`; run it only once).
- `jongno/js/altar.js`: frame `G` from the walls that stand today (first axis east, second south, origin between the altars), levels `L`, precinct wall `RING`, yards, ways, `plan()` with every position, `sP(kind,i)` = place and turn of a building. `D.turf` marks short grass (flora.js draws small tufts there); `garden()` = 3 means grass without bushes.
- `jongno/js/saj.js`: ground pieces, trees, people, rounds. Tour stops carry `s:1`; `c.sj(a,b,h,ta,tb,ty)` in the frame of the altars, `c.sk(kind,i,a,b,h,ta,tb,ty)` in the frame of a building.
- The coloured earth uses the lime texture, because the brown earth texture swallows blue, black and white.
- Checks: `check/wk.js` (every gate, stair and house; walls that must stop you).
- Recorded: size and steps of the altars, five colours, stone post, red gates with the larger one north, names and sides of the houses (from descriptions of the drawing of 1783), gate of three bays by two, Anhyangcheong of four by two, musicians' hall of four. Guessed: exact spots and shapes of the other houses, precinct wall, way, boards, interiors, spot of the old pine, all people. Disputed: length of the inner wall (22 or 25 paces), place of the tablet house (south-west or north). The gate stands 14 m east of today's place; that distance is unconfirmed. Sources were read as search summaries, not in full.

## City wall, smaller gates, beacons
- Models `blend/doseong.py` (prefix `D_`): `run/mkd.sh kinds...`, `run/ltd.sh kinds...` (all of it about 5 minutes), then `python3 blend/export.py wal` and `python3 blend/pack.py wal`. Boards, painted ceiling and the two builders' marks: `blend/art14.py` (draws into free room of `h_art.jpg`; run it only once).
- The wall is not placed piece by piece: `wta wtb` (1396), `wsa wsb` (1422), `wja wjb` (1704), `wma wmb` (1704 on older courses) are lengths of 5 m, `wpa wpb wph` the battlement. `wallMats()` in jong.js bends each copy between two points of the ring of city.js (attributes `wA wB wN wK`: ends, walk height, ground outside, normals, shade). `Wal.fill()` in wal.js gathers what is in view, close version within 46 m. A gentle slope is followed, a steep one climbed in steps. Light is baked for eight directions (`a` to `h`).
- `jongno/js/seong.js`: frames `GT` of the seven gates (first axis to the right as you face the gate from outside, second outwards), `WG` water gate, `BC` beacons; ground, roads led straight through the arches, the stream at Hongjimun led through its five arches; `masonry()` which stone lies where (changes every 600 feet), `lengths()`, `plan()`; `under()` = in a gate passage.
- `jongno/js/wal.js`: trees, people, rounds on the wall (`walk(x,z,d,q)` = place on the walk, d metres along, q outwards). Tour stops carry `l:1`; `c.wl(gate,a,b,h,ta,tb,ty[,floor])`, `c.wk(x,z,d,q,h,d1,q1,ty)` on the walk, `c.wm(mark,...)`.
- Rows of the old wall get `np=1` while modelled lengths stand in front of them (`backing()` in palace.js): only a dark core and the earth bank are drawn. South Gate and East Gate use the same for their own lengths (`wk` rows).
- Checks: `check/wm.js` (every arch, stair, pavilion, six stretches of the walk; walls that must stop you).
- Recorded: years, three kinds of stone, 97 sections of 600 feet, builders' marks, pavilions of three bays by two, board of 1743 and rooster at Changuimun, phoenix of Hyehwamun, bare arch of Sukjeongmun, measures of Hongjimun and its arches, five beacons in a row. Guessed: which stone lies where, heights, most arch sizes, paintings, lettering, interiors, guard houses, form of the beacons, all people. Watch huts are recorded, but neither number nor places, so there are none. Sources were read as search summaries, not in full.

## Ordinary houses

- Models `blend/minga.py` (prefix `H_`): `run/mko.sh kinds...` (levels 0 near, 1 middle, 2 far), `run/lto.sh kinds...` (light, about 8 minutes for all), `run/exo.sh [hou hma ... hmn]` (export and pack). A change to a model needs all three, because light is stored per vertex.
- Kinds: `h0a h0b` hut (b: the poor scholar), `h1a h1b` thatched house in a clay wall or brush fence, `h2` L-shaped with ox, `h3` L-shaped tiled, `h4` U, `h5` square court, `h6` mansion, `h7 h8 h9` shops with goods `g7. g8. g9.`, `h10` tavern, `h11` market gardener. Parts that follow the slope (walls, jars, latrine, beds) carry layer + 64, or `^` in the name of a copied part.
- Light `blend/minga_light.py`: a house stands in every direction, so sunlight is stored for thirteen places of the sun in the house's own frame (one at 80 degrees, eight at 25, four at 55); `HOU` in jong.js mixes the nearest ones (`uHs` = sun in the city). No direct sun where the stored light sees no sky: this stops sunlight leaking through roofs.
- `hou.png` holds the middle and far level of all kinds, floors, walls and lamps; `hma` ... `hmn` hold the near model of one kind each and load when the first house of that kind comes near.
- `jongno/js/hou.js`: `kindOf(h)`, `seat(h)` (mirror, height of the floor, plane of the yard), `push/end` called by city.js for every visible house, `S` drawing lists, `pool` near models, `HOME` who is at home, `VINE` places for gourds on the thatch. Ranges `rg` = near 17 m (at most 9 houses, 4 on a phone), middle 85 m, small shadows to 300 m. Straw and field stones from afar are drawn in the fragment shader (surfaces 21 and 22, set in `minga_export.py`).
- Tour stops carry `o:1`; `c.ho(kind,x,z,a,b,h,ta,tb,ty)` = a place in the plan of the house of that kind nearest to x, z.
- Checks: `check/homes.js` (walks from the street into every kind of room; a few stops are houses whose front is blocked by a neighbour).
- Recorded: ten kan for commoners (1431), no dressed stone or paint; ondol and oiled paper everywhere by the 18th century; plans in a line, L, open and closed square; mixed tiled and thatched plots in deeds; 108 building sites at Gongpyeong-dong; jar terrace, latrine, pigsty, pots and kitchen shelf after Nagan. Guessed: share of tiled houses, which kind stood where, all measures, furniture, reed mats, servants' rooms, tavern (its usual image is disputed), residents. Sources were read as search summaries, not in full.

## Street life in the page
- `blend/street_web.py models pack pictures` takes the goods and their places from the Unreal version (`unreal/plan.json`, `fairs.json`, `streets.json`; the models must be in the work folder) and writes `jongno/data/str.txt` and the four surfaces `h_str.jpg`, `h_strn.jpg`. Then `python3 blend/pack.py str`. It needs meshoptimizer 0.2.30 and embreex.
- Every model has three levels that share their points. Faces nobody can see are dropped, but the neighbours of visible ones stay, or the reduction would tear holes. `thin()` takes away some of the many small things in a heap and lets the rest grow; `strings()` keeps cords and poles; `aims()` holds the numbers of triangles.
- `jongno/js/str.js` (`hy.reb.str`): drawing lists per model and level in squares of 32 m, animals with eight poses, people. The nearest people are closely modelled (`PLAY` says who plays whom), the rest are the earlier light figures. It belongs to the houses: "Show before" on the houses hides it, and it loads by itself after them.
- What makes room: `gone` (simple stalls of the South and East Gate), `olds` (stalls of the first version), `cut()` (standing people of the rebuilt places), `filled()` (the first crowd keeps away). At a stop of the tour `blocks()` hides tall things that stand in the line of sight; in a market only those the visitor would stand inside.
- The eight further figures are in `sfolk.png`: `python3 blend/folk.py mkt squatwife squatter mother farmer hand granny porter2 watergirl`, then `python3 blend/pack.py sfolk`.
- The avenue of the ministries keeps the people and things the page already had. Shop interiors are the page's own too.
- The three levels of detail of a street model share their points: `part()` in `blend/street_web.py` must number the points of all three, for the farther ones use a few that the nearest does not. (Until January 2027 those few got arbitrary numbers, and twelve kinds of display looked torn from a few steps away.)
- Heaps of round things (`blend/street_web.py`): small fruit, nuts and eggs become parts of balls stretched to their own shape (`balls`), larger ones such as squashes are simplified one by one (`each`), never as one surface with the rest. The mound inside a heap takes the colour of what lies on it (`cores`). `ROUND` is the triangle budget of a model's round things near by.
- Leaves of cabbage and radish and fallen leaves (`leaf()` in `blend/namdae.py`): two sheets over a grid of points with a pale rib, outline from `LK`. `foliage()` in `blend/street_web.py` keeps one sheet per leaf and some points of the same grid (`SHAPE`), so the outline stays; `shown()` drops only leaves nobody can see and gives half-hidden ones the simpler outline. `parted()` reduces mats and boards by themselves, or they vanish under a big heap.

## Two editions
- `jongno/` is the local, full version. `js/edition.js` says `LOCAL=true`; `tools/light_copy.py` writes the lighter copy with `LOCAL=false` and without `tex/sharp/`. Always make the online copy with that script, never by hand.
- `Q.fine` (main.js) = full detail: `tex/sharp/` (16 layers of 2048), 4096 shadow maps, contact shading at full size with more samples, picture up to two pixels per point, `Q.r=1.4` for viewing distances, instance limits doubled in core.js. On by itself for known strong graphics cards; the button stores the choice in `localStorage` (`hanyang-detail`).
- `tools/sharp.py` keeps the look of `h_alb.jpg` / `h_nrm.jpg` and adds only the finest detail, from 2k scans or drawn. Run it again after `blend/tex.py`.
- `check/full.cjs` takes pictures with full detail switched on.

## Memory
- A rebuilt area is held in one of three ways: full, light only (`fine=false`, far models, people and ground light) or not at all. `tend()` in js/main.js decides every 700 ms; `detail()`, `coarse()`, `drop()` are in js/jong.js.
- Distance is measured to the nearest building (`gap`), height included. Close models load within 100 m (they show within 48 m), go after about 6 s beyond 180 m; the light version goes beyond 1700 m from the area (Jongno 700 m) and returns at 1400 m (550 m). A tour keeps the areas of the current and the next two stops.
- Phones keep only what was asked for by the button, and drop it beyond 180 m.
- `a.no` = the visitor chose "Show before"; it survives unloading, and such an area is not loaded by itself.
- A new area needs nothing special, but every mesh it adds outside `site()` must be removed in its own `wipe()` (see js/gbg.js, the distant wall), and its standing people and walkers must carry the area.
- Shared surface pictures, people and city are never unloaded.
- check/mem.cjs script.js runs a script in the page with `mem()` (page memory after collection, graphics card buffers and textures).
