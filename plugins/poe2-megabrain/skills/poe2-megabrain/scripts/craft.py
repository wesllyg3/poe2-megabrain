#!/usr/bin/env python3
"""Modificadores por base e chance de acertar (PoE2 1.0). T1 = melhor.
  python craft.py bases
  python craft.py mods Bows --ilvl 82 [--busca "physical damage"]
  python craft.py chance Bows --ilvl 82 --quero "increased Physical Damage" [--tier 2] [--orbe exalted|greater|perfect]
         [--lado p|s] [--tem "Adds # to # Physical Damage" ...] [--preco 1]
--lado: so prefixo (p) ou sufixo (s), como com os omens Sinistral/Dextral ou quando o outro lado esta cheio.
--tem: modificadores que o item ja tem (a mesma familia nao cai de novo). Cada tentativa = um modificador novo sorteado."""
import argparse, gzip, json, math, re, sys
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "data/mods.json.gz"
PISO = {"exalted": 1, "greater": 35, "perfect": 50}  # nivel minimo do modificador: Exalted, Regal e Chaos
norm = lambda s: re.sub(r"\s+", " ", re.sub(r"[+\-]?\(?[\d.]+(?:\s*[-–—]\s*[\d.]+)?\)?|#", "#", s.lower())).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["bases", "mods", "chance"]); ap.add_argument("base", nargs="?")
    ap.add_argument("--ilvl", type=int, default=82); ap.add_argument("--busca", default=""); ap.add_argument("--quero", action="append", default=[])
    ap.add_argument("--tier", type=int, default=99); ap.add_argument("--orbe", choices=PISO, default="exalted"); ap.add_argument("--lado", choices=["p", "s"])
    ap.add_argument("--tem", action="append", default=[]); ap.add_argument("--preco", type=float)
    a = ap.parse_args(); M = json.load(gzip.open(DB, "rt", encoding="utf8"))["mods"]
    if a.cmd == "bases": print(", ".join(sorted(M))); return
    k = next((x for x in M if x.lower() == (a.base or "").lower()), None)
    if not k: sys.exit("base desconhecida. Opcoes: " + ", ".join(sorted(M)))
    pool = [m for m in M[k] if m[4] <= a.ilvl]
    show = lambda m: f"{'prefixo' if m[0] == 'p' else 'sufixo '} T{m[3]} nv{m[4]:<3} peso {m[5]:<6}{'' if m[6] else '(nao medido) '}{m[7]}"
    bare = lambda t: re.sub(r"[#%+ ]+", " ", norm(t)).strip()
    # se algum modificador e exatamente o texto pedido, vale so ele (senao "Physical Damage" pegaria tambem os hibridos)
    def match(m, t):
        return bare(m[7]) == bare(t) if any(bare(x[7]) == bare(t) for x in M[k]) else bare(t) in bare(m[7])
    if a.cmd == "mods":
        rows = [m for m in pool if match(m, a.busca)]
        for m in sorted(rows, key=lambda m: (m[0], m[1], m[3])): print(show(m))
        print(f"{len(rows)} modificadores em {k} ilvl {a.ilvl}"); return
    if not a.quero: sys.exit("diga o que procura com --quero")
    fam = set()
    for t in a.tem:
        f = {x for m in M[k] if match(m, t) for x in m[1]}
        if not f: sys.exit(f"--tem nao reconhecido em {k}: {t}")
        fam |= f
    el = [m for m in pool if m[4] >= PISO[a.orbe] and m[5] > 0 and not fam & set(m[1]) and (not a.lado or m[0] == a.lado)]
    want = [m for m in el if m[3] <= a.tier and any(match(m, t) for t in a.quero)]
    if not want: sys.exit("nenhum modificador possivel com esse texto, tier, ilvl e orbe (veja: craft.py mods)")
    w = sum(m[5] for m in want); known = sum(m[5] for m in el if m[6]); unk = sum(m[5] for m in el if not m[6])
    print(f"{k} ilvl {a.ilvl} | {a.orbe} (nivel minimo {PISO[a.orbe]}) | conta como acerto:")
    for m in want: print("  " + show(m))
    def line(p, lab):
        n = lambda q: max(1, math.ceil(math.log(1 - q) / math.log(1 - p))) if p < 1 else 1
        print(f"{lab}: {p*100:.3f}% por tentativa | media {1/p:.0f} tentativas | 50%: {n(.5)} | 80%: {n(.8)} | 95%: {n(.95)}" + (f" | orbe na media: {a.preco/p:.0f}" if a.preco else ""))
    if any(not m[6] for m in want):
        line(w / (known + unk), "estimativa"); print("ATENCAO: o peso do proprio modificador procurado nao foi medido: e um palpite, nao use para decidir gasto alto")
    elif unk > .02 * (known + unk):
        # peso real desconhecido: entre quase nunca cair (0) e cair como um modificador comum (1000 por tier)
        line(w / (known + unk), "pessimista"); line(w / known, "otimista  "); print(f"faixa porque {len({m[1][0] for m in el if not m[6]})} familias desta base ainda nao tem peso medido")
    else: line(w / (known + unk), "chance")
    print("obs.: cada tentativa supoe um espaco livre no item; limpar ou repor o item entre tentativas custa a parte e nao esta na conta")


if __name__ == "__main__": main()
