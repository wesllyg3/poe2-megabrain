-- Ranks several builds side by side (e.g. the characters of a poe.ninja page).
-- usage: pob.py rank a.xml b.xml ... [--goal balanced|damage|survival] [--skill "Ice Shot"]
-- Uses, for each build, the skill with the highest DPS (or --skill). Scores are relative to this group only.
local pob = dofile((debug.getinfo(1, "S").source:sub(2):gsub("[^/\\]+$", "")) .. "pob.lua")
local pos, opt = pob.start(arg)
local print = pob.print
local goal = opt.goal or "balanced"
local W = assert(({ balanced = { .4, .3, .3 }, damage = { .7, .15, .15 }, survival = { .2, .4, .4 } })[goal], "goal: balanced, damage or survival")
assert(pos[1], "usage: rank a.xml b.xml ...")
local rows, olds, bad = {}, {}, {}
for _, path in ipairs(pos) do
	local ok, err = pcall(function()
		local b = pob.load(path)
		local saved = tonumber(pob.read(path):match('<PlayerStat stat="TotalEHP" value="([^"]+)"'))
		local o0 = b.calcsTab.mainOutput
		local sk
		if opt.skill then pob.selectSkill(b, opt.skill); sk = pob.skillName(b) else sk = pob.bestSkill(b) end
		local o = b.calcsTab.mainOutput
		local low, lowN = math.huge, "?"
		for _, t in ipairs{ "Physical", "Fire", "Cold", "Lightning", "Chaos" } do local v = o[t .. "MaximumHitTaken"]; if v and v < low then low, lowN = v, t end end
		local w = {}
		local old = b.spec.treeVersion ~= "1_0"
		if old then w[#w + 1] = "OLD TREE " .. b.spec.treeVersion .. " (not a current build)" end
		if saved and math.abs((o0.TotalEHP or 0) - saved) > math.max(1, saved * .01) then w[#w + 1] = "EHP differs from the saved value" end
		for _, r in ipairs{ "Fire", "Cold", "Lightning" } do if (o[r .. "Resist"] or 0) < 75 then w[#w + 1] = ("%s res %d"):format(r, o[r .. "Resist"] or 0) end end
		if (o.ChaosResist or 0) < 0 then w[#w + 1] = "Chaos res " .. o.ChaosResist end
		local m = pob.missingAttrs(o); if #m > 0 then w[#w + 1] = "missing " .. table.concat(m, ", ") end
		local un = pob.unmappedSupports(b.calcsTab.mainEnv.player.mainSkill)
		if #un > 0 then local n = {}; for _, u in ipairs(un) do n[#n + 1] = u[1] end; w[#w + 1] = "supports not fully calculated: " .. table.concat(n, ", ") end
		local uq = {}; for _, s in ipairs(b.itemsTab.orderedSlots or {}) do local it = b.itemsTab.items[s.selItemId]; if it and it.rarity == "UNIQUE" and not s.slotName:match("Flask") and not s.slotName:match("Charm") then uq[#uq + 1] = it.title or it.name end end
		local dst = old and olds or rows
		dst[#dst + 1] = { f = path:match("[^/\\]+$"), cls = b.spec.curAscendClassName or "?", lv = b.characterLevel, sk = sk, dps = pob.dps(o), ehp = o.TotalEHP or 0, low = low, lowN = lowN,
			life = o.Life or 0, es = o.EnergyShield or 0, mv = math.floor(((o.EffectiveMovementSpeedMod or 1) - 1) * 100 + .5), w = w, uq = uq, proj = o.ProjectileCount or 1 }
	end)
	if not ok then bad[#bad + 1] = path:match("[^/\\]+$") .. ": " .. tostring(err):match("[^\n]*") end
end
-- builds from before 1.0 do not compete with current ones (unless there is nothing else)
local onlyOld = #rows == 0 and #olds > 0
if onlyOld then rows, olds = olds, {} end
-- log scale: builds differ by orders of magnitude in DPS, and doubling matters more than the absolute gap
local function norm(k)
	local lo, hi = math.huge, -math.huge
	for _, r in ipairs(rows) do local v = math.log(math.max(r[k], 1)); lo, hi = math.min(lo, v), math.max(hi, v) end
	for _, r in ipairs(rows) do r["n" .. k] = hi > lo and (math.log(math.max(r[k], 1)) - lo) / (hi - lo) or 1 end
end
norm("dps"); norm("ehp"); norm("low")
for _, r in ipairs(rows) do r.s = 100 * (W[1] * r.ndps + W[2] * r.nehp + W[3] * r.nlow) end
table.sort(rows, function(a, b) return a.s > b.s end)
print(("goal: %s | score 0-100, relative to these %d builds (DPS %d%%, EHP %d%%, weakest max hit %d%%)"):format(goal, #rows, W[1] * 100, W[2] * 100, W[3] * 100))
for i, r in ipairs(rows) do
	print(("%d. %s | %s lv %d | %s | score %.0f"):format(i, r.f, r.cls, r.lv, r.sk, r.s))
	print(("   DPS %.0f | projectiles %.1f | EHP %.0f | weakest max hit %.0f (%s) | Life %d ES %d | move %+d%%"):format(r.dps, r.proj, r.ehp, r.low, r.lowN, r.life, r.es, r.mv))
	if #r.uq > 0 then print("   uniques: " .. table.concat(r.uq, ", ")) end
	for _, x in ipairs(r.w) do print("   ! " .. x) end
end
for _, r in ipairs(olds) do print(("NOT RANKED %s | %s lv %d | pre-1.0 tree: ask for an updated version"):format(r.f, r.cls, r.lv)) end
if onlyOld then print("WARNING: every build here is from before 1.0") end
for _, b in ipairs(bad) do print("NOT LOADED " .. b) end
