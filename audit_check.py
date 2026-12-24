import re
from pathlib import Path

DOCS_DIR = Path("docs")

CRITICAL_CHECKS = {
    "Duplázott szó zárójelben": re.compile(
        r"\b([A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű'-]+)\s*\(\s*\*?\s*\1\s*\*?\s*\)",
        re.IGNORECASE,
    ),
    "Kevert névátírás": re.compile(
        r"(?<!\[)\b(?:Mattityahu|Izráel|Jézus|Mózes|Ábrahám|Egyiptom|Jeruzsálem|Bammidbar)\b(?!\])"
    ),
    "Eltérő igealak (egyék)": re.compile(
        r"\begyék\b"
    ),
}

PREFIX_CHECK = re.compile(
    r"\(\s*\*?\s*(?:et|veet|veha|mikkol|bechol|uvein|bein|uvinvelatam)[\s-][^)]*\)",
    re.IGNORECASE,
)

def scan_repo():
    crit_hits = []
    pref_hits = []

    for md_file in sorted(DOCS_DIR.rglob("*.md")):
        if md_file.name in ("olvasasi-utmutato.md", "index.md"):
            continue
        lines = md_file.read_text(encoding="utf-8").splitlines()
        for line_num, line in enumerate(lines, start=1):
            for label, pattern in CRITICAL_CHECKS.items():
                for match in pattern.finditer(line):
                    crit_hits.append(f"[{label}] {md_file}:{line_num} -> {match.group(0)}")
            for match in PREFIX_CHECK.finditer(line):
                pref_hits.append(f"{md_file}:{line_num} -> {match.group(0)}")

    Path("riport_kritikus.txt").write_text("\n".join(crit_hits), encoding="utf-8")
    Path("riport_heber_ragok.txt").write_text("\n".join(pref_hits), encoding="utf-8")

    print(f"Kritikus találatok (mentve: riport_kritikus.txt): {len(crit_hits)} db")
    print(f"Ragozott héber előtagok (mentve: riport_heber_ragok.txt): {len(pref_hits)} db\n")
    for hit in crit_hits[:40]:
        print(hit)

if __name__ == "__main__":
    scan_repo()
