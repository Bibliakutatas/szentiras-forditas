# Mester-utasítás – Szöveghű és Jogi Bibliafordításhoz

Használd ezt a sablont minden új fejezet (Tanakh, Brit Chadashah és Második Szentély-kori iratok) generálásához:

1. **Alapelv:** Kizárólag a leírt Ige (MT + LXX összevetés / görög eredeti / qumráni héber–arámi tanúk), dogmatikus vallási sallangok nélkül, jogi-szövetségi szemléletben.
2. **Kötelező nevek és szavak (Y-alapú héber átírási konvenció):**
   - Tulajdonnevek félkövéren, egységes Y-alapú héber átírással (magyaros *J-* kezdetű vagy hagyományos magyar alakok nélkül): **YHWH** (*Yahweh*), **Elohim**, **Yehoshua**, **Moshe**, **David**, **Shlomo**, **Avraham**, **Yitzchak**, **Yaakov**, **Yosef**, **Yisrael**, **Yehudah**, **Shmuel**, **Eliyahu**, **Elisha**, **Yeshayahu**, **Yirmeyahu**, **Yechezkel**, **Yoel**, **Yonah**, **Iyov**, **Yochanan**, **Yerushalayim**, **Cijon**, **Micrayim**.
   - **Tóra** (*Torah*) – nem „törvény” (kivéve *mishpat* / *choq*).
   - **Szent Szellem** (*Ruach HaKodesh* / *Pneuma Hagion*) – nem „Különleges Szellem”.
   - **Visszafordulás / visszatérés / megfordulás / szemléletváltás** (*shuv* / *metanoia*) – nem „bűnbánat” vagy „megtérés”.
   - **Tíz Ige** (*Aseret HaDevarim*) – nem „Tízparancsolat” vagy „Dekalógus”.
   - **Bemerítkezés** (*tevilah* / *baptizō*) – nem „keresztelkedés”.
   - **Kihívott közösség** (*ekklēsia*) – nem „egyház”.
3. **Technikai formátum (STEPBible lexikonhoz és Olvas/Tanul módhoz):**
   - Versek: `**1.** Magyar szöveg (*héber/görög átírás*)...`
   - A `(*héber átírás*)` zárójelben csak maga a szó álljon (max. 35 karakter, `:` és `=` nélkül). A szövegkritikai eltérések `[LXX: ...]`, `[Ketiv: ..., Qere: ...]` vagy bizánci többlet esetén `[...]` formában szerepeljenek.
   - Kéziratos jelöléseknél natív Unicode karakterek használandók (**𝔓⁴⁵**, **𝔓⁴⁶**, **𝔓⁶⁶**, **𝔓⁷⁵**, **א**, **א\***, **Θ**), LaTeX kódok nélkül.
4. **Fejezetvégi blokk:** `### Szövegkritikai, teológiai és jogi elemzés` (Tóra-jogi kapcsolatok, szóelemzés, MT/LXX/NA28/Qumrán jegyzetek).

## 5. Aktuális állapot (2026.12.15. – v1.2 kiadás)
- **Készültség:** Teljes Tanakh és Brit Chadashah kész; 0 találatos szövegkritikai, LaTeX és Y-alapú névkonvenciós audit (`v1.0` -> `v1.2`).
- **Lexikon és navigáció:** Magyar Strong-definíciók (`data/strongs_hu.json`), versre ugró (`#v-vers`) élő konkordancia, build-szintű kereszthivatkozás-linkelő (`linkify_md.py`) és egykattintásos **Olvas / Tanul mód** kapcsoló (`reading-mode.js`) aktív.

## 6. Következő mérföldkő (v2.0) – Második Szentély-kori iratok (Qumrán / LXX / Etióp)
Külön főcsoportban (**Második Szentély-kori iratok** – szigorúan elkülönítve a héber kánontól), kizárólag az alábbi 4 könyv lefordítása és szövegkritikai/Tóra-jogi apparátussal történő feldolgozása:
1. **1 Henoch (Henoch első könyve):** Arámi qumráni töredékek (`4QEn`) + etióp szöveg, **Yehudah 1:14–15** és **2Kefa 2:4** kapcsolatokkal (jelezve a 37–71. fejezet qumráni hiányát).
2. **Jubileumok könyve:** Héber qumráni kéziratok (`4QJub`) + etióp szöveg, Tóra-jogi (Szombat, ünnepek, szövetségi tisztaság) fókusszal.
3. **Ben Sira (Sirák fia):** Héber qumráni (`2Q18`, `11QPsᵃ`), maszadai és kairói genizai szövegek + LXX, Tóra-bölcsességi és **Yaakov** párhuzamokkal.
4. **1 Makkabeusok:** Héber eredetire visszavezethető LXX szöveg, a **Chanukah** (**Yochanan 10:22**) és a Tóra-hű maradék történeti hátterével.
