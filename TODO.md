# Béta -> 1.0 Kiadási Munkaterv (TODO)

## 1. Kezdőlap és Olvasási útmutató (`docs/index.md`, `docs/olvasasi-utmutato.md`)
- [x] **Névforma javítása (`docs/index.md`):** A *Szent Nevek megőrzése* pontnál a `Jahuah / Jahve` zárójel cseréje `Yahweh / Jahve` alakra (nyelvtanilag hibás rekonstrukció kiszűrése).
- [x] **Újszövetségi szövegalap rögzítése (`docs/index.md`):** Az *Eredeti nyelvi hűség* pontban egyértelműsíteni, hogy az Újszövetség főszövege melyik görög szöveghagyományt (Alexandriai NA28/UBS5 vs. Bizánci / Textus Receptus) követi alapértelmezettként, és melyik eltéréseit jegyzeteli.
- [x] **Chanukah forrásmegjelölése (`docs/olvasasi-utmutato.md`):** A 4. pont táblázatában az `1Makkabeusok 4,52–59` átsorolása „Szentírási alap” helyett történelmi forrás jelöléssel (a héber kánon védelme érdekében; Újszövetségi említése: `Yochanan 10,22`).
- [x] **Jelölésrendszer pontosítása (`docs/olvasasi-utmutato.md`):** A 3. pontban vizuálisan/szövegesen különválasztani a tényleges görög kéziratos szavakat (pl. *chitōna*) a fordító által rekonstruált héber háttérfogalmaktól (pl. *ketonet* / *tallit*).

## 2. Konkrét fejezetek szövegkritikai és jogi finomítása
- [x] **Mattitjáhú (Máté) 5,32:** A *porneia* mellé írt *zenut* pontosítása *ervat davar* (`Devarim 24,1`) vagy *ni'uf* (házasságtörés) kifejezésre.
- [x] **Chazon Yochanan (Jelenések) 13,18:** A *Neron Kesar* (666/616) gematria jegyzetben egy fél mondattal tisztázni, hogy ez csak történeti előkép (típus), nem pedig preterista végleges beteljesedés.
- [x] **Iggeret el ha-Romiyim (Róma) 7:**
  - [x] **2. vers:** A `Bemidbar 5` és `Devarim 24` hivatkozások cseréje/kiegészítése a férj halála utáni jogi státuszról szóló helyekkel (`Devarim 25,5–10`; `Vayikra 21,14`; `Bemidbar 30,10`).
  - [x] **22. vers:** A jegyzetben kiemelni, hogy Pál *synēdomai* kifejezése a héber Maszoréta szöveg (*chefco* / *esta'asa*, `Tehillim 1,2`; `119,16`) visszhangja, nem a görög LXX-é.
- [x] **Vayikra (Leviticus) 11:**
  - [x] **13. vers:** A „ne egyék meg őket” igealak egységesítése „ne egyétek meg őket” alakra.
  - [x] **18. és 30. vers:** Jegyzetben megemlíteni, hogy a *tinshemet* szó kétszer fordul elő a fejezetben (egyszer madárként, egyszer földi élőlényként).
- [x] **Markus (Márk) 9,10:** Elütés javítása: „fel támadni a halottak közül” -> „feltámadni a halottak közül”.

## 3. Korpuszszintű egységesítés (Python / Regex audit)
- [x] **Ragozott magyar nevek ellenőrzése:** A toldalékos alakok (Mózesnek, Izráelt, Jézust stb.) kiszűrése és javítása.
- [x] **Zárójeles héber előtagok (`riport_heber_ragok.txt`):** Döntés: a 2 428 db többszavas Maszoréta szerkezet (*bein ha-arbayim*, *et devar YHWH* stb.) megmarad a szöveghűség érdekében, mivel a lexikon már Strong-szótőbe vonja őket.
- [x] **Átírási konvenciók egységesítése:** Egységes vonal rögzítése a magyar fonetikus (Johánán, Jechezkel) és az angolszász (Yochanan, Chavakkuk) írásmód között a teljes repóban.

## 4. Technikai fejlesztések és jövőbeli bővítés (`MESTER_UTASITAS.md`)
- [x] **Kereszthivatkozás-linkelő (`linkify_md.py`) + Olvas/Tanul mód kapcsoló (`reading-mode.js`):** Build-szintű relatív Markdown linkek a teljes repóban, valamint egykattintásos Olvas/Tanul nézetváltó.
- [x] **Második Szentély-kori iratok – 1. könyv: 1 Henoch (`01-henoch-alef`):** Teljes fordítás (`1–108. fejezet + áttekintő index`), arámi qumráni töredékek (`4QEnᵃ–ᵍ`, `4QEnastrᵃ–ᵈ`) + korai görög tanúk (*Akhmim-kódex*, *Chester Beatty–Michigan papirusz*) + etióp szöveg, **Yehudah 1:14–15** és **2Kefa 2:4** kapcsolatokkal, 0 hibás v2.0 minőségbiztosítási audittal.
- [ ] **Második Szentély-kori iratok – 2. könyv: Jubileumok könyve (`02-jubileumok`):** Héber qumráni kéziratok (`4QJub`) + etióp szöveg, Tóra-jogi (Szombat, 364 napos naptár, ünnepek, szövetségi tisztaság) fókusszal.
- [ ] **Második Szentély-kori iratok – 3. könyv: Ben Sira / Sirák fia (`03-ben-sira`):** Héber qumráni (`2Q18`, `11QPsᵃ`), maszadai és kairói genizai szövegek + LXX, Tóra-bölcsességi és **Yaakov** párhuzamokkal.
- [ ] **Második Szentély-kori iratok – 4. könyv: 1 Makkabeusok (`04-makkabeusok-alef`):** Héber eredetire visszavezethető LXX szöveg, a **Chanukah** (**Yochanan 10:22**) és a Tóra-hű maradék történeti hátterével.

## 5. v1.1 Szövegkritikai és formai finomhangolás (Fejezet-audit alapján)
- [x] **Tehillim (Zsoltárok) 151 (6–7. vers):** A görög LXX szöveg mellé a Qumrán `11QPsᵃ` tekercs (*151B* zsoltár) fennmaradt héber töredékeinek átírása és pótlása.
- [x] **Yochanan (János) 1:**
  - [x] **18., 28., 34. vers jegyzetei:** A nyersen maradt LaTeX kézirat-kódok (`(\mathfrak{P}^{66})`, `(\aleph*)`, `(\Theta)`) cseréje natív Unicode karakterekre (**𝔓⁶⁶**, **א\***, **Θ**), valamint a korpuszszintű LaTeX-maradványok ellenőrzése (93 fájl tisztítva).
  - [x] **14. vers jegyzete:** A *monogenēs* / *Jachid* („egyetlen, egyedülálló” – vö. `Ivrim 11,17`) jelentésárnyalatának pontosítása.
- [x] **Mattitjáhú (Máté) 5,22:** Az *„ok nélkül”* (*eike*) bizánci többlet szögletes zárójelbe (`[ok nélkül]`) tétele a főszövegben, összhangban az alexandriai kéziratokkal (`𝔓⁶⁴`, `א`, `B`) és a fejezetvégi jegyzettel.
- [x] **Iggeret el ha-Romiyim (Róma) 7,1:** Jegyzet kiegészítése a görög *eph' hoson chronon zē* („amíg él”) szintaktikai kettősségéről (vonatkozhat az emberre és a Tóra érvényességére is, vö. `Mattitjáhú 5,18`).
- [x] **Iggeret el ha-Kolosim (Kolossé) 2,18:** A fejezetvégi jegyzetsorból kimaradt **13., 16. és 18. vers** szövegkritikai elemzésének pótlása (különös tekintettel a 18. vers *heōraken* vs. *mē heōraken* – „látott” vs. „[nem] látott” variánsára).
- [x] **Jirmijahu (Jeremiás) 31:**
  - [x] **32. vers jegyzete:** Az MT (*ve-anokhi ba'alti vam* – „férjük voltam nekik”) és a görög LXX / `Ivrim 8,9` (*kagō ēmelēsa autōn* – „nem törődtem velük”, *ga'alti* olvasat) közötti szövegkritikai eltérés rögzítése.
  - [x] **40. vers jegyzete:** Ketiv átírási elütés javítása (`ha-shedemot` -> `ha-sheremot` a *resh* mássalhangzós alaknál).
- [x] **Iggeret el ha-Ivrim (Zsidók) 8:**
  - [x] **9. vers jegyzete:** Az MT (`Jirmijahu 31,32`) és az LXX idézet közötti eltérés szövegkritikai jegyzetének pótlása.
  - [x] **10. vers jegyzete:** A *„Különleges Szellem”* kifejezés egységesítése a korpuszban használt **Ruach HaKodesh** / **Szent Szellem** formára (korpuszszintű tisztítás elvégezve).

## 6. v1.2 Korpuszszintű névkonvenció-egységesítés (Y-alapú héber átírás)
- [x] **Egységes Y-alapú héber névszótár rögzítése:** A teljes repóban (főszöveg, jegyzetek, tartalomjegyzék, fájlnevek/linkek) minden bibliai személy- és könyvnév egységesítése az angolszász/tudományos Y-alapú héber átírásra (pl. *Jeremiás / Jeremiah / Jirmijahu* -> **Yirmeyahu**, *Ézsaiás / Jeshajahu* -> **Yeshayahu**, *Ezékiel / Jechezkel* -> **Yechezkel**, *János / Johánán* -> **Yochanan**, *József / Yosef* -> **Yosef**, *Jákób / Ja'akov* -> **Ya'akov**).
- [x] **Kivétellista (szigorúan ragaszkodunk hozzá):** A kanonizált formák védelme (*Yahweh* / **YHWH**, **Yehoshua**, **Moshe**, **Elohim**), valamint az újszövetségi görög/római nevek szétválasztása a héber eredetűektől.
- [x] **Python audit és csere-script futtatása:** Előszűrés (diagnosztika minden névváltozatra és ragozott alakra) -> tömeges csere -> `linkify_md.py` újrafuttatása a kereszthivatkozások frissítéséhez.

## 7. v2.0 Második Szentély-kori iratok és linkelő-fejlesztés (2026.12.15.)
- [x] **1 Henoch (Etióp Henoch könyve / Sefer Chanoch Alef) lezárása:** Mind az 5 fő könyv (*Őrzők könyve*, *Példázatok könyve*, *Csillagászati könyv*, *Álomlátások könyve*, *Henoch levele és függelékek*) elkészült és publikálva.
- [x] **Kereszthivatkozás-linkelő (`linkify_md.py` és `book_map.json`) bővítése:** A `henoch-alef` útvonal, valamint a `Mattitjáhú`, `Yirmeyahu`, `Yeshayahu`, `Yechezkel`, `Chazon`, `1–2Tesalonikim` és `1–2Kefa` aliasok bekötése a build-szintű linkelőbe.

## 8. v2.1 Parashot-alapú olvashatósági és szövegkritikai audit (2026.12.24.)

### Standardizált szövegkorrekciós metódus (fejezetenkénti / Parashah-ciklus)
Minden érintett **Parashah** (Tóra + teljes Haftarah-fejezetek + teljes Brit Chadashah párhuzamfejezetek) átvizsgálása az alábbi 5 lépésben történik:
1. **Eredeti nyelvi & LSB (Legacy Standard Bible) kontroll:** A héber MT / görög NA28–TR szöveg és a szó szerinti LSB fordítás összevetése a pontatlan vagy félrevezető kifejezések kiszűrésére (pl. *Qohelet 9:11* `pega` = „váratlan esemény”, nem pogány „sors”).
2. **Károli-archaizmusok és szenvedő szerkezetek kiváltása:** A régies igealakok és ragok (*és lészen, jer, bemégy, egyék, neveztessék, tapostatik, megölettek, hiányozzék, haldokolván, elébe helyezte*) cseréje tiszta, gördülékeny, modern magyar fogalmazásra, a `MESTER_UTASITAS.md` terminológiai tiltólistájának (*bűnbánat* -> *visszafordulás*, *megtérés* -> *visszatérés*) szigorú betartásával.
3. **Zárójel-fegyelem (`MESTER_UTASITAS.md` 3. pont) és név-egységesítés:** A `(*héber/görög átírás*)` zárójelekből a hosszú magyar magyarázó próza és a duplázott névismétlések eltávolítása; a szövegkritikai variánsok (`[LXX: ...]`, `[Ketiv: ..., Qere: ...]`) egységes szögletes zárójelbe tétele; az Y-alapú héber átírás (*Yitzchak, Kenaan, Midyan, Shechem, Shimshon*) és a fraktúr papirusz-jelölések (**𝔓⁴⁶**, **𝔓⁶⁶**) érvényesítése.
4. **Kereszthivatkozások belinkelése (`linkify_md.py`):** A fejezetvégi elemzésekben szereplő hagyományos könyvnevek (`1 Krónikák` -> `1Divré HaJamim`, `Zsidók` -> `Ivrim`, `Jelenések` -> `Chazon Yochanan`, `Galata` -> `Galatim`) egységesítése, majd a `linkify_md.py` futtatása.
5. **Audit, szótár-újraépítés és publikálás (`./frissit.sh`):** Az `audit_check.py` (0 hiba), a STEPBible szótár (`build_lexicon.py`), az AI korpuszfájlok (`generate_llms_txt.py`), a Git commit/push és az élő `mkdocs gh-deploy` futtatása.

### Aktuális állapot (2026.12.24. zárás)
- [x] **Technikai & globális korpusz-tisztítás:**
  - [x] `reading-mode.js`: Olvas / Tanul mód javítása az alcímes fejezetekre (pl. `Tehillim 119`).
  - [x] `fix_names.py` & `audit_check.py`: Korpuszszintű Y-alapú név- és zárójeles szóismétlés-tisztítás (741 fájl, 0 kritikus hiba).
  - [x] Kiterjesztett elemzés-audit (199 fájl): `bűnbánat*` -> `visszafordulás*` (80 találat) és papirusz-jelölések (`P⁴⁶` -> `𝔓⁴⁶`, 306 találat) egységesítése.
- [x] **Egyedi fejezetek átvizsgálása:**
  - [x] `Tehillim 119` (teljes 176 vers + Ketiv/Qere + átírások).
  - [x] `Qohelet 9` (különös tekintettel a 9:11 `pega` H6294 elemzésére).
- [x] **Parashot 1–12 (*Bereshit* teljes könyve, Bereshit 1:1–50:26):** Teljes körűen átvizsgálva, beleértve a 12. Parashah (*Vayechi*) Haftarah (`1Melakhim 2`) és Brit Chadashah (`Yochanan 13`, `Ivrim 11`) teljes fejezeteit.
- [x] **Parashah 13 (*Shemot*, Shemot 1:1–6:1):** Teljes körűen átvizsgálva, beleértve a Haftarah (`Yeshayahu 27`, `28`, `29`) és Brit Chadashah (`Mattitjáhú 22`, `Ma'asei HaShlichim 7`) teljes fejezeteit.
- [ ] **Következő lépés – Parashah 14 (*Va'era*):** `Shemot 6:2–9:35` + Haftarah (`Yechezkel 28–29`) + Brit Chadashah (`Romiyim 9`) átvizsgálása a fenti 5 lépéses metódus alapján.
