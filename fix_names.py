import re
from pathlib import Path

DOCS_DIR = Path("docs")
EXCLUDE = {"olvasasi-utmutato.md", "index.md"}

# 1. Bibliai könyvnevek egységesítése kereszthivatkozásokban (pl. [Zsidók 11:13] -> [Ivrim 11:13])
BOOK_NAME_RULES = [
    (re.compile(r"(?<=\[)([12])\s*Krónikák(?=\s+\d)"), r"\1Divré HaJamim"),
    (re.compile(r"(?<=\[)Példabeszédek(?=\s+\d)"), "Mishlé"),
    (re.compile(r"(?<=\[)Prédikátor(?=\s+\d)"), "Qohelet"),
    (re.compile(r"(?<=\[)Énekek éneke(?=\s+\d)"), "Shir HaShirim"),
    (re.compile(r"(?<=\[)Ámós(?=\s+\d)"), "Amos"),
    (re.compile(r"(?<=\[)(?:Mikeás|Mikha)(?=\s+\d)"), "Mikhah"),
    (re.compile(r"(?<=\[)Habakuk(?=\s+\d)"), "Chavakkuk"),
    (re.compile(r"(?<=\[)Máté(?=\s+\d)"), "Mattitjáhú"),
    (re.compile(r"(?<=\[)Márk(?=\s+\d)"), "Markus"),
    (re.compile(r"(?<=\[)Lukács(?=\s+\d)"), "Lukas"),
    (re.compile(r"(?<=\[)János(?=\s+\d)"), "Yochanan"),
    (re.compile(r"(?<=\[)Róma(?=\s+\d)"), "Romiyim"),
    (re.compile(r"(?<=\[)([12])\s*Korinthus(?=\s+\d)"), r"\1Korintim"),
    (re.compile(r"(?<=\[)Galata(?=\s+\d)"), "Galatim"),
    (re.compile(r"(?<=\[)Efézus(?=\s+\d)"), "Efesim"),
    (re.compile(r"(?<=\[)Filippi(?=\s+\d)"), "Filipim"),
    (re.compile(r"(?<=\[)Kolossé(?=\s+\d)"), "Kolosim"),
    (re.compile(r"(?<=\[)([12])\s*Thesszalonika(?=\s+\d)"), r"\1Tesalonikim"),
    (re.compile(r"(?<=\[)([12])\s*Timóteus(?=\s+\d)"), r"\1Timoteus"),
    (re.compile(r"(?<=\[)Titusz(?=\s+\d)"), "Titus"),
    (re.compile(r"(?<=\[)Filemon(?=\s+\d)"), "Filemon"),
    (re.compile(r"(?<=\[)Zsidók(?=\s+\d)"), "Ivrim"),
    (re.compile(r"(?<=\[)Jakab(?=\s+\d)"), "Yaakov"),
    (re.compile(r"(?<=\[)([12])\s*Péter(?=\s+\d)"), r"\1Kefa"),
    (re.compile(r"(?<=\[)([123])\s*János(?=\s+\d)"), r"\1Yochanan"),
    (re.compile(r"(?<=\[)Júdás(?=\s+\d)"), "Yehudah"),
    (re.compile(r"\bBammidbar\b"), "Bemidbar"),
]

# 2. Ragozott magyar héber nevek -> Y-alapú alak + kötőjeles magyar rag
RAG_RULES = [
    (re.compile(r"(?<!\[)\bIzr[aá]el(t|ben|nek|re|lel|től|hez|ért|é|be|ből|ről|en|ének)\b(?!\])"), r"**Yisrael**-\1"),
    (re.compile(r"(?<!\[)\bDávid(nak|dal|é|ot|ról|hoz|ban)\b(?!\])"), r"**David**-\1"),
    (re.compile(r"(?<!\[)\bÁbrahám(nak|mal|tól|ot|é|hoz|ban)\b(?!\])"), r"**Avraham**-\1"),
    (re.compile(r"(?<!\[)\b(?:Jákób|Jakab)(nak|ot|bal|tól|ból|ba|on|ért|ban)\b(?!\])"), r"**Yaakov**-\1"),
    (re.compile(r"(?<!\[)\bJeremiás(hoz|t|ra|nak|é)\b(?!\])"), r"**Yirmeyahu**-\1"),
    (re.compile(r"(?<!\[)\bÉzsaiás(nak|hoz|t|ra)\b(?!\])"), r"**Yeshayahu**-\1"),
    (re.compile(r"(?<!\[)\bEzékiel(hez|t|nek|re)\b(?!\])"), r"**Yechezkel**-\1"),
    (re.compile(r"(?<!\[)\bIllés(hez|t|nek|sel)\b(?!\])"), r"**Eliyahu**-\1"),
    (re.compile(r"(?<!\[)\bMózessel\b(?!\])"), "**Moshe**-val"),
    (re.compile(r"(?<!\[)\bMózesnek\b(?!\])"), "**Moshe**-nak"),
    (re.compile(r"(?<!\[)\bJózsué(ra|nak|t|val)\b(?!\])"), r"**Yehoshua**-\1"),
    (re.compile(r"(?<!\[)\bSalamon(hoz|nak|ért|t|nal)\b(?!\])"), r"**Shlomo**-\1"),
    (re.compile(r"(?<!\[)\bPétert\b(?!\])"), "**Kefa**-t"),
    (re.compile(r"(?<!\[)\bPéterre\b(?!\])"), "**Kefa**-ra"),
    (re.compile(r"(?<!\[)\bPéterben\b(?!\])"), "**Kefa**-ban"),
    (re.compile(r"(?<!\[)\bJúdás(nak|ra)\b(?!\])"), r"**Yehudah**-\1"),
    (re.compile(r"\*\*Áron\*\*nak\b|\*\*Áronnak\*\*"), "**Aharon**-nak"),
    (re.compile(r"(?<!\[)\bÁron(nak|t|ra|hoz|ból|nal|é)\b(?!\])"), r"**Aharon**-\1"),
    (re.compile(r"(?<!\[)\bEgyiptom(ból|ba|ban|ot|mal|nak|é|ig|ról|on)\b(?!\])"), r"**Micrayim**-\1"),
    (re.compile(r"(?<!\[)\bJeruzsálem(ből|be|ben|et|nek|ig|ről|hez)\b(?!\])"), r"**Yerushalayim**-\1"),
    (re.compile(r"(?<!\[)\b(?:Sion|Cion)(ban|ba|ból|ra|ról|nak|t|hoz|ig)\b(?!\])"), r"**Cijon**-\1"),
]

# 3. Alapalakok egységesítése
REPLACEMENTS = [
    (re.compile(r"\bMattityahu\b"), "Mattitjáhú"),
    (re.compile(r"(?<!\[)\bJézus\b(?!\])"), "Yehoshua"),
    (re.compile(r"(?<!\[)\bMózes\b(?!\])"), "Moshe"),
    (re.compile(r"\bMosheh\b"), "Moshe"),
    (re.compile(r"(?<!\[)\bÁbrahám\b(?!\])"), "Avraham"),
    (re.compile(r"(?<!\[)\bIzráel\b(?!\])"), "Yisrael"),
    (re.compile(r"(?<!\[)\bEgyiptom\b(?!\])"), "Micrayim"),
    (re.compile(r"(?<!\[)\bJeruzsálem\b(?!\])"), "Yerushalayim"),
    (re.compile(r"(?<!\[)\b(?:Sion|Cion)\b(?!\])"), "Cijon"),
    (re.compile(r"(?<!\[)\bDávid\b(?!\])"), "David"),
    (re.compile(r"(?<!\[)\bJúdás Makkabeus\b"), "Yehudah Makkabeus"),
    (re.compile(r"(?<!\[)\bJúda\b(?!\])"), "Yehudah"),
    (re.compile(r"\b([12])\s*Korinthus\b"), r"\1Korintim"),
    # Y-alapú héber átírási konvenciók egységesítése
    (re.compile(r"\bJeshajahu\b"), "Yeshayahu"),
    (re.compile(r"\bJirmijahu\b"), "Yirmeyahu"),
    (re.compile(r"\bYirmijahu\b"), "Yirmeyahu"),
    (re.compile(r"\bJechezkel\b"), "Yechezkel"),
    (re.compile(r"\bJa'akov\b"), "Yaakov"),
    (re.compile(r"\bYa'akov\b"), "Yaakov"),
    (re.compile(r"\bJehudah\b"), "Yehudah"),
    (re.compile(r"\bJitzchak\b"), "Yitzchak"),
    (re.compile(r"\bJishaj\b"), "Yishay"),
    (re.compile(r"\bIjjov\b"), "Iyov"),
    (re.compile(r"\bJo'el\b"), "Yoel"),
    (re.compile(r"\bShlomoh\b"), "Shlomo"),
    (re.compile(r"\bÉlijáhu\b"), "Eliyahu"),
    (re.compile(r"\bKülönleges Szellem"), "Szent Szellem"),
    (re.compile(r"(?<!\()\bHabakuk\b(?!\))"), "Chavakkuk"),
] + BOOK_NAME_RULES + RAG_RULES

changed_files = 0
for md_file in sorted(DOCS_DIR.rglob("*.md")):
    if md_file.name in EXCLUDE:
        continue
    original = md_file.read_text(encoding="utf-8")
    parts = re.split(r"(\]\([^\)]+\))", original)
    for idx in range(0, len(parts), 2):
        seg = parts[idx]
        for pattern, repl in REPLACEMENTS:
            seg = pattern.sub(repl, seg)
        # Duplázott szavak és félkövérítés tisztítása
        seg = re.sub(r"\*\*([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű']+)\*\*(-[a-z]+)?\s*\[\1[a-z]*\]", r"**\1**\2", seg)
        seg = re.sub(r"\*\*([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'\-]+)\*\*\s*\(\*?\1\*?\)", r"**\1**", seg)
        seg = re.sub(r"\b([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'\-]+)\s+\(\*?\1\*?\)", r"\1", seg)
        seg = re.sub(r"\*\*([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'\-]+)\*\*\s*\(\1,\s*", r"**\1** (", seg)
        seg = re.sub(r"\*\*([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'\-]+)\*\*(-[a-z]+)\*\*", r"**\1**\2", seg)
        seg = seg.replace("****", "**")
        parts[idx] = seg
    updated = "".join(parts)
    if updated != original:
        md_file.write_text(updated, encoding="utf-8")
        changed_files += 1

print(f"Frissített fájlok száma: {changed_files}")
