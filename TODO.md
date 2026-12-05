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
- [ ] **Második Szentély-kori iratok (külön főcsoportban):** 1 Henoch, Jubileumok könyve, Ben Sira, 1 Makkabeusok.
