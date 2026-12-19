import re
from pathlib import Path

DOCS_DIR = Path("docs")
EXCLUDE = {"olvasasi-utmutato.md", "index.md", "tematikus-mutato.md"}

RAG_RULES = [
    (re.compile(r"(?<!\[)\bIzr[aá]el(t|ben|nek|re|lel|től|hez|ért|é|be|ből|ről|en|ének)\b(?!\])"), r"**Yisrael**-\1"),
    (re.compile(r"(?<!\[)\bDávid(nak|dal|é|ot|ról|hoz|ban)\b(?!\])"), r"**David**-\1"),
    (re.compile(r"(?<!\[)\bÁbrahám(nak|mal|tól)\b(?!\])"), r"**Avraham**-\1"),
    (re.compile(r"(?<!\[)\b(?:Jákób|Jakab)(nak|ot|bal|tól|ból|ba|on|ért|ban)\b(?!\])"), r"**Yaakov**-\1"),
    (re.compile(r"(?<!\[)\bJeremiás(hoz|t|ra|nak|é)\b(?!\])"), r"**Yirmeyahu**-\1"),
    (re.compile(r"(?<!\[)\bÉzsaiás(nak|hoz)\b(?!\])"), r"**Yeshayahu**-\1"),
    (re.compile(r"(?<!\[)\bEzékiel(hez)\b(?!\])"), r"**Yechezkel**-\1"),
    (re.compile(r"(?<!\[)\bIllés(hez|t|nek)\b(?!\])"), r"**Eliyahu**-\1"),
    (re.compile(r"(?<!\[)\bMózessel\b(?!\])"), "**Moshe**-val"),
    (re.compile(r"(?<!\[)\bMózesnek\b(?!\])"), "**Moshe**-nak"),
    (re.compile(r"(?<!\[)\bJózsué(ra|nak)\b(?!\])"), r"**Yehoshua**-\1"),
    (re.compile(r"(?<!\[)\bSalamon(hoz|nak|ért)\b(?!\])"), r"**Shlomo**-\1"),
    (re.compile(r"(?<!\[)\bPétert\b(?!\])"), "**Kefa**-t"),
    (re.compile(r"(?<!\[)\bPéterre\b(?!\])"), "**Kefa**-ra"),
    (re.compile(r"(?<!\[)\bPéterben\b(?!\])"), "**Kefa**-ban"),
    (re.compile(r"(?<!\[)\bJúdás(nak|ra)\b(?!\])"), r"**Yehudah**-\1"),
]

REPLACEMENTS = [
    (re.compile(r"\bMattityahu\b"), "Mattitjáhú"),
    (re.compile(r"(?<!\[)\bJézus\b(?!\])"), "Yehoshua"),
    (re.compile(r"(?<!\[)\bMózes\b(?!\])"), "Moshe"),
    (re.compile(r"\bMosheh\b"), "Moshe"),
    (re.compile(r"(?<!\[)\bÁbrahám\b(?!\])"), "Avraham"),
    (re.compile(r"(?<!\[)\bIzráel\b(?!\])"), "Yisrael"),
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
] + RAG_RULES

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
        seg = re.sub(r"\*\*([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű']+)\*\*(-[a-z]+)?\s*\[\1[a-z]*\]", r"**\1**\2", seg)
        seg = re.sub(r"\*\*([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'\-]+)\*\*\s*\(\1\)", r"**\1**", seg)
        seg = re.sub(r"\*\*([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'\-]+)\*\*\s*\(\1,\s*", r"**\1** (", seg)
        seg = re.sub(r"\*\*([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'\-]+)\*\*(-[a-z]+)\*\*", r"**\1**\2", seg)
        seg = seg.replace("****", "**")
        parts[idx] = seg
    updated = "".join(parts)
    if updated != original:
        md_file.write_text(updated, encoding="utf-8")
        changed_files += 1

print(f"Frissített fájlok száma: {changed_files}")
