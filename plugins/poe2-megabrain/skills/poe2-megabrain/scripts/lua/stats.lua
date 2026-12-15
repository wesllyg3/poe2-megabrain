-- Main numbers of one or more builds; every build after the first is compared with the first.
-- usage: pob.py stats build.xml [variant.xml ...] [--skill "Ice Shot"] [--items items.txt --item "name" --slot "Weapon 1"]
local pob = dofile((debug.getinfo(1, "S").source:sub(2):gsub("[^/\\]+$", "")) .. "pob.lua")
local pos, opt = pob.start(arg)
local print = pob.print
assert(pos[1], "usage: stats build.xml [variant.xml ...]")
local base
for _, path in ipairs(pos) do
	local xml = pob.read(path)
	local build = pob.load(path)
	if opt.skill then pob.selectSkill(build, opt.skill) end
	local item = pob.loadItem(opt.items, opt.item)
	local o = pob.calculator(build, item, opt.slot)()
	local function pct(k) local a, b = o[k] or 0, base and base[k]; return (b and b ~= 0) and (" (%+.1f%%)"):format((a / b - 1) * 100) or "" end
	print(("== %s | level %d | skill %s%s | tree %s"):format(path:match("[^/\\]+$"), build.characterLevel, pob.skillName(build), item and (" | " .. (opt.slot or "Weapon 1") .. " = " .. item.name) or "", tostring(build.spec.treeVersion)))
	local dps = pob.dps(o)
	print(("   DPS %.0f%s | projectiles %.2f | uses/s %.2f | crit %.1f%% | mana cost %.0f%s")
		:format(dps, base and (" (%+.1f%%)"):format((dps / math.max(pob.dps(base), 1e-9) - 1) * 100) or "", o.ProjectileCount or 1, o.Speed or 0, o.CritChance or 0, o.ManaCost or 0, o.Minion and " | MINION DPS" or ""))
	if (o.TotalDotDPS or 0) > dps * .02 then print(("   of which damage over time: %.0f"):format(o.TotalDotDPS)) end
	if dps == 0 then print("   NOTE: DPS 0 means PoB has no hit damage for this skill (buff, trigger, unselected minion...). Pick the damage skill with --skill.") end
	print(("   EHP %.0f%s | Life %d%s | ES %d | Mana %d | Spirit %d (free %d) | Evasion %d | Armour %d | Block %d%%")
		:format(o.TotalEHP or 0, pct("TotalEHP"), o.Life or 0, pct("Life"), o.EnergyShield or 0, o.Mana or 0, o.Spirit or 0, o.SpiritUnreserved or 0, o.Evasion or 0, o.Armour or 0, o.EffectiveBlockChance or o.BlockChance or 0))
	local mh, low, lowName = {}, math.huge, ""
	for _, t in ipairs{ "Physical", "Fire", "Cold", "Lightning", "Chaos" } do
		local v = o[t .. "MaximumHitTaken"]
		if v then mh[#mh + 1] = ("%s %.0f"):format(t, v); if v < low then low, lowName = v, t end end
	end
	print("   max hit taken: " .. table.concat(mh, " | ") .. " -> weakest: " .. lowName)
	print(("   res Fire %d Cold %d Lightning %d Chaos %d | Str %d/%d Dex %d/%d Int %d/%d (has/needs)")
		:format(o.FireResist or 0, o.ColdResist or 0, o.LightningResist or 0, o.ChaosResist or 0, o.Str or 0, o.ReqStr or 0, o.Dex or 0, o.ReqDex or 0, o.Int or 0, o.ReqInt or 0))
	local miss = pob.missingAttrs(o)
	if #miss > 0 then print("   WARNING attribute below requirement: " .. table.concat(miss, ", ")) end
	for _, u in ipairs(pob.unmappedSupports(build.calcsTab.mainEnv.player.mainSkill)) do print("   not (fully) calculated, support " .. u[1] .. ": " .. table.concat(u[2], ", ")) end
	if not base and not item and not opt.skill then -- variants carry the saved numbers of the original
		for _, k in ipairs{ "TotalDPS", "TotalEHP", "Life" } do
			local v = tonumber(xml:match('<PlayerStat stat="' .. k .. '" value="([^"]+)"'))
			if v then
				local same = math.abs((o[k] or 0) - v) <= math.max(1, math.abs(v) * 0.001)
				print(("   check %s: saved %.0f | calculated %.0f | %s"):format(k, v, o[k] or 0, same and "OK" or "DIFFERENT (see 'Conferência' in references/builds.md)"))
			end
		end
	end
	base = base or o
end
