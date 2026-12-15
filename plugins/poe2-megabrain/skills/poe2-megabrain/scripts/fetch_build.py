#!/usr/bin/env python3
"""Transforma link ou codigo do Path of Building em XML.
  python fetch_build.py <link pobb.in | link poe.ninja | arquivo .txt com o codigo> saida.xml
Nao cole codigos longos na linha de comando: salve num .txt."""
import base64, os, re, sys, urllib.error, urllib.parse, urllib.request, zlib

MAX = 40_000_000


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (poe2-megabrain)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r: return r.read(MAX).decode("utf8", "replace").strip()
    except urllib.error.HTTPError as e: sys.exit(f"{urllib.parse.urlsplit(url).netloc} respondeu HTTP {e.code}" + (" (perfil privado)" if e.code == 401 else ": acesso automatico bloqueado, veja references/poe-ninja.md" if e.code == 403 else ""))
    except urllib.error.URLError as e: sys.exit(f"sem acesso a {urllib.parse.urlsplit(url).netloc}: {e.reason}. Peca o codigo exportado do PoB.")


def source(s):
    if os.path.isfile(s): return open(s, encoding="utf8").read().strip()
    if not re.match(r"https?://", s): s = "https://" + s
    u = urllib.parse.urlsplit(s); host = (u.hostname or "").removeprefix("www.")
    if host == "pobb.in": return get("https://pobb.in/%s/raw" % u.path.strip("/").split("/")[-1].removesuffix("/raw"))
    if host == "poe.ninja":
        m = re.search(r"/profile/([^/]+)/([^/]+)/character/([^/?#]+)", u.path)
        if m: return get("https://poe.ninja/poe2/pob/raw/profile/code/" + "/".join(urllib.parse.quote(urllib.parse.unquote(g)) for g in m.groups()))
        m = re.search(r"/poe2/pob/([\w-]+)$", u.path)
        if m: return get(f"https://poe.ninja/poe2/pob/raw/{m[1]}")
    sys.exit("link nao reconhecido (aceito pobb.in e poe.ninja)")


if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    code = source(sys.argv[1])
    if code.startswith("<"): xml = code.encode()
    else:
        code = re.sub(r"\s", "", code)
        try:
            d = zlib.decompressobj(); xml = d.decompress(base64.urlsafe_b64decode(code.replace("+", "-").replace("/", "_") + "=" * (-len(code) % 4)), MAX)
        except Exception: sys.exit("isso nao e um codigo valido do Path of Building")
    t = xml.decode("utf8", "replace")
    if "<PathOfBuilding2" not in t: sys.exit("este codigo e do Path of Building do PoE 1" if "<PathOfBuilding" in t else "conteudo nao e uma build do PoB")
    os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True); open(sys.argv[2], "wb").write(xml)
    b = re.search(r"<Build [^>]*>", t)[0]; g = lambda k: (re.search(k + r'="([^"]*)"', b) or ["", "?"])[1]
    trees = sorted(set(re.findall(r'treeVersion="([^"]+)"', t)))
    print(f"salvo: {sys.argv[2]} | {g('ascendClassName')} ({g('className')}) nivel {g('level')} | arvore {', '.join(trees)}")
    if any(x != "1_0" for x in trees): print("AVISO: contem arvore anterior a 1.0; os numeros nao representam o personagem no patch atual ate a arvore ser convertida no PoB.")
