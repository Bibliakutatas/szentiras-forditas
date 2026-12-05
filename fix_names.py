import re
from pathlib import Path

DOCS_DIR = Path("docs")
EXCLUDE = {"olvasasi-utmutato.md", "index.md", "tematikus-mutato.md"}

# Hangrend-helyes ragozott névátalakító szabályok (szögletes zárójelen kívül)
RAG_RULES = [
    # Izrael / Izráel -> Yisrael
    (re.compile(r"(?<!\[)\bIzr[aá]el(t|ben|nek|re|lel|től|hez|ért|é|be|ből|ről|en|ének)\b(?!\])"), r"**Yisrael**-\1"),
    # Dávid -> David
    (re.compile(r"(?<!\[)\bDávid(nak|dal|é|ot|ról|hoz|ban)\b(?!\])"), r"**David**-\1"),
    # Ábrahám -> Avraham
    (re.compile(r"(?<!\[)\bÁbrahám(nak|mal|tól)\b(?!\])"), r"**Avraham**-\1"),
    # Jákób / Jakab -> Ja'akov
    (re.compile(r"(?<!\[)\b(?:Jákób|Jakab)(nak|ot|bal|tól|ból|ba|on|ért|ban)\b(?!\])"), r"**Ja'akov**-\1"),
    # Jeremiás -> Jirmijahu
    (re.compile(r"(?<!\[)\bJeremiás(hoz|t|ra|nak|é)\b(?!\])"), r"**Jirmijahu**-\1"),
    # Ézsaiás -> Jeshajahu
    (re.compile(r"(?<!\[)\bÉzsaiás(nak|hoz)\b(?!\])"), r"**Jeshajahu**-\1"),
    # Ezékiel -> Jechezkel
    (re.compile(r"(?<!\[)\bEzékiel(hez)\b(?!\])"), r"**Jechezkel**-\1"),
    # Illés -> Eliyahu
    (re.compile(r"(?<!\[)\bIllés(hez|t|nek)\b(?!\])"), r"**Eliyahu**-\1"),
    # Mózes -> Moshe (magas -> mély hangrend)
    (re.compile(r"(?<!\[)\bMózessel\b(?!\])"), "**Moshe**-val"),
    (re.compile(r"(?<!\[)\bMózesnek\b(?!\])"), "**Moshe**-nak"),
    # Józsué -> Yehoshua
    (re.compile(r"(?<!\[)\bJózsué(ra|nak)\b(?!\])"), r"**Yehoshua**-\1"),
    # Salamon -> Shlomoh
    (re.compile(r"(?<!\[)\bSalamon(hoz|nak|ért)\b(?!\])"), r"**Shlomoh**-\1"),
    # Péter -> Kefa (magas -> mély hangrend)
    (re.compile(r"(?<!\[)\bPétert\b(?!\])"), "**Kefa**-t"),
    (re.compile(r"(?<!\[)\bPéterre\b(?!\])"), "**Kefa**-ra"),
    (re.compile(r"(?<!\[)\bPéterben\b(?!\])"), "**Kefa**-ban"),
    # Júdás -> Yehudah
    (re.compile(r"(?<!\[)\bJúdás(nak|ra)\b(?!\])"), r"**Yehudah**-\1"),
]

REPLACEMENTS = [
    (re.compile(r"\b([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'-]+)\s*\(\s*\*?\s*\1\s*\*?\s*\)", re.IGNORECASE), r"\1"),
    (re.compile(r"\bMattityahu\b"), "Mattitjáhú"),
    (re.compile(r"(?<!\[)\bJézus\b(?!\])"), "Yehoshua"),
    (re.compile(r"(?<!\[)\bMózes\b(?!\])"), "Moshe"),
    (re.compile(r"(?<!\[)\bÁbrahám\b(?!\])"), "Avraham"),
    (re.compile(r"(?<!\[)\bIzráel\b(?!\])"), "Yisrael"),
    (re.compile(r"\b([12])\s*Korinthus\b"), r"\1Korintim"),
    # Átírási konvenciók egységesítése
    (re.compile(r"\bYeshayahu\b"), "Jeshajahu"),
    (re.compile(r"\bYechezkel\b"), "Jechezkel"),
    (re.compile(r"\bYa'akov\b"), "Ja'akov"),
    (re.compile(r"\bÉlijáhu\b"), "Eliyahu"),
    (re.compile(r"(?<!\()\bHabakuk\b(?!\))"), "Chavakkuk"),
] + RAG_RULES

changed_files = 0
for md_file in sorted(DOCS_DIR.rglob("*.md")):
    if md_file.name in EXCLUDE:
        continue
    original = md_file.read_text(encoding="utf-8")
    updated = original
    for pattern, repl in REPLACEMENTS:
        updated = pattern.sub(repl, updated)
    # Esetleges dupla félkövérezés tisztítása (pl. ****Yisrael**** -> **Yisrael**)
    updated = updated.replace("****", "**")
    if updated != original:
        md_file.write_text(updated, encoding="utf-8")
        changed_files += 1

print(f"Frissített fájlok száma: {changed_files}")
