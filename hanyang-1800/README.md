# Hanyang 1800

A walkable 3D reconstruction of Seoul (Hanyang) in the early summer of 1800, the 24th year of King Jeongjo. It runs in a web browser; `unreal/` holds a second, more detailed version for Unreal Engine.

## Run it

You need Python 3 and a recent browser (Chrome, Edge, Firefox or Safari with WebGL 2). A computer with its own graphics card is best.

```bash
python3 serve.py
```

Then open http://localhost:8000. The page does not work if you open `index.html` directly, because browsers block module files on `file://`.

An internet connection is only needed for two Google Fonts.

To get the newest version later, run this in the folder of the repository, then load the page again:

```bash
git pull
```

## Full detail and the lighter copy

This local version is the main one. On a strong graphics card it starts with full detail: surfaces at four times the pixels, finer shadows and contact shading, a sharper picture, and more things shown up close. The button "Full detail on / off" in the bar at the bottom switches it; the page then loads again at the same spot. It needs a graphics card with about 4 GB of its own memory. If the page runs slowly, switch it off.

The lighter copy is meant for an online page and for phones. It has the same city and the same places, without the sharp surfaces. This makes it in `work/light` and says how large it is (it needs the Python package Pillow):

```bash
python3 tools/light_copy.py
```

The sharp surfaces in `jongno/tex/sharp/` are made from larger scans, which `tools/fetch_raw.sh` downloads:

```bash
python3 tools/sharp.py
```

## What is in it

The whole walled city: terrain, streams, roads, walls and gates, monuments and people, and about 30,000 houses. The houses are of fourteen kinds, from a day labourer's hut to a mansion, with taverns and shops among them. Every one stands to the slope of its plot, and you can walk through the gate into the yard, the kitchen and the furnished rooms.

These places are rebuilt in close detail:

- Changdeokgung, main courts
- Changdeokgung, royal living quarters
- The rear garden (Huwon)
- Changgyeonggung
- Jongmyo, the royal ancestral shrine
- The ruins of Gyeongbokgung
- The Jongno crossroads
- The Street of the Six Ministries (Yukjo-geori), eleven offices
- Sungnyemun (the great south gate), the South Pond and the Chilpae market outside it
- Heunginjimun (the great east gate) with its curved outer wall, the water gates Ogansumun and Igansumun, and the Ihyeon market
- Gaecheon (the stream now called Cheonggyecheon) with seven of its stone bridges, Gwangtonggyo and Supyogyo first among them, the water gauge and the picture sellers
- Seonggyungwan, the national academy, with the shrine of Confucius, the lecture hall and its ginkgos, the dormitories, and the Bansu streams
- Gyeonghuigung, the western palace: gates, throne hall, halls of residence, lecture halls, the rock Seoam, garden and offices, empty but kept
- Bukchon, the quarter of the great houses: a princess's mansion with separate courts for men and women, servants' rooms, kitchen and family shrine, a minister's house, Park Ji-won's brick house, cottages and the star-watching platform
- Jungchon, the middle quarter, seven plots: the State Tribunal, the prison with its round wall, the People's Clinic with the women physicians' school, the Bureau of Painting, the Music Institute, an interpreter's house, the ten-storey pagoda of Wongaksa, and druggists' shops beside them
- The offices between the palaces, eight plots: the Royal Stables (Saboksi) with the led horses, stalls, horse doctor and lotus pond, the Office of the Royal Clan (Jongchinbu), the merit subjects (Chunghunbu) with their portraits, the Border Defence Council (Bibyeonsa), the Royal Guards (Geumwiyeong) at drill, the Palace Medical Office (Jeonuigam), the Central School (Junghak) and the Office of the Censors (Saganwon)
- The eastern quarter: Gyeongmogung, the shrine of Crown Prince Sado, with its halls, fasting house and pavilion Mangmyoru, the walled garden Hamchunwon, the camp of the King's Own Guard (Jangyongyeong) with its ponds, stores on two floors and fire carts, the Eoyeongcheong army at drill, the Left Police Bureau, and Eouigung with the pavilion Joyangnu, made ready for a royal wedding
- The camps and works of the south-east: Hullyeonwon with its shooting hall, targets at 120 paces, riders' track and cabbage fields; the camp Hadogam with its drill yard, musket workshops and powder mills; the saltpetre works Yeomchocheong; the South Camp Namsoyeong with its powder magazine; and the East School
- Namchon, the quarter under Namsan: Yeonghuijeon with the portraits of five kings, Jeogyeonggung, the camp Nambyeolyeong with the pavilion Cheonugak over its stream, two grain stores and a powder magazine, the South School, the flower pots of Jeong Yak-yong behind their bamboo rail, the cottage of Heosaeng from Park Ji-won's tale, the wrestling ground of Yejang, and the mountain shrine Guksadang beside the beacons
- The western quarter: Nambyeolgung, the guesthouse of the Chinese envoys, with its reception hall and the two-storey Myeongseolru; the weapons works Gungisi with bow, arrow and casting shops; Myeongnyegung with its two old halls; the ruin of Taepyeonggwan; the tax office Seonhyecheong; the interpreters' office Sayeogwon; a camp of the Training Command at drill; the West School, the Right Police Bureau and the rites kitchen Bongsangsi
- The northern sites: Daebodan, the altar for the Ming emperors, with its terraces, stream and house of fasting; the shrines Yuksanggung and Seonhuigung, for the mothers of King Yeongjo and of Crown Prince Sado; the food office Naejasi with its jars and the house Gwonchogak; the king's private estate Naesusa; Sujingung with fifteen tablets; Banchon, the village of the academy's servants, with a beef shop, lodgings and a school; and the valley Samcheong-dong with its carved rock
- The shrines and altars outside the walls: Dongmyo and Nammyo, the shrines of the Chinese general Guan Yu, with their statues and wall paintings; Seonnongdan with the royal field and a plough with two black oxen; Seonjamdan, the altar of silk, with its mulberries
- The harbours on the Han River: Mapo with its brokers and salted fish, Yongsan with the granary of Gunjagam and the grain ships, Seogang with Gwangheungchang, Seobinggo with its ice stores, and Dumopo with timber rafts and firewood
- The road to the west outside Donuimun: the office of the governor of Gyeonggi with its horse office and guest hall, the governor's procession on the road, the shops, the West Pond with the pavilion Cheonyeonjeong and the camp beside it, the gate Yeongeunmun for the Chinese envoys, and the guesthouse Mohwagwan with its archery ground
- The valley outside Changuimun: Segeomjeong on its boulder in the stream, the awning rock Chail-am, the carved rock Yeonyungdae and the hill Tangchundae; the camp Chongyungcheong with the two old stones of Jangui-sa and a shooting pavilion; the paper works Jojiseo, where every step from bark to finished sheet can be seen; the granaries of Pyeongchang; a fall in the side valley; orchards and villages; and the white Buddha of Okcheonam downstream
- The temples outside the walls: Bongwonsa behind Ansan with its hall for Prince Uiso, Sinheungsa (today Heungcheonsa) behind the north-eastern wall, the nunneries Cheongnyongsa and Bomunsa beyond the East Gate, the stele of 1771 for Queen Jeongsun, the rock on the hill Dongmangbong, the old pagoda of Mitasa at Tapgol, the other Mitasa above the harbour of Dumopo with its gilt Amitabha of 1707, and, beyond the old map, Cheongnyangsa, where the bean curd for a royal tomb was made, with the nuns' house beside it. Monks, novices and nuns have figures of their own
- Changuigung, the house King Yeongjo lived in before he was king, west of Gyeongbokgung: the gate and outer yard, the men's court with Jangbogak and its portrait, Yangseongheon and Ilhanjae, the inner quarters round Hamiljae, kitchens and service courts, and the shrine Uisomyo with the emptied shrine beside it, after the palace's own plan drawing
- The valleys under Inwangsan: the Kim family's garden Cheongpunggye with its straw-roofed pavilion, three ponds and carved cliffs, the apricot hill Sesimdae, the pavilion Cheonghwigak, Jang Hon's house of three rooms, the school and the rock of the Songseogwon poets, the granite gorge Suseongdong with the stone bridge Giringyo, and the cliff Pirundae
- Noryang across the Han: King Jeongjo's bridge of thirty-six boats with its turf road, red rails and three red gates, the temporary palace with the pavilion Yongyangbongjeojeong, the timber sheds of the bridge office, the graves of the six loyal ministers, the academies Minjeolseowon and Sachungseowon, the inn and the ferry
- The east road: Yeongdogyo, the vegetable plots of Wangsimni, the stone bridge at Salgoji of 1483, the altars of the horse spirits, the royal horse pasture with its wall and herds, the pavilion Hwayangjeong, and the timber landing of Ttukseom with rafts, log yards and tax office
- The south road outside Sungnyemun: the post station of Cheongpa, the wooden bridge Baedari over the Manchocheon, the tomb Hyochangmyo of King Jeongjo's son and that of the boy's mother, the travellers' lodge of Itaewon, the office Jeonsaengseo with its cattle, sheep and pigs, the altar Namdan, and the royal tile works Waseo with clay pits, moulding sheds and kilns
- The upper Han River: the chief ferry Hangangdo with its state boats, guards and garrison Hangangjin, the villa Cheoniljeong on tall stone posts, the bare terrace of the royal pavilion Jecheonjeong, the landing Sapyeong on the south bank, the pavilion Apgujeong on its cliff as Jeong Seon painted it, and the island Jeojado
- The lower Han River: the ferry Yanghwajin on the road to Ganghwa with its garrison, patrol boats and ice stores, the cliff Jamdubong (today Jeoldusan) with a villa among willows, Prince Hyoryeong’s pavilion Mangwonjeong, and Seonyubong, the rocky peak that Jeong Seon painted and that was quarried away in the 20th century, with its letters, fishing village and the pavilion Samyujeong
- The north-east outside Hyehwamun: Bukjeokdong with the army post Bukdun, the bleaching fields, the sheds where the villagers made bean blocks for the palace, the flat rocks in the stream and the peach orchards; Jeongneung, the tomb of the founder’s queen Sindeok, with the temple Bongguksa; and Uireung, where King Gyeongjong and his queen lie one above the other
- The Mapo road and the river islands: Uisomyo, the tomb of King Jeongjo’s elder brother, with the stone King Yeongjo wrote; the western infirmary at Ahyeon with its sick huts; Seonhuimyo, the tomb of Lady Yi, on today’s campus of Yonsei; the mulberry fields of Yeonhui; the long jar kilns of Ongmak and a soju distillery of Gongdeok; Bamseom with its boat builders and the shrine on the rock; Yeouido with the sheep and goats kept for the state sacrifices
- The road to Nowon and the Jungnang stream: the state inn Bojewon with its pavilion, the T-shaped kitchen for the hungry and the herb sellers; washing and vegetables at the Anam stream; the cold spring of Yongdu and the altar of the blue clay dragon; Wonbin-myo, the tomb of Lady Hong, as King Jeongjo left it after 1786; the temple Yeongdosa, today Gaeunsa; Hoemyo, the grave of the deposed Queen Yun, with the temple Yeonhwasa; the empty first grave of Crown Prince Sado; the brushwood bridge and the inns of Jungnangpo, where funerals rested at the border of the land without graves; the village shrine of Jeonnong and the eastern infirmary
- The offices inside Changdeokgung: the royal library's office with its room on posts over the stream, Okdang, the Royal Pharmacy, the Royal Secretariat, the ministers' hall, kitchens, clothing office and palace chairs; the portrait hall Seonwonjeon; the dowagers' houses Gyeongbokjeon and Sujeongjeon, the consorts' houses and the jar terrace; the king's plant house and orchard; and the ruin of Simindang in the old Crown Prince's court
- Sajikdan, the altars of Soil and Grain: two square altars with earth of five colours inside two walls with red-arrow gates, the house of the tablets, the hall of incense, the kitchen of the offerings, the mortar house, the musicians' hall and the old pine
- The city wall, 16 km round, in the three kinds of masonry of 1396, 1422 and 1704, with the gates Donuimun, Souimun, Changuimun, Sukjeongmun, Hyehwamun and Gwanghuimun, Hongjimun with its five arches over the stream, and the five beacons on Namsan
- Street life in the whole city: shops with goods heaped before them, booths, food stalls, the markets Chilpae and Ihyeon, household things and litter in the lanes, and some 33,000 people and animals who stand or walk there. The same places as in the Unreal version

"Show before" in the page switches a rebuilt place, or the houses, back to the earlier version.

## How sure is it?

Many things here are documented, and many are guesses. The About panel in the page, and `jongno/js/text.js`, say which is which for each place. Please read them before using this as a source.

## Folders

| Folder | Contents |
| --- | --- |
| `jongno/` | The finished page: code, data and textures |
| `blend/` | Python code that builds the detailed models, their light and the detailed people |
| `tools/` | Python code for terrain, streets, houses, textures, plants and street people |
| `run/` | Scripts that build many models at once |
| `check/` | Browser checks (Node and Playwright) |
| `unreal/` | The version for Unreal Engine 5.9: scripts, placement of the whole city, people and markets. See `unreal/README.md` |
| `raw/` | Source data: terrain, map extracts, MakeHuman and ez-tree files |
| `NOTES.md` | Working notes on the pipeline and past decisions |

## Rebuild a place

```bash
pip install -r requirements.txt
```

```bash
tools/fetch_raw.sh
```

Example, for the Gyeongbokgung ruins. Without arguments `ltx.sh` lights every model; `mkx.sh` needs the names, which are listed in `ltx.sh`.

```bash
run/mkx.sh stm twr pnd
```

```bash
run/ltx.sh stm twr pnd
```

```bash
python3 blend/export.py gbg
```

```bash
python3 blend/pack.py gbg
```

Export needs every model of the place to be built first. Intermediate files go to `work/`, or to the folder named in `HANYANG_WORK`; for the whole city they take several gigabytes and are not kept in the repository. Preview pictures (`run/pm.sh`, `run/pv.sh`) and the cloth simulation of the detailed people (`blend/hsim.py`) also need Blender's `bpy` module in a virtual environment at `work/bl`. The sign and lettering scripts need Noto and Gowun font files.

## Licences

Third-party material keeps its own licence, whatever the licence of this repository says. See `LICENSES.txt`. In short: map data (c) OpenStreetMap contributors (ODbL) and Overture Maps Foundation; terrain NASA SRTM; three.js and ez-tree MIT; Poly Haven, ambientCG and MakeHuman material CC0.
