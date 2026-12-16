#!/usr/bin/env python3
"""Busca local de mecanicas, mudancas da 1.0, termos, runas, instilling, campanha e craft (textos em ingles).
  python kb.py "deflection evasion" [--tipo liga,endgame,hotfix,anunciado,mecanica,patch1.0,termo,runa,instilling,campanha,craft] [--n 6] [--completo]
  python kb.py pt "Chaos Orb"      nome em portugues no poe2db (precisa de internet)"""
import gzip, html, json, re, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "data/kb.json.gz"
# quando a relevancia empata, regra de mecanica e nota de patch valem mais que glossario
PESO = {"mecanica": 1.3, "patch1.0": 1.2, "craft": 1.1, "liga": 1.5, "endgame": 1.5, "hotfix": 1.4, "anunciado": 1.4}
words = lambda s: re.findall(r"[a-z0-9']+", s.lower())
stem = lambda w: w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w


def pt(name):
    url = "https://poe2db.tw/pt/" + urllib.parse.quote(name.strip().replace(" ", "_").replace("'", ""))
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r: t = r.read(20000).decode("utf8", "replace")
    except urllib.error.URLError as e: sys.exit(f"nao encontrei '{name}' no poe2db em portugues ({e})")
    m = re.search(r"<title>(.*?) - PoE2DB", t, re.S); print(f"{name} = {html.unescape(m[1]).strip() if m else '?'}  ({url})")


def search(q, tipos, n):
    d = json.load(gzip.open(DB, "rt", encoding="utf8")); qs = {stem(w) for w in words(q)} - {"the", "of", "a", "and", "to", "in"}
    out = []
    for doc in d["docs"]:
        if tipos and doc[0] not in tipos: continue
        ti, bo, tg = ({stem(w) for w in words(x)} for x in (doc[1], doc[2], doc[3]))
        hit = sum(1 for w in qs if w in ti or w in bo or w in tg)
        if not hit: continue
        s = (hit / len(qs)) ** 2 * (1 + 3 * len(qs & ti) / max(len(ti), 1) + len(qs & ti) + .7 * len(qs & tg)) * PESO.get(doc[0], 1)
        if doc[1].lower() == q.lower(): s += 10
        out.append((s, doc))
    out.sort(key=lambda x: -x[0]); return d, out[:n]


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == "pt": pt(" ".join(a[1:])); sys.exit()
    opt = lambda k, v: a[a.index(k) + 1] if k in a else v
    q = a[0]; d, r = search(q, set(opt("--tipo", "").split(",")) - {""}, int(opt("--n", 6)))
    print(f"base: patch {d['patch']} (cliente {d['client']}), lida em {d['gerado']}. Confira hotfixes posteriores antes de afirmar numeros.")
    for s, (t, ti, b, _) in r: print(f"\n[{t}] {ti}\n  " + (b if "--completo" in a or len(b) < 1400 else b[:1400] + " ... (--completo mostra o resto)"))
    if not r: print("nada encontrado: tente termos do jogo em ingles")
