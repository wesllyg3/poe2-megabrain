-- For a skill: what each current support is worth, and the best support for each slot (by DPS).
-- usage: pob.py supports build.xml [--skill "Ice Shot"] [--top 15] [--lineage yes]
-- Supports PoB cannot value (utility, partly mapped) are listed apart: 0% there does not mean useless.
local pob = dofile((debug.getinfo(1, "S").source:sub(2):gsub("[^/\\]+$", "")) .. "pob.lua")
local pos, opt = pob.start(arg)
local print = pob.print
local build = pob.load(assert(pos[1], "usage: supports build.xml [--skill name]"))
if opt.skill then pob.selectSkill(build, opt.skill) end
local top = tonumber(opt.top) or 15
local group = build.skillsTab.socketGroupList[build.mainSocketGroup]
local function calc() return (build.calcsTab:GetMiscCalculator())() end
local base = calc(); local bd = pob.dps(base)
assert(bd > 0, "PoB shows 0 DPS for " .. pob.skillName(build) .. "; choose another with --skill")
local main = build.calcsTab.mainEnv.player.mainSkill
print(("skill %s | DPS %.0f | EHP %.0f"):format(pob.skillName(build), bd, base.TotalEHP or 0))
print("\n== current supports (effect of removing)")
local slots, have = {}, {}
for i, g in ipairs(group.gemList) do
	local ge = g.gemData and g.gemData.grantedEffect
	if ge and ge.support then
		slots[#slots + 1] = i; have[g.gemData.name] = true
		g.enabled = false; local o = calc(); g.enabled = true
		print(("   %-28s DPS %+.1f%% | EHP %+.1f%%"):format(g.gemData.name, (pob.dps(o) / bd - 1) * 100, ((o.TotalEHP or 0) / math.max(base.TotalEHP or 1, 1) - 1) * 100))
	end
end
for _, u in ipairs(pob.unmappedSupports(main)) do print("   not (fully) calculated: " .. u[1] .. " [" .. table.concat(u[2], ", ") .. "]") end
-- family of a support: "Ice Bite II" -> "Ice Bite" (tiers of one family do not go together)
local function fam(n) return (n:gsub(" [IV]+$", "")) end
local famHave = {}; for n in pairs(have) do famHave[fam(n)] = true end
-- compatible candidates: highest tier per family
local cand = {}
for _, gd in pairs(build.data.gems) do
	local ge = gd.grantedEffect
	if ge and ge.support and not ge.legacy and not ge.hidden and (opt.lineage or not ge.isLineage) and not famHave[fam(gd.name)] and calcLib.canGrantedEffectSupportActiveSkill(ge, main) then
		local f, c = fam(gd.name), nil
		c = cand[f]
		if not c or #gd.name > #c.name then cand[f] = gd end
	end
end
local function try(i, gd)
	local old = group.gemList[i]
	group.gemList[i] = { level = gd.naturalMaxLevel or 1, quality = 0, count = 1, enabled = true, enableGlobal1 = true, enableGlobal2 = true,
		gemId = gd.id, nameSpec = gd.name, skillId = gd.grantedEffectId, gemData = gd, corrupted = false, corruptLevel = 0 }
	local ok, o = pcall(calc); group.gemList[i] = old
	return ok and o or nil
end
local names = {}; for f in pairs(cand) do names[#names + 1] = f end; table.sort(names)
local free = #group.gemList + 1
print(("\n== extra support (value of adding each of %d compatible families to the current setup)"):format(#names))
local rows = {}
for _, f in ipairs(names) do
	local o = try(free, cand[f])
	if o then rows[#rows + 1] = { gd = cand[f], g = pob.dps(o) / bd - 1, e = (o.TotalEHP or 0) / math.max(base.TotalEHP or 1, 1) - 1, o = o } end
end
table.sort(rows, function(a, b) if a.g ~= b.g then return a.g > b.g end return a.gd.name < b.gd.name end)
for i = 1, math.min(top, #rows) do local r = rows[i]
	print(("   %-28s DPS %+.1f%% | EHP %+.1f%% | mana %.0f -> %.0f%s"):format(r.gd.name, r.g * 100, r.e * 100, base.ManaCost or 0, r.o.ManaCost or 0, #pob.missingAttrs(r.o, base) > 0 and " | missing " .. table.concat(pob.missingAttrs(r.o, base), ", ") or ""))
end
print("\n== best swaps (current -> new, same number of supports)")
local sw = {}
for _, i in ipairs(slots) do
	for k = 1, math.min(12, #rows) do
		local o = try(i, rows[k].gd)
		if o and pob.dps(o) > bd * 1.005 then sw[#sw + 1] = { a = group.gemList[i].gemData.name, b = rows[k].gd.name, g = pob.dps(o) / bd - 1, o = o } end
	end
end
table.sort(sw, function(a, b) return a.g > b.g end)
for i = 1, math.min(top, #sw) do local s = sw[i]
	print(("   %-26s -> %-26s DPS %+.1f%% | EHP %+.1f%% | mana %.0f%s"):format(s.a, s.b, s.g * 100, ((s.o.TotalEHP or 0) / math.max(base.TotalEHP or 1, 1) - 1) * 100, s.o.ManaCost or 0, #pob.missingAttrs(s.o, base) > 0 and " | missing " .. table.concat(pob.missingAttrs(s.o, base), ", ") or ""))
end
if #sw == 0 then print("   none above +0.5%") end
