Teleport
Load the destination before you move the player there, or he falls through the map.

```lua
-- client.lua
function Teleport(x, y, z)
	CreateThread(function()
		local ped = GetPlayerChar(-1)
		local car = IsCharInAnyCar(ped) and GetCarCharIsUsing(ped) or nil

		RequestCollisionAtPosn(x, y, z)
		if car then
			FreezeCarPosition(car, true)
			SetCarCoordinates(car, x, y, z)
		else
			FreezeCharPosition(ped, true)
			SetCharCoordinates(ped, x, y, z)
		end

		LoadScene(x, y, z)
		Wait(500)

		if car then
			FreezeCarPosition(car, false)
			SetCarOnGroundProperly(car)
		else
			FreezeCharPosition(ped, false)
		end
	end)
end
```

Pass fractional coordinates. If they may turn out whole, add `0.0001`: some natives misread whole numbers.
