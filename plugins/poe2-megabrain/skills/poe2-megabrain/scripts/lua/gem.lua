-- Looks up gems, uniques and bases in PoB's own data (always the installed patch).
-- usage: pob.py gem "text" [--level 20]
local pob = dofile((debug.getinfo(1, "S").source:sub(2):gsub("[^/\\]+$", "")) .. "pob.lua")
local pos, opt = pob.start(arg)
local print = pob.print
local q = assert(pos[1], 'usage: gem "text"'):lower()
local n = 0
for _, gd in pairs(data.gems) do
	if gd.name and gd.name:lower():find(q, 1, true) and n < 12 then
		n = n + 1
		local ge = gd.grantedEffect
		print(("[%s] %s | tags: %s | Str %s Dex %s Int %s%s"):format(ge.support and "SUPPORT" or "SKILL", gd.name, gd.tagString or "", tostring(gd.reqStr or 0), tostring(gd.reqDex or 0), tostring(gd.reqInt or 0), ge.isLineage and " | LINEAGE" or ""))
		if ge.description then print("   " .. ge.description) end
		-- raw stats: this is where conditions missing from the description show up (e.g. "empowered_skills_...")
		for _, ss in ipairs(ge.statSets or {}) do
			local s = {}
			for _, c in ipairs(ss.constantStats or {}) do s[#s + 1] = c[1] .. "=" .. tostring(c[2]) end
			local lv = ss.levels and (ss.levels[tonumber(opt.level) or 20] or ss.levels[#ss.levels])
			for i, st in ipairs(ss.stats or {}) do s[#s + 1] = st .. "=" .. tostring(lv and lv[i]) end
			print("   raw stats" .. (ss.label and (" (" .. ss.label .. ")") or "") .. ": " .. table.concat(s, ", "))
		end
	end
end
for _, list in pairs(data.uniques) do
	if type(list) == "table" then for _, raw in pairs(list) do
		if type(raw) == "string" and raw:match("^%s*([^\n]+)"):lower():find(q, 1, true) and n < 20 then n = n + 1; print("[UNIQUE] " .. raw:gsub("^%s+", ""):gsub("\n", "\n   ")) end
	end end
end
for name, b in pairs(data.itemBases) do
	if name:lower():find(q, 1, true) and n < 25 then n = n + 1; print(("[BASE] %s | %s | level %s | %s"):format(name, b.type, tostring(b.req and b.req.level or 1), (b.implicit or ""):gsub("\n", " / "))) end
end
if n == 0 then print("nothing found in PoB data for: " .. q) end
