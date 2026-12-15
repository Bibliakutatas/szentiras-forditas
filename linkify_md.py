import json, re, os
from pathlib import Path

m = json.loads(Path("book_map.json").read_text())
alias = {"daniel":"daniel","1tesalonikim":"tesalonikim-alef","2tesalonikim":"tesalonikim-bet","1thesszalonika":"tesalonikim-alef","2thesszalonika":"tesalonikim-bet","1kefa":"kefa-alef","2kefa":"kefa-bet","1peter":"kefa-alef","2peter":"kefa-bet","mattitjahu":"mattitjahu","qohelet":"qohelet","1shmuel":"shmuel-alef","2shmuel":"shmuel-bet","1melakhim":"melakhim-alef","2melakhim":"melakhim-bet","1divre hajamim":"1divre-hajamim","2divre hajamim":"2divre-hajamim","chazon yochanan":"chazon","máté":"mattitjahu","márk":"markus","lukács":"lukas","jános":"yochanan","róma":"romiyim","1korinthus":"korintim-alef","2korinthus":"korintim-bet","1korintim":"korintim-alef","2korintim":"korintim-bet","zsidók":"ivrim","jakab":"yaakov","yeshayahu":"jeshajahu","yirmeyahu":"jirmijahu","yechezkel":"jechezkel","iyov":"ijjov","yoel":"joel","yonah":"jonah","1henoch":"henoch-alef","1 henoch":"henoch-alef","jubileumok":"jubileumok","ben sira":"ben-sira","sirák":"ben-sira","1makkabeusok":"makkabeusok-alef","1 makkabeusok":"makkabeusok-alef","jelenések":"chazon","1mózes":"bereshit","2mózes":"shemot","3mózes":"vayikra","4mózes":"bemidbar","5mózes":"devarim","józsué":"yehoshua","bírák":"shofetim","1sámuel":"shmuel-alef","2sámuel":"shmuel-bet","1királyok":"melakhim-alef","2királyok":"melakhim-bet","ézsaiás":"jeshajahu","jeremiás":"jirmijahu","ezékiel":"jechezkel","zsoltárok":"tehillim","példabeszédek":"mishle","dániel":"daniel","malakiás":"malakhi","zakariás":"zekharjah"}
for k in list(m.keys()): alias[k.replace("-"," ")] = k; alias[k] = k
names = "|".join(sorted(map(re.escape, alias.keys()), key=len, reverse=True))
pat = re.compile(rf"(?<!\[)\b({names})(?:\s*\([^)]+\))?\s+(\d+)[:,](\d+)(?:[–-]\d+)?\b(?!\])", re.I)

cnt = 0
for md in sorted(Path("docs").rglob("*.md")):
    if md.name in {"olvasasi-utmutato.md","tematikus-mutato.md"}: continue
    txt = md.read_text(encoding="utf-8")
    def rep(x):
        global cnt
        b = alias.get(x.group(1).lower().replace("'","").replace("á","a").replace("é","e").replace("í","i").replace("ó","o").replace("ö","o").replace("ő","o").replace("ú","u").replace("ü","u").replace("ű","u"), alias.get(x.group(1).lower()))
        if not b or b not in m: return x.group(0)
        ch = x.group(2).zfill(2) if b not in {"ovadjah","filemon","yochanan-bet","yochanan-gimel","yehudah"} else "01"
        target = Path("docs") / m[b] / f"{ch}.md"
        if not target.exists(): return x.group(0)
        cnt += 1
        rel = os.path.relpath(target, md.parent)
        return f"[{x.group(0)}]({rel}#v-{x.group(3)})"
    ntxt = re.sub(r"(\[[^\]]+\]\([^)]+\))", lambda m0: m0.group(1), txt)
    parts = re.split(r"(\[[^\]]+\]\([^)]+\))", txt)
    parts[0::2] = [pat.sub(rep, p) for p in parts[0::2]]
    ntxt = "".join(parts)
    if ntxt != txt: md.write_text(ntxt, encoding="utf-8")
print("Belinkelt hivatkozasok:", cnt)
