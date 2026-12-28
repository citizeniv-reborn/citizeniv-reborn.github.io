Cars and peds
Load a model first, and let go of what you have created when it isn't needed.

## Load a model

```lua
local function loadModel(name)
	local model = type(name) == 'number' and name or GetHashKey(name)
	if not IsModelInCdimage(model) then return nil end

	RequestModel(model)
	while not HasModelLoaded(model) do Wait(0) end
	return model
end
```

## A car

```lua
local model = loadModel('banshee')
if model then
	local car = CreateCar(model, x, y, z, true)
	SetCarHeading(car, 90.0)
	ChangeCarColour(car, 0, 0)
	SetCarOnGroundProperly(car)
	MarkModelAsNoLongerNeeded(model)
end
```

All names are in the [vehicle list](vehicles-list.html).

## A ped

```lua
local model = loadModel('ig_brucie')
if model then
	local ped = CreateChar(1, model, x, y, z, true)
	SetCharHeading(ped, 180.0)
	MarkModelAsNoLongerNeeded(model)
end
```

What to do with him next is in [AI and groups](ai.html).

## If a game mode spawns a lot

Use `exports.fix:SpawnCar`, `SpawnPed` and `SpawnObject` instead of the natives. They protect from cars and people that [hang in the air](network.html#limits-of-the-game).

## Let go or delete

| Function | What it does |
|---|---|
| `MarkCarAsNoLongerNeeded(car)` | The game removes the car itself when nobody is near |
| `MarkCharAsNoLongerNeeded(ped)` | The same for a ped |
| `DeleteCar(car)`, `DeleteChar(ped)` | Removes at once |
| `DoesVehicleExist(car)`, `DoesCharExist(ped)` | Check before doing anything |

!!! warning "Don't create it on every client"
    If all players get the event and each creates a car, there will be as many cars as players. Send the event to one of them, and the others will see the result.
