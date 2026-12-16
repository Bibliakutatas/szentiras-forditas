import os

intro = """# A Bibliát Kutatom – Szöveghű Bibliafordítás (AI Korpusz)

> Zsinórmérték: Kizárólag a leírt Ige (MT + LXX / görög eredeti), dogmatikus sallangok nélkül, Tóra-jogi és szövegkritikai apparátussal.
> Névhasználat: YHWH, Elohim, Yehoshua, Moshe, David, Avraham, Yisrael, Micrayim, Tóra, bemerítkezés, visszafordulás, kihívott közösség.

## Teljes letölthető korpuszfájlok (versek + fejezetvégi elemzések)
- [Tanakh (Ószövetség) teljes korpusz](llms-tanakh.txt)
- [Brit Chadashah (Újszövetség) teljes korpusz](llms-brit-chadashah.txt)
- [Második Szentély-kori iratok (1 Henoch stb.) teljes korpusz](llms-masodik-szentely.txt)
"""
open("docs/llms.txt", "w", encoding="utf-8").write(intro)

for part, out in [("tanakh", "docs/llms-tanakh.txt"), ("brit-chadashah", "docs/llms-brit-chadashah.txt"), ("masodik-szentely", "docs/llms-masodik-szentely.txt")]:
    with open(out, "w", encoding="utf-8") as w:
        for root, _, files in sorted(os.walk("docs/" + part)):
            for f in sorted(files):
                if f.endswith(".md"):
                    p = os.path.join(root, f)
                    w.write(f"\n\n---\n### FORRÁS: {p}\n---\n\n")
                    w.write(open(p, encoding="utf-8").read())
print("AI korpuszfajlok (llms.txt, llms-tanakh.txt, llms-brit-chadashah.txt) kesz!")
