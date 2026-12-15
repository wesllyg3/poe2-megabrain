"""Make a copy of the build XML with changed gems, to measure the effect with stats.lua.
usage: python variant.py build.xml out.xml [--add "Skill=Support"]... [--remove "Skill=Support"]... [--level "Skill=18"]... [--donor dir]
  --add     adds a support to the group whose first gem is Skill
  --remove  removes a support from that group
  --level   sets the level of gem Skill
  --mod     adds a custom modifier line, e.g. --mod "Gain 100% of Damage as Extra Fire Damage"
  --config  sets a PoB config option, e.g. --config sigilOfPowerStages=4 or --config conditionInfusionConsumedRecently=true
  --set     picks the stat set (part) of a gem, e.g. --set "Comet=2" for the infused Comet
  --donor   folder with other builds' XMLs (e.g. from ladder_fetch.py): the gem is copied from there with the right ids.
            Without a donor the gem goes in by name only; check in stats.lua that the number moved (a wrong name is silently ignored)."""
import sys, re, html, glob, os, argparse
ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("dst")
ap.add_argument("--add", action="append", default=[]); ap.add_argument("--remove", action="append", default=[])
ap.add_argument("--level", action="append", default=[]); ap.add_argument("--donor")
for o in ("--mod", "--config", "--set"): ap.add_argument(o, action="append", default=[])
a = ap.parse_args()
x = open(a.src, encoding="utf8").read()
name = lambda gem: html.unescape(re.search(r'nameSpec="([^"]*)"', gem).group(1))
def group(skill):
    for m in re.finditer(r"<Skill [^>]*>.*?</Skill>", x, re.S):
        gems = re.findall(r"<Gem [^>]*/>", m.group(0))
        if gems and name(gems[0]) == skill: return m.group(0)
    sys.exit("group not found (the skill must be the first gem of its group): " + skill)
def donor_gem(n):
    for p in sorted(glob.glob(os.path.join(a.donor or "", "*.xml"))) if a.donor else []:
        for g in re.findall(r"<Gem [^>]*/>", open(p, encoding="utf8", errors="replace").read()):
            if name(g) == n: return g
    if a.donor: print("warning: %s not found in donor builds; adding it by name only" % n)
    return '<Gem enabled="true" level="1" quality="0" count="1" enableGlobal1="true" enableGlobal2="true" nameSpec="%s"/>' % html.escape(n, quote=True)
def split(s): k, v = s.split("=", 1); return k.strip(), v.strip()
for s in a.remove:
    skill, sup = split(s); g = group(skill)
    gems = [e for e in re.findall(r"\s*<Gem [^>]*/>", g) if name(e) == sup]
    if not gems: sys.exit("%s is not in %s" % (sup, skill))
    x = x.replace(g, g.replace(gems[0], "", 1)); print("removed %s from %s" % (sup, skill))
for s in a.add:
    skill, sup = split(s); g = group(skill)
    if any(name(e) == sup for e in re.findall(r"<Gem [^>]*/>", g)): sys.exit("%s is already in %s" % (sup, skill))
    x = x.replace(g, g.replace("</Skill>", "\t" + donor_gem(sup) + "\n\t\t\t</Skill>")); print("added %s to %s" % (sup, skill))
for s in a.level:
    skill, lv = split(s); g = group(skill)
    first = re.search(r"<Gem [^>]*/>", g).group(0)
    old = re.search(r'level="(\d+)"', first).group(1)
    x = x.replace(g, g.replace(first, re.sub(r'level="\d+"', 'level="%d"' % int(lv), first), 1)); print("%s level %s -> %s" % (skill, old, lv))
for s in a.set:
    skill, n = split(s)
    sid = None
    def put(m):
        global sid
        g = m.group(0)
        if name(g) != skill: return g
        sid = re.search(r'skillId="([^"]*)"', g)
        if not sid: sys.exit("gem without skillId, export the build again: " + skill)
        e = '<StatSetIndex grantedEffect="%s" index="%d"/><StatSetCalcsIndex grantedEffect="%s" index="%d"/>' % (sid.group(1), int(n), sid.group(1), int(n))
        return g[:-2] + ">" + e + "</Gem>"
    x = re.sub(r"<Gem [^>]*/>", put, x)
    if not sid: sys.exit("gem not found: " + skill)
    print("%s uses stat set %s" % (skill, n))
new = ""
for s in a.config:
    k, v = split(s)
    kind = "boolean" if v in ("true", "false") else "number" if re.fullmatch(r"-?[\d.]+", v) else "string"
    x = re.sub(r'\s*<Input [^>]*name="%s"[^>]*/>' % re.escape(k), "", x)
    new += '<Input name="%s" %s="%s"/>' % (html.escape(k), kind, html.escape(v)); print("config %s = %s" % (k, v))
if a.mod:
    new += '<CustomModifierBlock enabled="true" title="variant">' + "\n".join(html.escape(m, quote=False) for m in a.mod) + "</CustomModifierBlock>"
    print("custom modifiers:", len(a.mod))
if new:
    if "</ConfigSet>" not in x: sys.exit("this build has no <ConfigSet>; export it again from a current PoB")
    x = x.replace("</ConfigSet>", new + "</ConfigSet>", 1)
open(a.dst, "w", encoding="utf8").write(x)
print("saved", a.dst)
