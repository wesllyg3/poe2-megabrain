#!/usr/bin/env python3
"""Tropas e construcoes da liga Conquerors of Wraeclast (dados do jogo, nomes em ingles).
  python liga.py tropas [--faccao Karui|Maraketh|Ezomyte|None] [--busca "Undead"] [--ordem forca|vida|dano|custo|valor]
  python liga.py contra "Beast, Gargantuan" [--faccao Ezomyte]     tropas boas contra essas marcas, e o que cuidar
  python liga.py construcoes Karui                                  custo em Supplies (Mantimentos), o que libera e soma
  python liga.py exercito "10 Ezomyte Soldier, 3 Hedge Knight"      soma forca, vida, dano e ouro
valor = forca por 100 de ouro (so tropas basicas; elite custa a melhoria alem da basica). Tropas sem faccao sao recrutadas na campanha ou em Recruitment Outposts."""
import argparse, json, re, sys
from pathlib import Path

D = json.load(open(Path(__file__).resolve().parent.parent / "data/liga.json", encoding="utf8"))
T, B = D["tropas"], D["construcoes"]
gold = lambda t: t.get("ouro_fortaleza") or t.get("ouro_atlas")
val = lambda t: t.get("forca", 0) / gold(t) * 100 if gold(t) and not t.get("melhoria") else 0
txt = lambda t: " ".join([t["nome"], t["faccao"] or "None", *t["tags"], *t["efeitos"]]).lower()


def show(t):
    c = " / ".join(f"{t[k]} ouro {l}" for k, l in (("ouro_fortaleza", "para melhorar a tropa basica" if t.get("melhoria") else "na fortaleza"), ("ouro_atlas", "no Atlas")) if t.get(k)) or "sem custo listado"
    return (f"{t['nome']} [{t['faccao'] or 'sem faccao'}] {', '.join(t['tags'])} | forca {t.get('forca', '?')} vida {t.get('vida', '?')} dano {t.get('dano', '?')} | {c}"
            + (f" | elite: exige {t['melhoria']}" if t.get("melhoria") else "") + (f"\n    {'; '.join(t['efeitos'])}" if t["efeitos"] else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["tropas", "contra", "construcoes", "exercito"]); ap.add_argument("arg", nargs="?", default="")
    ap.add_argument("--faccao"); ap.add_argument("--busca", default=""); ap.add_argument("--ordem", default="forca", choices=["forca", "vida", "dano", "custo", "valor"])
    a = ap.parse_args(); fac = (a.faccao or "").lower()
    ok = lambda t: not fac or (t["faccao"] or "none").lower() == fac
    if a.cmd == "tropas":
        key = {"custo": lambda t: -(gold(t) or 1e9), "valor": val}.get(a.ordem, lambda t: t.get(a.ordem, 0))
        r = sorted((t for t in T if ok(t) and a.busca.lower() in txt(t)), key=key, reverse=True)
        for t in r: print(show(t))
        print(f"{len(r)} tropas | ouro de antes da 1.0.0c: no endgame, divida por 2"); return
    if a.cmd == "contra":
        for tag in (x.strip() for x in a.arg.split(",") if x.strip()):
            s = re.sub(r"s$", "", tag.lower())
            r = [t for t in T if ok(t) and (t["faccao"] != "Sanguar") and any(re.search(rf"more damage to (troops vulnerable to )?{re.escape(s)}", e.lower()) for e in t["efeitos"])]
            print(f"== contra {tag}")
            for t in sorted(r, key=lambda t: -t.get("forca", 0)): print("  " + show(t).replace("\n", "\n  "))
            if not r: print("  nenhuma tropa com bonus direto")
            if s in ("ranged", "archer"): print("  use escudos (75% menos dano a distancia): " + ", ".join(t["nome"] for t in T if ok(t) and any("from Enemy Ranged" in e for e in t["efeitos"])))
        return
    if a.cmd == "construcoes":
        f = (a.arg or fac).lower(); r = [b for b in B if not f or b["faccao"].lower() == f]
        for b in r: print(f"{b['custo']:>6} Supplies  {b['nome']} [{b['faccao']}]: {b.get('texto', '')}")
        print(f"{len(r)} construcoes, {sum(b['custo'] for b in r)} Supplies no total"); return
    tot = {"forca": 0, "vida": 0, "dano": 0, "ouro": 0}; elite = False
    for q, n in re.findall(r"(\d+)\s*x?\s+([^,]+)", a.arg):
        t = next((t for t in T if t["nome"].lower() == n.strip().lower()), None)
        if not t: sys.exit(f"tropa nao encontrada: {n.strip()} (veja: liga.py tropas --busca ...)")
        for k in ("forca", "vida", "dano"): tot[k] += int(q) * t.get(k, 0)
        tot["ouro"] += int(q) * (gold(t) or 0); elite |= bool(t.get("melhoria"))
    print(" | ".join(f"{k} {v}" for k, v in tot.items()))
    print(f"o ouro acima e de antes da 1.0.0c; no endgame caiu pela metade, cerca de {tot['ouro'] // 2}")
    if elite: print("ha tropa de elite: o ouro dela e so a melhoria, falta somar a tropa basica")
    print("a forca compara com a pedida na Mission; formacao e contras tambem decidem")


if __name__ == "__main__":
    try: main()
    except BrokenPipeError: pass
