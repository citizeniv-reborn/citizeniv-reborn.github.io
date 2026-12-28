Spawning and game modes
`spawnmanager` puts players into the world, `mapmanager` handles maps and game modes.

## Turn spawning on

```lua
AddEventHandler('onClientMapStart', function()
	exports.spawnmanager:setAutoSpawn(true)
	exports.spawnmanager:forceRespawn()
end)
```

## What maps are for

A map here is not buildings. It is a list of places: where players appear and which cars are parked. It is kept apart from the game mode, so that one mode (a race, a deathmatch) can be played in different places and a map can be changed without touching the scripts.

A server with one mode doesn't need it as a feature, but usually has it anyway: the default server starts `freeroam-map`, and its spawn points and the `onClientMapStart` event are what lets the first spawn happen. If you remove the map, spawn the player yourself:

```lua
-- instead of onClientMapStart and spawn points of a map
AddEventHandler('onClientResourceStart', function(resource)
	if resource ~= GetCurrentResourceName() then return end
	exports.spawnmanager:addSpawnPoint({ x = -238.5, y = 954.0, z = 11.1, heading = 0.0, model = 'ig_brucie' })
	exports.spawnmanager:setAutoSpawn(true)
	exports.spawnmanager:forceRespawn()
end)
```

## A map with spawn points

It is a separate resource:

```lua
-- __resource.lua
resource_type 'map' { gameTypes = { freeroam = true } }
map 'map.lua'
```

```lua
-- map.lua
spawnpoint 'ig_brucie' { -238.511, 954.025, 11.0803 }
spawnpoint 'ig_bulgarin' { x = -310.0, y = 945.6, z = 14.37, heading = 90.0 }

car_generator 'polpatriot' { -309.911, 922.181, 14.2549 }
```

| Word | What it does |
|---|---|
| `spawnpoint 'model' { x, y, z }` | Where a player appears and as whom |
| `car_generator 'model' { x, y, z }` | Where a car is parked. `heading`, `color1` and `color2` are optional |

New buildings and roads are a different matter: see [add a map](add-map.html).

## A game mode

```lua
-- __resource.lua
resource_type 'gametype' { name = 'Racing' }
dependencies { 'spawnmanager', 'mapmanager' }
client_script 'client.lua'
```

One game mode and one map run at a time. When a mode starts, `mapmanager` picks a suitable map.

## When the player appears

```lua
AddEventHandler('playerSpawned', function()
	GiveWeaponToChar(GetPlayerChar(-1), 7, 100)
end)
```

It fires after every respawn, which makes it a good place to hand out equipment.

## Find coordinates

```lua
local x, y, z = GetCharCoordinates(GetPlayerChar(-1))
Citizen.Trace(string.format('%.3f, %.3f, %.3f\n', x, y, z))
```

`Citizen.Trace` writes to the ++F8++ console.
