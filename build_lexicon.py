import os, re, json, unicodedata
from collections import defaultdict, Counter

DOCS_DIR = "docs"
LEXICON_OUT = "docs/assets/lexicon.json"
HEB_CACHE = "data/strongs-hebrew-dictionary.js"
GRK_CACHE = "data/strongs-greek-dictionary.js"

def load_dict(path):
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()
    return json.loads(raw[raw.find("{"):raw.rfind("}") + 1])

def norm_heb(text):
    t = "".join(c for c in unicodedata.normalize("NFD", text.lower().strip()) if unicodedata.category(c) != "Mn")
    t = t.replace("sz", "s").replace("cs", "ch").replace("kh", "k").replace("ch", "h").replace("tz", "ts").replace("c", "ts").replace("j", "y").replace("v", "w")
    return re.sub(r"[^a-z]", "", t)

def norm_grk(text):
    t = "".join(c for c in unicodedata.normalize("NFD", text.lower().strip()) if unicodedata.category(c) != "Mn")
    t = t.replace("ē", "e").replace("ō", "o").replace("ph", "f").replace("ch", "h").replace("th", "t").replace("ps", "p").replace("y", "u")
    return re.sub(r"[^a-z]", "", t)

def build_index(db, norm_fn):
    idx = {}
    for code, entry in db.items():
        defn = (entry.get("strongs_def") or entry.get("kjv_def") or "").strip()
        info = {"s": code, "h": entry.get("lemma", ""), "d": defn[:117] + "..." if len(defn) > 120 else defn}
        for v in [entry.get("xlit", ""), entry.get("translit", ""), entry.get("pron", "")]:
            n = norm_fn(v)
            if n and n not in idx:
                idx[n] = info
    return idx

def build_lexicon():
    hu_defs = json.load(open("data/strongs_hu.json", encoding="utf-8")) if os.path.exists("data/strongs_hu.json") else {}
    heb_idx = build_index(load_dict(HEB_CACHE), norm_heb)
    grk_idx = build_index(load_dict(GRK_CACHE), norm_grk)
    heb_pref = ("va", "ve", "vi", "ha", "he", "ho", "ba", "be", "bi", "la", "le", "li", "ma", "me", "mi", "u", "ki", "el")
    grk_stop = {"ho", "hē", "to", "ton", "tēn", "tou", "tēs", "tō", "tē", "hoi", "hai", "ta", "tous", "tas", "tōn", "tois", "tais", "kai", "de", "gar", "en", "eis", "ek", "apo", "pros", "dia", "kata", "meta", "peri", "epi", "hypo", "hoti", "hina", "alla", "ou", "ouk", "mē"}
    grk_suf = ("stenai", "sthenai", "estai", "tentes", "teis", "omenous", "omenon", "omenoi", "ontes", "onton", "ousin", "etai", "ontai", "esthai", "ein", "sai", "nai", "os", "on", "ou", "oi", "as", "es", "is", "a", "e", "o", "n", "s")

    def match_heb(term):
        for cand in [term] + [p for p in re.split(r"[\s\-]+", term) if len(p) > 1]:
            n = norm_heb(cand)
            if n in heb_idx: return heb_idx[n]
            for pref in heb_pref:
                if n.startswith(pref) and len(n) - len(pref) >= 3 and n[len(pref):] in heb_idx:
                    return heb_idx[n[len(pref):]]
        return None

    def match_grk(term):
        parts = [p for p in re.split(r"[\s\-]+", term) if len(p) > 1 and p.lower() not in grk_stop]
        for cand in parts + [term]:
            n = norm_grk(cand)
            if n in grk_idx: return grk_idx[n]
            for suf in grk_suf:
                if n.endswith(suf) and len(n) - len(suf) >= 3:
                    stem = n[:-len(suf)]
                    cands = [stem + end for end in ("zo", "omai", "ao", "eo", "uo", "os", "on", "e", "a", "")]
                    if len(stem) >= 4:
                        cands.extend([stem + "o", stem[:-1] + "azo", stem[:-1] + "izo", stem[:-1] + "o"])
                    for k in cands:
                        if k in grk_idx:
                            return grk_idx[k]
        return None

    lexicon = defaultdict(lambda: {"c": 0, "t": Counter(), "r": [], "nt": 0, "ot": 0})
    for root, _, files in os.walk(DOCS_DIR):
        for file in sorted(files):
            if not file.endswith(".md") or file in ["index.md", "audit_riport.md", "kontextus_riport.md", "olvasasi-utmutato.md", "tematikus-mutato.md"]: continue
            filepath = os.path.join(root, file)
            rel_no_ext = os.path.relpath(filepath, DOCS_DIR).replace(".md", "").replace(os.sep, "/")
            is_nt = rel_no_ext.startswith("brit-chadashah/")
            with open(filepath, "r", encoding="utf-8") as f:
                for line in f:
                    if line.startswith("### Szövegkritikai"): break
                    vm = re.match(r"\*\*(\d+)\.\*\*", line.strip())
                    if not vm: continue
                    ref = f"{rel_no_ext}:{vm.group(1)}"
                    for m in re.finditer(r"(?:[\(\[]|/\s*gör\.\s*)\*([^*]+)\*", line):
                        term = m.group(1).strip()
                        if len(term) <= 1 or len(term) > 35 or ":" in term or "=" in term or "LXX" in term: continue
                        words = [w for w in re.sub(r"\*\*|\(\*[^*]+\*\)|\[\*[^*]+\*\]|[^\w\sÁÉÍÓÖŐÚÜŰáéíóöőúüű\-]", " ", line[:m.start()]).split() if not w.isdigit()]
                        hu = " ".join(words[-2:]) if len(words) >= 2 else (words[-1] if words else "")
                        lexicon[term]["c"] += 1
                        if is_nt: lexicon[term]["nt"] += 1
                        else: lexicon[term]["ot"] += 1
                        if hu: lexicon[term]["t"][hu] += 1
                        if ref not in lexicon[term]["r"]: lexicon[term]["r"].append(ref)

    strong_groups = defaultdict(lambda: {"c": 0, "t": Counter(), "r": []})
    term_strong = {}
    for term, d in lexicon.items():
        s = (match_grk(term) or match_heb(term)) if d["nt"] >= d["ot"] else (match_heb(term) or match_grk(term))
        if s:
            term_strong[term] = s
            g = strong_groups[s["s"]]
            g["c"] += d["c"]
            g["t"].update(d["t"])
            for r in d["r"]:
                if r not in g["r"]: g["r"].append(r)

    out_db = {}
    for term, d in sorted(lexicon.items(), key=lambda x: x[1]["c"], reverse=True):
        s = term_strong.get(term)
        if s:
            g = strong_groups[s["s"]]
            item = {"c": g["c"], "t": dict(g["t"].most_common(5)), "r": g["r"][:20]}
            item.update(s)
            if s["s"] in hu_defs: item["d"] = hu_defs[s["s"]]
        else:
            item = {"c": d["c"], "t": dict(d["t"].most_common(5)), "r": d["r"][:20]}
        out_db[term] = item

    with open(LEXICON_OUT, "w", encoding="utf-8") as out:
        json.dump(out_db, out, ensure_ascii=False, separators=(",", ":"))
    print(f"Kész! {len(out_db)} kifejezés mentve, ebből {len(term_strong)} Strong-szótőbe vonva!")

if __name__ == "__main__":
    build_lexicon()
