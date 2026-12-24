local GOLDEN_RATIO_FRACTION = 0.6180339887498949

-- The vanilla sprinter percentage is a whole number, so a decimal target is
-- met by alternating between its two neighbouring whole values each minute.
-- Stepping the phase by the golden ratio's fractional part spaces the higher
-- minutes evenly and makes their share equal the target's fractional part.
local percentageForMinute = function(target, minute)
    local whole = math.floor(target)
    local fraction = target - whole
    local phase = (minute * GOLDEN_RATIO_FRACTION) % 1

    if phase < fraction then
        return whole + 1
    end

    return whole
end

local applySprinterPercentage = function()
    local target = SandboxVars.RareSprinters.Percentage

    if target <= 0 then
        return
    end

    local minute = math.floor(getGameTime():getWorldAgeHours() * 60)

    getSandboxOptions():set("ZombieLore.SprinterPercentage", percentageForMinute(target, minute))
end

Events.EveryOneMinute.Add(applySprinterPercentage)
Events.OnInitGlobalModData.Add(applySprinterPercentage)
