#!/usr/bin/env python3
"""Modificadores de waystone: lista, regex para o bau e avaliacao de waystones copiadas (textos em ingles, patch 1.0).
  python waystones.py lista [texto]
  python waystones.py regex --evitar "reflect" --evitar "penetrate" [--raridade 50] [--pack 20] [--drop 50]
  python waystones.py ler waystones.txt [--evitar "..."]      (varias separadas por uma linha =====)
O regex ignora os numeros: exclui qualquer rolagem da linha e e conferido contra todas as outras linhas da tabela."""
import argparse, json, re, sys
from pathlib import Path

D = json.load(open(Path(__file__).resolve().parent.parent / "data/waystones.json", encoding="utf8"))
NUM = re.compile(r"[+\-]?\(?\d[\d.]*(?:\s*[—–-]\s*\d[\d.]*)?\)?")
tpl = lambda s: re.sub(r"\s+", " ", NUM.sub("#", s.lower())).strip()
REWARD = re.compile(r"(found in|rarity of|increased (rare|magic) monsters|pack size|experience|item rarity|effectiveness|rare monsters have)", re.I)
LINES = sorted({l for m in D["mods"] + D["desecrated"] for l in m[1]})


def at_least(n):
    """regex de inteiro >= n (1 a 999)"""
    if n < 10: return rf"([{n}-9]|\d\d+)"
    if n < 100:
        t, u = divmod(n, 10); p = [f"{t}[{u}-9]"] + ([f"[{t+1}-9]\\d"] if t < 9 else [])
        return "(" + "|".join(p + [r"\d\d\d"]) + ")"
    h, r = divmod(n, 100); t, u = divmod(r, 10)
    return "(" + "|".join([f"{h}{t}[{u}-9]"] + ([f"{h}[{t+1}-9]\\d"] if t < 9 else []) + ([f"[{h+1}-9]\\d\\d"] if h < 9 else [])) + ")"


def keys(target, other, mx=16):
    left, out = set(target), []
    while left:
        best = None
        for t in left:
            for piece in t.split("#"):
                for n in range(3, min(mx, len(piece)) + 1):
                    for i in range(len(piece) - n + 1):
                        s = piece[i:i + n]
                        if s != s.strip() or '"' in s or any(s in o for o in other): continue
                        c = {x for x in left if s in x}; sc = (len(c) / (len(s) + 1), -len(s))
                        if not best or sc > best[0]: best = (sc, s, c)
        if not best: sys.exit("sem trecho unico para: " + next(iter(left)))
        out.append(best[1]); left -= best[2]
    return out


def avoid(terms):
    t = {tpl(l) for l in LINES for x in terms if x.lower() in l.lower()}
    for x in terms:
        if not any(x.lower() in l.lower() for l in LINES): sys.exit(f"'{x}' nao aparece em nenhum modificador (veja: waystones.py lista)")
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["lista", "regex", "ler"]); ap.add_argument("arg", nargs="?", default="")
    ap.add_argument("--evitar", action="append", default=[])
    for k in ("raridade", "pack", "drop"): ap.add_argument("--" + k, type=int)
    a = ap.parse_args()
    if a.cmd == "lista":
        seen = set()
        for side, lines, *_ in D["mods"] + [[m[0] + " (desecrated)", m[1]] for m in D["desecrated"]]:
            key = tuple(map(tpl, lines))
            if key in seen or a.arg.lower() not in " ".join(lines).lower(): continue
            seen.add(key); print(f"[{side}] " + " / ".join(NUM.sub("#", l) for l in lines))
        print("penalidade de resistencia por nivel de area: " + ", ".join(f"{l}+: {p}%" for l, p in D["resist_penalty_by_area_level"])); return
    tgt = avoid(a.evitar) if a.evitar else set()
    ks = keys(tgt, {tpl(l) for l in LINES} - tgt) if tgt else []
    if a.cmd == "regex":
        g = ['"!' + "|".join(ks) + '"'] if ks else []
        for v, lab in ((a.raridade, "item rarity"), (a.pack, "monster pack size"), (a.drop, "waystone drop chance")):
            if v: g.append(f'"{lab}.*{at_least(v)}%"')
        rx = " ".join(g)
        if not rx: sys.exit("use --evitar, --raridade, --pack ou --drop")
        wrong = [l for l in LINES if ks and (any(k in tpl(l) for k in ks) != (tpl(l) in tgt))]
        print(rx); print(f"{len(rx)} caracteres" + (" (LIMITE do jogo: 250, reduza a lista)" if len(rx) > 250 else "") + f" | conferido em {len(LINES)} linhas: " + ("ok" if not wrong else "FALHOU " + str(wrong[:3])))
        print("exclui: " + "; ".join(sorted(tgt))); print("teste uma vez no bau antes de confiar; so vale para o cliente em ingles"); return
    for i, b in enumerate(x for x in re.split(r"\n\s*={3,}\s*\n", open(a.arg, encoding="utf8").read()) if x.strip()):
        ls = [l.strip() for l in b.splitlines() if l.strip()]; bad = [l for l in ls if any(k in tpl(l) for k in ks)]
        known = [l for l in ls if tpl(l) in {tpl(x) for x in LINES}]
        print(f"{i+1}. {next((l for l in ls if 'waystone' in l.lower() and ':' not in l), ls[0])} | {'EVITAR: ' + ' / '.join(bad) if bad else 'ok'}")
        for l in known: print("     " + l)
        if not known: print("     nenhuma linha reconhecida (cliente em outro idioma?)")


if __name__ == "__main__": main()
