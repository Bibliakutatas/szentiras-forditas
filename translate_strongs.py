import json, time, urllib.request, urllib.parse, os

CACHE_FILE = "data/strongs_hu.json"
LEX_FILE = "docs/assets/lexicon.json"

def gtrans(text):
    url = "https://googleapis.com" + urllib.parse.quote(text)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.loads(r.read().decode("utf-8"))
    return "".join(seg[0] for seg in data[0] if seg and seg[0])

def clean_hu(s):
    for o, n in [("bűnbánatot tart", "visszafordul / szemléletet vált"), ("megtér", "visszafordul"), ("keresztel", "bemerít"), ("egyház", "kihívott közösség")]:
        s = s.replace(o, n)
    return s.strip()

def main():
    hu_db = json.load(open(CACHE_FILE, encoding="utf-8")) if os.path.exists(CACHE_FILE) else {}
    lex = json.load(open(LEX_FILE, encoding="utf-8"))
    todo = {}
    for v in lex.values():
        c, d = v.get("s"), v.get("d")
        if c and d and c not in hu_db:
            todo[c] = d

    items = list(todo.items())
    print(f"Fordítandó egyedi Strong-definíciók: {len(items)} db")
    for i in range(0, len(items), 30):
        batch = items[i:i+30]
        joined = "\n".join(f"[{k}] {v.replace(chr(10), ' ')}" for k, v in batch)
        try:
            res = gtrans(joined)
            lines = {m.split("]", 1)[0][1:]: m.split("]", 1)[1].strip() for m in res.splitlines() if m.startswith("[") and "]" in m}
            for k, orig in batch:
                val = lines.get(k) or gtrans(orig)
                if val: hu_db[k] = clean_hu(val)
        except Exception:
            for k, orig in batch:
                try:
                    val = gtrans(orig)
                    if val: hu_db[k] = clean_hu(val)
                except Exception: pass
        if (i // 30) % 10 == 0:
            json.dump(hu_db, open(CACHE_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            print(f"Haladás: {min(i+30, len(items))}/{len(items)} (mentve: {len(hu_db)})")
        time.sleep(0.2)

    json.dump(hu_db, open(CACHE_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"Kész! Összesen {len(hu_db)} magyar Strong-definíció mentve: {CACHE_FILE}")

if __name__ == "__main__":
    main()
