# Mester-utasítás – Szöveghű és Jogi Bibliafordításhoz

Használd ezt a sablont minden új fejezet (Tanakh és Brit Chadashah) generálásához:

1. **Alapelv:** Kizárólag a leírt Ige (MT + LXX összevetés / görög eredeti), dogmatikus vallási sallangok nélkül, jogi-szövetségi szemléletben.
2. **Kötelező nevek és szavak:**
   - Tulajdonnevek félkövéren: **YHWH**, **Elohim**, **Yehoshua**, **Moshe**, **David**, **Shlomoh**, **Avraham**, **Ja'akov**, **Yisrael**, **Yehudah**, **Yerushalayim**, **Cijon**, **Micrayim**.
   - **Tóra** (*Torah*) – nem „törvény” (kivéve *mishpat* / *choq*).
   - **Visszafordulás / visszatérés / megfordulás / szemléletváltás** (*shuv* / *metanoia*) – nem „bűnbánat” vagy „megtérés”.
   - **Tíz Ige** (*Aseret HaDevarim*) – nem „Tízparancsolat” vagy „Dekalógus”.
   - **Bemerítkezés** (*tevilah* / *baptizō*) – nem „keresztelkedés”.
   - **Kihívott közösség** (*ekklēsia*) – nem „egyház”.
3. **Technikai formátum (STEPBible lexikonhoz):**
   - Versek: `**1.** Magyar szöveg (*héber átírás*)...`
   - A `(*héber átírás*)` zárójelben csak maga a szó álljon (max. 35 karakter, `:` és `=` nélkül). A szövegkritikai eltérések `[LXX: ...]` vagy `[Ketiv: ..., Qere: ...]` formában szerepeljenek.
4. **Fejezetvégi blokk:** `### Szövegkritikai, teológiai és jogi elemzés` (Tóra-jogi kapcsolatok, szóelemzés, MT/LXX/Qumrán jegyzetek).

## 5. Aktuális állapot és következő lépés (2026.12.01.)
- **Készültség:** Teljes Tanakh és Brit Chadashah kész, 0 találatos audit (audit.py).
- **Lexikon:** Magyar Strong-definíciók (data/strongs_hu.json) + versre ugró (#v-vers) élő konkordancia aktív.
- **Következő feladat:** Kliensoldali kereszthivatkozás-linkelő (pl. Devarim 6,16 -> #v-16) bekötése a docs/assets/stepbible.js-be.

## 6. Tervezett bővítés – Második Szentély-kori iratok (Qumrán / LXX / Etióp)
Külön főcsoportban (**Második Szentély-kori iratok**), kizárólag az alábbi 4 könyv lefordítása és szövegkritikai/Tóra-jogi apparátussal történő feldolgozása:
1. **1 Henoch (Henoch első könyve):** Arámi qumráni töredékek (`4QEn`) + etióp szöveg, **Yehudah 1:14–15** és **2Kefa 2:4** kapcsolatokkal (jelezve a 37–71. fejezet qumráni hiányát).
2. **Jubileumok könyve:** Héber qumráni kéziratok (`4QJub`) + etióp szöveg, Tóra-jogi (Szombat, ünnepek, szövetségi tisztaság) fókusszal.
3. **Ben Sira (Sirák fia):** Héber qumráni (`2Q18`, `11QPsᵃ`), maszadai és kairói genizai szövegek + LXX, Tóra-bölcsességi és **Ya'akov** párhuzamokkal.
4. **1 Makkabeusok:** Héber eredetire visszavezethető LXX szöveg, a **Chanuka** (**Yochanan 10:22**) és a Tóra-hű maradék történeti hátterével.
