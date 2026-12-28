How to read natives
The client has more than three thousand natives. Many have never been documented, so it pays to know how to work them out.

## Names

A Lua name is the original name without underscores: `GET_CHAR_COORDINATES` becomes `GetCharCoordinates`. The original name is better for searching the web.

## Parameters

| Parameter | What it is |
|---|---|
| `ped`, `char` | A character, for example `GetPlayerChar(-1)` |
| `player`, `playerIndex` | A player ID |
| `veh`, `car`, `vehicle` | A car |
| `obj` | An object |
| `blip` | A mark on the map |
| `model`, `nameHash` | A model hash, `GetHashKey('name')` |
| `gxtName`, `gxtentry` | Name of a string from the game files. For your own text use `'STRING'` |
| `Unk...` | Nobody knows. Try `0`, `1` or `true` |

## Marks in the list

The code of GTA IV 1.0.7.0 shows which functions are empty and how many parameters each of them reads. That is where these marks come from:

| Mark | Meaning |
|---|---|
| does nothing | The function is empty. It was left over from development or switched off before the release |
| hidden parameters | The game reads more parameters than the client passes. The list shows how to call such a function directly |
| doubtful | Alexander Blade marked it as broken in his list of 2011. It has code, but may do nothing useful or crash the game |

Types of parameters come from the same list and from the code of the game. Descriptions follow from names, parameters and use in scripts, and not all of them were tried in the game. Episodes from Liberty City is a different version of the game, so some functions may behave differently there.

## Several answers

Some natives return several values at once:

```lua
local x, y, z = GetCharCoordinates(ped)
local hour, minute = GetTimeOfDay()
```

## Whole and fractional numbers

Coordinates, angles and speeds have to be fractional: `10.0`, not `10`. The game misreads a whole number, and the character ends up at the centre of the map.

## If the game crashes

Usually a native got a ped or a car that no longer exists. Check first:

```lua
if DoesCharExist(ped) then
	SetCharHealth(ped, 200)
end
```

Natives of GTA V and FiveM don't fit here: their names and parameters are different. More lists are on the [useful links](links.html) page.
