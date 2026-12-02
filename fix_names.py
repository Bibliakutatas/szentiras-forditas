import re
from pathlib import Path

DOCS_DIR = Path("docs")
EXCLUDE = {"olvasasi-utmutato.md", "index.md", "tematikus-mutato.md"}

REPLACEMENTS = [
    (re.compile(r"\b([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'-]+)\s*\(\s*\*?\s*\1\s*\*?\s*\)", re.IGNORECASE), r"\1"),
    (re.compile(r"\bMattityahu\b"), "Mattitjáhú"),
    (re.compile(r"(?<!\[)\bJézus\b(?!\])"), "Yehoshua"),
    (re.compile(r"(?<!\[)\bMózes\b(?!\])"), "Moshe"),
    (re.compile(r"(?<!\[)\bÁbrahám\b(?!\])"), "Avraham"),
    (re.compile(r"(?<!\[)\bIzráel\b(?!\])"), "Yisrael"),
    (re.compile(r"\b([12])\s*Korinthus\b"), r"\1Korintim"),
]

changed_files = 0
for md_file in sorted(DOCS_DIR.rglob("*.md")):
    if md_file.name in EXCLUDE:
        continue
    original = md_file.read_text(encoding="utf-8")
    updated = original
    for pattern, repl in REPLACEMENTS:
        updated = pattern.sub(repl, updated)
    if updated != original:
        md_file.write_text(updated, encoding="utf-8")
        changed_files += 1

print(f"Frissített fájlok száma: {changed_files}")
