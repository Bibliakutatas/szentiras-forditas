import json, os
import argostranslate.translate

CACHE_FILE = "data/strongs_hu.json"
LEX_FILE = "docs/assets/lexicon.json"

def clean_hu(s):
    for o, n in [("bűnbánatot tart", "visszafordul / szemléletet vált"), ("megtér", "visszafordul"), ("keresztel", "bemerít"), ("egyház", "kihívott közösség")]:
        s = s.replace(o, n)
    return s.strip()

def main():
    hu_db = json.load(open(CACHE_FILE, encoding="utf-8")) if os.path.exists(CACHE_FILE) else {}
    lex = json.load(open(LEX_FILE, encoding="utf-8"))
    todo = {v["s"]: v["d"] for v in lex.values() if v.get("s") and v.get("d") and v["s"] not in hu_db}
    items = list(todo.items())
    print(f"Offline fordítás indul: {len(items)} db (már kész: {len(hu_db)} db)")

    for i, (k, orig) in enumerate(items, 1):
        res = argostranslate.translate.translate(orig, "en", "hu")
        if res:
            hu_db[k] = clean_hu(res)
        if i % 250 == 0:
            json.dump(hu_db, open(CACHE_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            print(f"Haladás: {i}/{len(items)} (összes mentve: {len(hu_db)})")

    json.dump(hu_db, open(CACHE_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"Kész! Összesen {len(hu_db)} magyar Strong-definíció mentve.")

if __name__ == "__main__":
    main()
