Natives of our client
The original client and the game itself don't have these functions. They work in CitizenIV: Reborn only, and new ones will be added here.

@@OWN@@

In the [list of natives](natives.html) they are in the section "Added in our client".

!!! note "If a player has an older client"
    The function doesn't exist there, and calling it stops the script. Check first: `if GetGamePool then`.

## GetGamePool

```lua
local cars = GetGamePool('vehicles')
print('cars around: ' .. #cars)
```

Returns a table with everything of one kind that exists on this computer at the moment. The elements are ordinary handles for other natives.

| Name | What it gives |
|---|---|
| `'peds'` | Characters, players included |
| `'vehicles'` | Vehicles: cars, bikes, boats, helicopters |
| `'objects'` | Objects |

For example, delete all empty wrecks:

```lua
for _, car in ipairs(GetGamePool('vehicles')) do
	if IsCarDead(car) then DeleteCar(car) end
end
```

- Each computer has its own list: it contains only what is near this player.
- To leave players out, check a ped with `IsThisPedAPlayer(ped)`. It works on servers with more than 32 slots too.
- Players who are far away have no character here, so they aren't in the list.
- The list is a picture of one moment. If there is a `Wait` inside the loop, check that the ped or the car still exists.
- Don't call it every frame without need. A few times a second is enough.

## SetIndicatorLight

```lua
SetIndicatorLight(car, 0, true)    -- the left ones blink
SetIndicatorLight(car, 1, true)    -- the right ones too, now it is a hazard light
SetIndicatorLight(car, 0, false)   -- only the right ones are left
```

| `id` | Signals |
|---|---|
| `0` | Both left ones, front and rear |
| `1` | Both right ones, front and rear |

- They blink by themselves until they are turned off. Nothing has to be repeated every frame.
- All players see the same, also those who come near later. No events are needed for it.
- Call it on one computer, for example the driver's. If several do it, nothing breaks.
- A vehicle without turn signals on its model doesn't show anything.

Turn signals on the arrow keys, for the driver:

```lua
CreateThread(function()
	while true do
		Wait(0)
		local ped = GetPlayerChar(-1)
		if IsCharInAnyCar(ped) then
			local car = GetCarCharIsUsing(ped)
			if GetDriverOfCar(car) == ped then
				for id, key in pairs({ [0] = 203, [1] = 205 }) do
					if IsGameKeyboardKeyJustPressed(key) then
						SetIndicatorLight(car, id, not IsIndicatorLightOn(car, id))
					end
				end
			end
		end
	end
end)
```

!!! note "The server has to be updated too"
    The signals are passed on by the `sessionmanager` resource. With an old one they are seen only by the player who turned them on.

## IsIndicatorLightOn

```lua
if IsIndicatorLightOn(car, 0) then
	SetIndicatorLight(car, 0, false)
end
```

Tells whether a script has turned these signals on. The `id` is the same as in `SetIndicatorLight`. Signals of cars driven by the game are not counted.

## SetVehicleSubwoofer

```lua
SetVehicleSubwoofer(car, true)
```

- Players near the car hear its radio, the closer the louder, up to about 90 metres. The bass is stronger, and with closed windows the sound is muffled.
- Everybody hears the station the driver has chosen, with the same song at the same moment. The state is passed on to all players, also to those who come near later.
- It is silent while the engine or the radio is off.
- The game can play 3 different stations at a time, including your own one. A fourth car with another station stays silent until there is room.

Loud speakers on the ++B++ key, for the driver:

```lua
CreateThread(function()
	while true do
		Wait(0)
		if IsGameKeyboardKeyJustPressed(48) then
			local ped = GetPlayerChar(-1)
			if IsCharInAnyCar(ped) then
				local car = GetCarCharIsUsing(ped)
				if GetDriverOfCar(car) == ped then
					SetVehicleSubwoofer(car, not IsVehicleSubwooferOn(car))
				end
			end
		end
	end
end)
```

## IsVehicleSubwooferOn

```lua
if IsVehicleSubwooferOn(car) then
	SetVehicleSubwoofer(car, false)
end
```

Tells whether the speakers of this car are on.

## GetClientVersion

```lua
local version = GetClientVersion and GetClientVersion() or 0
```

The number of the release the player has. More about it in [Updates](updates.html).
