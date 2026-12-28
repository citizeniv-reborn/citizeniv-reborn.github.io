Player blips
A blip is created once and removed when the player leaves or gets a new ped.

```lua
-- client.lua
local blips = {}     -- player ID -> { blip, ped }

CreateThread(function()
	while true do
		Wait(1000)
		local me = GetPlayerId()

		for i = 0, NetworkGetMaxSlots() - 1 do
			local mine = blips[i]
			local ped = i ~= me and IsNetworkPlayerActive(i) and GetPlayerChar(i) or nil

			if mine and mine.ped ~= ped then
				if DoesBlipExist(mine.blip) then RemoveBlip(mine.blip) end
				blips[i], mine = nil, nil
			end

			if ped and ped ~= 0 and not mine then
				local blip = AddBlipForChar(ped)
				ChangeBlipSprite(blip, 0)
				ChangeBlipScale(blip, 0.9)
				ChangeBlipColour(blip, GetPlayerColour(i))
				ChangeBlipNameFromAscii(blip, GetPlayerName(i))
				blips[i] = { blip = blip, ped = ped }
			end
		end
	end
end)
```

## Why it is written this way

- Once a second is enough, because the blip follows the ped by itself.
- Creating a new blip without removing the old one leaves hundreds of them after half an hour.
- The ped is compared because it changes after a respawn.
