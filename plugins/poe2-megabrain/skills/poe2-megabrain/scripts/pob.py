#!/usr/bin/env python3
"""Path of Building PoE2 sem interface (Linux, macOS e Windows).

  python pob.py setup [--versao v0.26.0]      instala ou atualiza (ultima versao publicada)
  python pob.py versao                        versao instalada x ultima publicada
  python pob.py <calculo> build.xml [...]     calculos: stats, inspect, items, tree, swap, supports, gem, rank (varias builds)

Pasta: ~/.poe2-megabrain (mude com POE2_HOME). Linux/macOS precisam de git, make e gcc/clang; Windows, so de git.
"""
import ctypes, os, re, shutil, subprocess, sys, urllib.request
from pathlib import Path

HOME = Path(os.environ.get("POE2_HOME") or Path.home() / ".poe2-megabrain")
POB, BIN = HOME / "pob", HOME / "bin"
LUA = Path(__file__).resolve().parent / "lua"
URL = "https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2"
# mesmo commit do LuaJIT que o Dockerfile do PoB usa: as versoes comuns nao aceitam a sintaxe "+=" e "?."
LUAJIT, LUAJIT_COMMIT = "https://github.com/LuaJIT/LuaJIT", "2460b3ff93a1c955de3d62cfc825de7d68dc272e"
UTF8 = "https://github.com/starwing/luautf8"
WIN = os.name == "nt"
CALC = {"stats": "stats", "inspect": "inspect", "items": "compare_items", "tree": "tree", "swap": "swap", "supports": "supports", "gem": "gem", "rank": "rank"}


def git(*a, cwd=None):
    subprocess.run(["git", *a], cwd=cwd, check=True)


def latest():
    # as etiquetas do repositorio incluem versoes do PoE 1 (v2.x): vale o manifesto do ramo publicado
    with urllib.request.urlopen(URL.replace("github.com", "raw.githubusercontent.com") + "/master/manifest.xml", timeout=30) as r:
        return "v" + re.search(r'<Version[^>]*number="([\d.]+)"', r.read(4000).decode("utf8", "replace"))[1]


def installed():
    f = HOME / "versao.txt"
    return f.read_text().strip() if f.exists() else None


def setup(version=None):
    for tool in ["git"] + ([] if WIN else ["make", "cc"]):
        if not shutil.which(tool):
            sys.exit(f"falta o programa '{tool}' neste computador")
    version = version or latest()
    HOME.mkdir(parents=True, exist_ok=True)
    if not (POB / ".git").exists():
        # so codigo e dados: imagens do PoB passam de 400 MB e nao entram na conta
        git("init", "-q", str(POB)); git("remote", "add", "origin", URL, cwd=POB)
        git("config", "remote.origin.promisor", "true", cwd=POB)
        git("config", "remote.origin.partialclonefilter", "blob:none", cwd=POB)
        git("sparse-checkout", "init", "--no-cone", cwd=POB)
        keep = ["/src/", "/runtime/lua/", "/LICENSE.md", "!*.png", "!*.jpg", "!*.webp", "!*.zst", "!*.dds", "!/src/Export/"] + (["/runtime/*.dll"] if WIN else [])
        (POB / ".git/info/sparse-checkout").write_text("\n".join(keep) + "\n")
    git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", f"refs/tags/{version}:refs/tags/{version}", "--force", cwd=POB)
    git("-c", "advice.detachedHead=false", "checkout", "-q", "-f", version, cwd=POB)
    if not (POB / "src/TreeData/1_0").exists():
        sys.exit(f"{version} nao e uma versao de PoE 2 1.0 do Path of Building; nada foi ativado")
    if not WIN and not ((BIN / "luajit").exists() and (BIN / "lua-utf8.so").exists()):
        BIN.mkdir(exist_ok=True)
        tmp = HOME / "build"; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir()
        git("clone", "-q", LUAJIT, str(tmp / "lj")); git("checkout", "-q", LUAJIT_COMMIT, cwd=tmp / "lj")
        git("clone", "-q", "--depth", "1", UTF8, str(tmp / "utf8"))
        env = dict(os.environ)
        mac = sys.platform == "darwin"
        if mac: env.setdefault("MACOSX_DEPLOYMENT_TARGET", "11.0")
        subprocess.run(["make", "-j2"], cwd=tmp / "lj", env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        shared = ["-bundle", "-undefined", "dynamic_lookup"] if mac else ["-shared"]
        subprocess.run(["cc", "-O2", "-fPIC", *shared, f"-I{tmp/'lj/src'}", str(tmp / "utf8/lutf8lib.c"), "-o", str(BIN / "lua-utf8.so")], check=True)
        shutil.copy2(tmp / "lj/src/luajit", BIN / "luajit"); shutil.rmtree(tmp, ignore_errors=True)
    (HOME / "versao.txt").write_text(version)
    print(f"PoB PoE2 {version} pronto em {POB}")


def run(script, args):
    if not (POB / "src/HeadlessWrapper.lua").exists():
        sys.exit("PoB nao instalado. Rode: python pob.py setup")
    args = [os.path.abspath(a) if os.path.exists(a) else a for a in args]  # o diretorio muda logo abaixo
    script = str(LUA / (script + ".lua"))
    if not WIN:
        env = dict(os.environ, LUA_PATH="../runtime/lua/?.lua;../runtime/lua/?/init.lua;;", LUA_CPATH=f"{BIN}/?.so;;")
        env.pop("CI", None)  # com CI ligado o PoB ignora o cache de modificadores
        return subprocess.run([str(BIN / "luajit"), script, *args], cwd=POB / "src", env=env).returncode
    rt = str(POB / "runtime")
    os.add_dll_directory(rt); os.environ["PATH"] = rt + os.pathsep + os.environ["PATH"]; os.chdir(POB / "src")
    L = ctypes.CDLL(os.path.join(rt, "lua51.dll"))
    L.luaL_newstate.restype = ctypes.c_void_p; L.lua_tolstring.restype = ctypes.c_char_p
    st = ctypes.c_void_p(L.luaL_newstate()); L.luaL_openlibs(st)
    q = lambda s: "[==[" + s + "]==]"
    boot = ("package.path='../runtime/lua/?.lua;../runtime/lua/?/init.lua;'..package.path\npackage.cpath='../runtime/?.dll;'..package.cpath\n"
            "arg={" + ",".join(map(q, args)) + "}\nlocal ok,e=xpcall(function() dofile(" + q(script) + ") end,debug.traceback)\n"
            "io.stdout:flush()\nif not ok then error(e,0) end\n")
    if L.luaL_loadstring(st, boot.encode()) or L.lua_pcall(st, 0, 0, 0):
        print((L.lua_tolstring(st, -1, None) or b"?").decode(errors="replace"), file=sys.stderr); return 1
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == "setup": setup(a[a.index("--versao") + 1] if "--versao" in a else None)
    elif a[0] == "versao":
        i, l = installed(), latest(); print(f"instalada: {i} | ultima: {l}" + ("" if i == l else "  -> rode: python pob.py setup"))
    elif a[0] in CALC: sys.exit(run(CALC[a[0]], a[1:]))
    else: sys.exit(__doc__)
