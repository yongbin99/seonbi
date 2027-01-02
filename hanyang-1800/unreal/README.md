# The city in Unreal Engine

Two levels: `Jongno`, the market streets round the bell in full detail, and `Hanyang`, the whole walled city, which contains the same streets.

## The Jongno crossing

A trial of the same city in Unreal Engine 5.9, to compare its light and detail with the web page. It holds Jongno from the upper rice shops to beyond the lower rice shops, Namdaemunno down to Gwangtonggyo and the main stream: about 1,000 houses with their yards, 560 tables, stalls and booths with more than 40 kinds of display, 2,200 people, animals, trees, weeds, ditches, puddles and dirt. About 750 people walk through the streets, some leading loaded oxen and ponies; the others sell, talk and look on. Dogs, pigs, hens and rats go about their business.

Needed: Windows 11, an RTX card (the trial holds about 60 pictures a second on a card with 8 GB; 12 GB or more is best), 32 GB of memory, Unreal Engine 5.9 from the Epic Games Launcher, about 20 GB of free space for the project.

1. Extract every zip of the complete set (`Hanyang-complete-1-of-7.zip` and so on, made by `unreal/pack.py`) into one short path, for example `C:\Hanyang`, in any order.
2. Open `Hanyang.uproject`. The first start prepares shaders and can take a while. A message that the map Jongno is missing is expected.
3. Tools > Execute Python Script..., choose `Content/Python/build_jongno.py`.
4. When the log says "Hanyang: Jongno is ready", look around in the view (hold the right mouse button and use W A S D), or press Play and walk: W A S D and the mouse, Shift for faster, hold F to rise above the roofs, G to come down again. The cameras in the folder Views show the main places. People and animals walk along the streets only while Play runs; before that they step on the spot (Ctrl+R turns their movement in the view on and off).

An update package is unpacked over the same folder, with the editor closed; the script then imports only what is new or changed.

If it stops, the red lines in Window > Output Log say why.

Right after opening, buildings look rough for up to half a minute, until their fine detail has loaded.

## The whole city

`Content/Python/build_city.py` makes the level `Hanyang`: 30,000 houses with their yards in 245 forms, the palaces, Jongmyo, Sajik, Seonggyungwan, the ministries and lesser offices, 18 km of city wall with its gates, the stream with its side streams and bridges, 140,000 single trees and the woods on the hills, fields outside the wall, about 29,000 people and animals standing, sitting and at work in streets, lanes and courts, and the 8,500 who walk. The heights come from today's survey data with the later city taken off as far as possible.

1. Unpack every part of the package over the project folder (`C:\Hanyang`), with the editor closed, and let files be replaced. The order does not matter. With a part missing the city still builds, with gaps.
2. Open `Hanyang.uproject`, Tools > Execute Python Script..., choose `Content/Python/build_city.py`.
3. The first run brings in about 2,800 models, far more than Jongno alone. How long that takes was not measured; let it run overnight if need be. If it stops or the editor is closed, run the script again: finished models are not done twice.
4. The log says "Hanyang: the city is ready". The folder Views holds cameras from the Jongno crossing to the city gates and the mountains.

Walkers farther off than 450 m are hidden, and those beyond 45 m are moved less often, so that 8,500 of them cost little.

Not tested on a computer with a graphics card before it was sent: speed and memory use of the whole city are unknown. Leave at least 60 GB free (a guess). If it runs too slowly, lower `r.ScreenPercentage` in the console, for example `r.ScreenPercentage 60`, or stay with the level `Jongno`.

Fifteen offices are furnished and peopled like the palaces: the State Tribunal, the prison, the Bureau of Painting, the clinic, the Music Institute, an interpreter's house and the pagoda in Jungchon; the Royal Stables with thirteen horses led round the yard, the Border Defence Council, the Royal Guards and five more between the palaces. The cameras 33 to 43 show them. Twenty ponds in palaces, shrines and offices hold water; until this update the ground lay over them.

The eastern quarter and the south-east followed. In the east stand the shrine of Prince Sado (Gyeongmogung), the garden Hamchunwon, the camp of the King's Own Guard (Jangyongyeong), the army command Eoyeongcheong, the Left Police Bureau and the palace of weddings (Eouigung). In the south-east stand the training ground Hullyeonwon with its shooting hall and horses on the riders' track, the Lower Camp with musket and powder makers, the saltpetre works, the South Camp with its magazine, and the East School. The cameras 44 to 62 show them. What is recorded and what is guessed about each is in `NOTES.md`; all ground plans in the south-east are guessed. The road to Hyehwamun and the stream from the palace gardens run where they do in the web version, and six brooks that only the web version had now flow here too, among them the academy's moat and the palace brooks.

Eight more areas followed, and with them the Unreal version holds every area the web version has:

| Cameras | Area | What stands there |
| --- | --- | --- |
| 63 to 68 | Namchon and Namsan | the portrait hall Yeonghuijeon, the shrine Jeogyeonggung, the army post Nambyeolyeong with the pavilion Cheonugak over its stream, the South School, a poor scholar's house, wrestling at Yejang, the shrine on the mountain |
| 69 to 74 | the west inside the wall | the envoys' guesthouse Nambyeolgung, Myeongnyegung, the arsenal, the Training Command, Seonhyecheong, the interpreters' school, the West School, the Right Police Bureau, Bongsangsi |
| 75 to 80 | the north | the altar Daebodan, the valley Samcheong-dong, the shrines Yuksanggung and Seonhuigung, Naejasi, Naesusa, the academy's village Banchon |
| 81 to 86 | shrines outside the wall | the two shrines of Guan Yu, the altars of farming and of silk |
| 87 to 94 | harbours on the Han | Mapo, Yongsan, Seogang, the ice store Seobinggo and the timber yards of Dumopo, with boats, rafts and finer ground along the bank |
| 95 to 102 | the road to the west | the bridge Gyeonggyo, the governor's office and the governor's procession, the West Pond, Yeongeunmun, Mohwagwan and the archers |
| 103 to 110 | the north-west valley | the pavilion Segeomjeong over its stream, the camp Chongyungcheong, the paper works Jojiseo, the granaries Pyeongchang, the white Buddha |
| 111 to 122 | temples outside the wall | Bongwonsa behind Ansan, Sinheungsa behind Bugaksan, the nunneries Cheongnyongsa, Bomunsa and Mitasa, the stele for Queen Jeongsun, the hill Dongmangbong; with monks, nuns and novices |
| 123 to 128 | the last two nunneries | Mitasa above the harbour of Dumopo with two small houses of nuns; Cheongnyangsa to the east, beyond the old map, with its tofu house; the nuns' house at Dolgoji |
| 129 to 136 | Changuigung | the prince's house of King Yeongjo west of Gyeongbokgung: outer yard, shrine Uisomyo, Yangseongheon, Jangbogak, the room by the pond, the inner hall, kitchen court |
| 137 to 144 | valleys under Inwangsan | Cheongpunggye with its ponds and the rock inscription, Cheonghwigak, Songseogwon and the poets' rock, the gorge Suseongdong with Giringyo |
| 145 to 154 | Noryang | the bridge of 36 boats with gates, flags and crews, the sands, the temporary palace Yongyangbongjeojeong, the graves of the six ministers, the academy Minjeolseowon |
| 155 to 164 | the road to the east | Yeongdogyo, the vegetable plots of Wangsimni, the stone bridge of Salgoji, a tavern, the royal horse pasture, Hwayangjeong, the timber landing of Ttukseom |
| 165 to 176 | offices inside Changdeokgung | Geumhomun, the royal library office, the pharmacy, Seonwonjeon, Gyeongbokjeon, the Royal Secretariat, kitchen and clothing offices, the plant house, the burnt site of Simindang |
| 177 to 188 | the road to the south | the post station of Cheongpa, Baedari, the tomb Hyochangmyo, the lodge of Itaewon, the livestock office, the altar Namdan, the royal tile works |
| 189 to 200 | the river above the harbours | the ferry Hangangdo and its garrison, Cheoniljeong, Sapyeong, Apgujeong on its cliff, the island of mulberries |
| 201 to 214 | the river below the harbours | the ferry of Yanghwa, the garrison of Yanghwajin, the western ice store, Jamdubong, Mangwonjeong, the hill Seonyubong |
| 215 to 231 | the north-east | the army post Bukdun in Bukjeokdong, bleaching fields, sheds of bean blocks, the flat rocks, the peach orchards; the royal tombs Jeongneung and Uireung, the temple Bongguksa |

Some 2,000 lengths of wall between compounds and the 290 small bridges over the side streams were missing from the packages between the west road and the palace offices: a rule in the page hid them, and only what is shown there is handed over. They are back.

What is recorded and what is guessed about each is in `NOTES.md`. The river now stands at 1.9 m as in the web version. The road to the west and the road to Mapo take their new course, and the goods and people of the streets went with them. Round-ended rice bales, which came later than 1800, are tied straw sacks everywhere.

Goods, booths, litter and walking crowds are laid out in detail round the Jongno crossing, in the fish market Chilpae outside Sungnyemun, on the Street of the Six Ministries, in the greens market Ihyeon, along all other main streets and, more thinly, on both sides of the east gate. The smaller streets and lanes hold fewer people and the things of the households beside them. How many, and who, is a guess, as are dogs, hens and pigs. Name boards of the lesser offices are blank where the right one has not been made.

### Making it

- `check/keep.cjs` opens the page with all areas; `bash unreal/city.sh` hands every place over from it, `python3 unreal/gather.py` turns that into tables.
- `python3 unreal/land.py tiles shores channels bank far` (one after the other) makes the ground in tiles of 512 m, twenty-nine pieces of finer ground along the Han, along the lower streams, down the valley of Manchocheon, round Cheongnyangsa and round Uireung (`C_gb*`, their edges on the 50 m lines of the far ground; where pieces overlap, the first draws the ground, and only the rim of all together runs out into the far ground), stream beds, water, paving and the country round about. A fourth number in the ground says what grows: undergrowth, bare granite, field rows; loose earth counted from 1 to 2 is shingle and sand.
- `python3 unreal/fairs.py` fills the markets outside the licensed streets (`fairs.json`): goods from `blend/fairware.py` and the Jongno displays, sellers, peddlers, walkers, heaps, litter. `python3 unreal/check_walks.py fairs` measures the gaps. Run it before `city.py`, which leaves out the simple stalls that stood there. `python3 unreal/fairs.py avenue` lays out only the street of the ministries anew.
- `python3 blend/homeware.py` makes the things that stand before the houses. `python3 unreal/streets.py` then fills the other main streets and all lanes (`streets.json`); it needs `fairs.json` and takes about four minutes. `python3 unreal/streets.py lanes` lays out only the smaller streets anew. `python3 unreal/check_walks.py streets` measures the gaps.
- `python3 unreal/yards.py` takes over who walks inside the offices, and the horses, and notes the plots (`yards.json`), so that no goods or walkers of the streets stand in a yard. Their rounds bend about whoever stands or sits beside them; people of the streets who would be walked through there are left out by `city.py`.
- The goods and people of the streets were laid out before the later areas were rebuilt. `unreal/moved.py` brings them along when it is read: off the old roads to Hyehwamun, to the west and to Mapo onto the new ones, over the bridges of the later areas, and up or down with ground that was levelled since (`lift.npz`, made with `python3 unreal/moved.py OLD_terr.npz` from a copy of `cy/terr.npz` kept from before). `unreal/yards.py` writes the plots, brooks and walkers of the offices (`yards.json`); `unreal/walks.py` takes goods out of them and shortens the ways that would cut through. It also writes `taken.npz`, the square metres the areas from Namchon on need for themselves.
- Name boards from Namchon on are on a second sheet, `a43.png` (surface 43): `touch.load` moves every face below row 3010 of `h_art.jpg` there, so models and picture sent before stay valid.
- `python3 unreal/city.py` puts everything in its place, bakes sloping yards and city wall lengths, and sets every figure on the floor beneath its feet. Someone who stands but was made for walking holds still at the moment when one foot passes the other (`quiet`); before the temples were added, about 390 such people stepped slowly on the spot.
- `python3 unreal/export.py city 0/8` to `7/8`, then `python3 unreal/export.py city`, writes the models, `city.json` and `city.bin`.
- `python3 unreal/look.py` with `wide:R` shows a view of the city within R metres.

## Making the package

- `blend/market.py` and `blend/wares.py` make the goods, stalls, booths, heaps and small animals (`python3 blend/wares.py all` builds both), `blend/stock.py` what stands inside the shops along both streets, `blend/straw.py` the straw sacks; `unreal/touch.py` puts right a few models of the web version when they are read; `unreal/life.py` the people, oxen, ponies, trees and weeds; `unreal/ground.py` the trodden streets, ditches, puddles, stream beds, water, the woods on the hills and the roofs of the farther town; `unreal/scans.py` and `unreal/pictures.py` prepare the Poly Haven scans and pictures (CC0).
- `blend/hspec.py` and `blend/hcrowd.py` describe the people: age, build, face, dress, hat, what they carry and how they stand or walk. `blend/hb.py`, `hprep.py`, `hsim.py` (cloth, in Blender) and `hfin.py` make each of them in that order.
- `unreal/motion.py` makes everything that moves: `python3 unreal/motion.py people beasts carried critters sheet` (needs the Python package meshoptimizer). Each figure is a loop of 32 moments. People keep the movement of their cloth simulation; oxen, ponies, dogs, pig and hen are carried by bones, and their feet stay where they are set down. Riders, saddles, chairs and those who sit in them (`beasts` and `carried`, models from `blend/rides.py`) take over the movement of whatever carries them. The sheet now uses 8,172 of the 8,192 rows a picture may have: the next new figure needs a second sheet. Because the sheet grew with the monks and nuns, every figure and animal had to be written again with it. Two pictures, `v00` and `v01`, hold the places and directions of all points at all moments; the material `M_Move...` reads them.
- `unreal/walks.py` lays out four closed ways through both streets, round goods, booths and people. On each way all go at one speed, so nobody runs into anybody. `unreal/check_walks.py` walks the crowd through time and measures the gaps.
- `Content/Python/crowd.py` takes the walkers along their ways while Play runs; `walk.py` moves the player.
- `unreal/plan.py` decides where everything stands and who walks where, and writes `plan.json`. At the end it shares the places out among 40 different people, so that the same person is seldom seen twice close together.
- `unreal/look.py` shows any model, or the planned street with `city:60`, in Blender with the same pictures.
- `layout.js` runs in the open page (`check/k.sh`) and gives `layout.json`: places, turns, heights of the ground.
- `python3 unreal/export.py 0/3`, `1/3`, `2/3`, then without a part, writes `Hanyang/Source/` from the models in `$HANYANG_WORK/b`, which `blend/make.py` makes. Not kept in git (about 1 GB).
- `python3 unreal/pack.py` packs the complete set for the PC in zips of at most 400 MB; `python3 unreal/pack.py NAME` packs only what changed since the last package.
- No light is exported: Unreal calculates it. Colour of each part = picture x tint; the tint is sqrt(c/8) in the second and third UV set.
- Axes: page x, y, z (east, up, south, metres) = Unreal X, Z, Y (centimetres). `marker.glb` tells the script how the importer turned the axes.

## The markets: what is known and what is guessed

| Place in the model | Goods | Basis |
| --- | --- | --- |
| Jongno, 150 to 260 m west of the bell | rice (Sangmijeon, the upper rice shops) | recorded west of the State Tribunal and Cheolmulgyo street; exact plots guessed |
| 60 to 140 m west of the bell | fresh fish, pheasant beside it, dried fish | recorded west of the bell; plots guessed |
| Opposite and round the bell | silk, cotton, paper; vegetables, fruit, brass spoons, shoes, hats | recorded round the bell; exact plots guessed |
| Round the bell | ornaments and small knives, leather shoes, old clothes, sundries laid out on tables (horsehair, hides, wax, combs, pouches, paper, fans, spectacles) | recorded round the bell; exact plots guessed |
| Just west of the bell, north side | silk thread, hat strings, cords | recorded near the State Tribunal |
| East of the bell | pigments, dyes and fruit from China; malt cakes, honey | the pigment shop is recorded east of the bell; malt near the silk shops, honey nowhere: guessed |
| 70 to 265 m east | cloth, hats, brass, iron, tobacco, pots, straw goods, salt, candy | these shops are recorded, their places mostly not: guessed |
| Near Hyejeonggyo and the ministries | umbrellas, lanterns, torches, blinds; woodenware | recorded; plots guessed |
| 265 to 330 m east, before the brook | mixed grain (Japgokjeon) | recorded just west of Cheolmulgyo; that this bridge is Cheolmulgyo is uncertain |
| 330 to 440 m east | rice (Hamijeon, the lower rice shops) | one source places it east of that bridge, another at Ihyeon: uncertain |
| Namdaemunno near Gwangtonggyo | chests and lacquerware, false hair, cotton wadding | recorded near the bridge |
| Namdaemunno near Gwangtonggyo | chickens and eggs, beef, cloth, paper | recorded near the bridge |
| South end of Namdaemunno | medicines | druggists are recorded at Guriggae, a little farther south |
| Mojeongyo | fruit, nuts | recorded |
| Booths in the road | soup, rice cakes, grilled food, wine, candy | temporary booths on both streets are recorded; which food stood where is guessed |

- Grain stands in seom, coarse mats folded and sewn up and tied with straw rope; the finer kamani bag came only about 1900 ([Encyclopedia of Korean Culture](https://encykorea.aks.ac.kr/Article/E0029113)). How the shops stacked them was not found: guessed. The look of single wares (chests, shoes, boxes, combs) follows surviving pieces in general, not one original.
- The woods on the hills and the blocks of roofs beyond the quarter are stand-ins: their place follows the slope of the ground, not a record.
- Large displays before the licensed shops are a choice: silk and other costly goods were largely kept inside. Isabella Bird describes streets narrowed by thatched booths and goods on mats and low stands, but in the 1890s.
- Dung, ash and foul ditches: Bak Je-ga complained of them in Bukhagui (1778). The ditches' width and places here are guessed, as are the slab bridge over the brook and all litter.
- Clothes, faces and the number of people are stand-ins, not a count. How many walk and how many oxen and ponies are among them is a guess, as are the breeds of dog, pig and hen. The stock inside the shops follows the trade recorded for that stretch of street; which shop sold what, its shelves and where the merchant sat are guessed. So is who does what: the shares of old and young, men and women, back-frame porters women with loads on their heads, and how many eat, crouch over goods or carry a child on the back. The bamboo hats, the back-frame and the loads follow the usual forms of the period, not one surviving piece.

### Chilpae and Ihyeon

| Place in the model | Goods | Basis |
| --- | --- | --- |
| Chilpae, on the road west of Sungnyemun and its pond | fish above all: fresh, dried, salted; shrimp and fish pastes, crabs, salt | recorded as the fish market, close to the river ports of Yongsan and Mapo |
| the same, farther west | rice and grain beside the wholesaler's yard, then cotton, old clothes, sundries | rice and cloth recorded for the market as a whole; their places guessed |
| the same, between gate and pond | radish, greens, melons, straw goods, tobacco | guessed |
| Ihyeon, on the road to the east gate | radish, cabbage, water parsley, melons, fruit, nuts; some grain, clothes, wood | recorded as the market for greens and fruit from the fields outside the east gate; the rest and all places guessed |
| both sides of the east gate | a few farmers, wood and straw sellers | guessed |

An old saying puts the two together: 동부채 칠패어, "greens of the eastern district, fish of Chilpae". Both also had peddlers and people selling from mats on the ground. The kinds of fish, how goods were stacked and where kitchens stood are guessed. No picture of either market from the time was found.

Sources (search summaries): [Encyclopedia of Korean Culture, Chilpae](https://encykorea.aks.ac.kr/Article/E0058553), [Ihyeon](https://encykorea.aks.ac.kr/Article/E0046491), [Seoul city: the older fish market](https://mediahub.seoul.go.kr/archives/874845), [Seoul city: history of the markets](https://mediahub.seoul.go.kr/archives/868153), [Seoul Sinmun 2022](https://www.seoul.co.kr/news/2022/08/19/20220819015001).

### Street of the Six Ministries

`unreal/avenue.py` (called by `fairs.py`) puts people on the broad street between Jongno and the old palace gate. It is not a market, so it looks different: thinner, more formal, with most of the traffic in the service of someone of rank.

| In the model | Basis |
| --- | --- |
| Officials of the second rank and above in a one-wheeled chair (choheon, 초헌) with long shafts before and behind | who might use it, its build and the black lacquer are recorded; also that six to nine men went with it |
| A State Councillor in an open litter (pyeonggyoja, 평교자), a large leaf-shaped fan carried behind | recorded for the first rank and in the song Hanyangga; the shape of the litter, the leopard skin and four bearers one behind the other are guessed |
| Runners in front who call out to clear the road (byeokje, 벽제) | recorded. How many, and that people beside the way bow, is guessed |
| Runners (najang, 나장) in a sleeveless black overdress with white lines over a pale coat, with a red club | recorded; the pointed cap is from general knowledge |
| Robes: pale pink for the third rank and above, green below it | recorded for everyday duty since 1757 |
| Clerks with a flat black cap, document boxes and bundles of papers | that such clerks served the offices is recorded; their dress here and what they carry is guessed |
| Lower officials on small led ponies, ponies tied at the rails before the gates | riding is recorded; saddle and harness are simplified, the numbers guessed |
| Petitioners on their knees before Justice, the Inspectorate and the City Hall; people at notice boards and letter writers | that people brought petitions to these offices is recorded; where they waited is guessed |
| Soldiers drawn up before the Ministry of War, resting bearers, peddlers at the Jongno end | guessed |

About 860 people and animals are on the move here and about 580 stand, sit or kneel; those numbers are a choice for a lively street, not a count.

No picture of daily life in this street about 1800 was found. The palace behind it lay in ruins then, and the king lived in Changdeokgung, so the street belonged to its offices.

Sources (search summaries, not read in full): Encyclopedia of Korean Culture on [the one-wheeled chair](https://encykorea.aks.ac.kr/Article/E0057082), [the runners](https://encykorea.aks.ac.kr/Article/E0011440), [clearing the road](https://encykorea.aks.ac.kr/Article/E0022873), [the leaf fan in the song](https://encykorea.aks.ac.kr/Article/E0043131) and [everyday official dress](https://encykorea.aks.ac.kr/Article/E0032370); [the runners' overdress](https://dh.aks.ac.kr/Edu/wiki/index.php/%EA%B9%8C%EC%B9%98%EB%93%B1%EA%B1%B0%EB%A6%AC); [a study of officials' processions in pictures](https://www.accesson.kr/ksq/assets/pdf/40993/journal-39-3-7.pdf); [Seoul city on the street](https://news.seoul.go.kr/culture/archives/514571).

### The other main streets and the lanes

`unreal/streets.py` fills 18 km of main streets outside the licensed quarter, and the smaller streets and alleys, 330 km in all.

| In the model | Basis |
| --- | --- |
| Druggists along Guriggae (구리개) | recorded, see the sources below |
| Booths and awnings before the houses of the broad streets | that `gage`, shop, comes from `gaga` (假家), a makeshift building, is in the dictionaries; where each one stood is guessed |
| Peddlers, their goods, resting porters, women at the washing tub, carts | guessed from what was sold and used in the capital |
| Fewer people in the lanes, more on the broad streets | guessed; about one walker every 40 m on the lanes that have walkers, one every few metres on the broad streets |
| Firewood, brushwood, sauce jars, washing, drying peppers and radish greens, mortars, hen baskets, thatch rolls and roof tiles before the houses | things every household used; that they stood outside at just these walls is guessed |
| Night-soil tubs | men who lived from carrying night soil out of the city are described by Pak Chiwon (Yedeok seonsaeng jeon) |
| Dung, ash, straw and sherds on the ground | Pak Jega complained of the filth in the streets of the capital (Bukhakui); amount and places are guessed |

Sources (search summaries, not read in full): [night soil in Hanyang](https://brunch.co.kr/@jongdary/7), [a study of the city's filth and streams](https://koreascience.kr/article/JAKO201206735658482.pdf), [the city 230 years ago in poems](https://mediahub.seoul.go.kr/archives/2006359), [the word gage](https://en.wiktionary.org/wiki/%EA%B0%80%EA%B2%8C).

Sources for the licensed streets (read as search summaries, not in full): [shops by trade and place](https://contents.history.go.kr/mobile/km/view.do?levelId=km_003_0040_0030_0010), [druggists of Guriggae](https://www.seoul.co.kr/news/1994/02/28/19940228021002), [shops of the capital](https://contents.history.go.kr/mobile/km/view.do?levelId=km_003_0040_0030_0020), [licensed shops and their places](https://contents.history.go.kr/front/km/print.do?levelId=km_003_0040_0020_0040), [Encyclopedia of Korean Culture, licensed shops](https://encykorea.aks.ac.kr/Article/E0042165), [rice shops](https://encykorea.aks.ac.kr/Article/E0032450), [Seoul city: market streets](https://mediahub.seoul.go.kr/archives/2006359), [Isabella Bird, Korea and Her Neighbours](https://www.gutenberg.org/cache/epub/69300/pg69300-images.html), [study of the streets of the capital](https://www.koreascience.or.kr/article/JAKO200914035212076.pdf).
