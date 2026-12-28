Players and their numbers
Every player has two different numbers, and they are easy to mix up.

## Player ID and server ID

| | Player ID | Server ID |
|---|---|---|
| Used by | Natives on the client | Events and server functions |
| Values | 0 to `NetworkGetMaxSlots() - 1` | 1, 2, 3 and so on |
| Your own | `GetPlayerId()` | `GetPlayerServerId(GetPlayerId())` |
| Convert | `GetPlayerServerId(player)` | `GetPlayerFromServerId(id)`, `-1` if there is no such player |

!!! warning "Send only server IDs"
    Always put the server ID into events. A player ID goes to the next person who joins as soon as the slot is free.

`GetPlayerId()` returns a plain number here, so you can compare it with the loop variable. Older scripts wrap it in `ConvertIntToPlayerindex`, which does no harm.

## Loop over everybody

```lua
for i = 0, NetworkGetMaxSlots() - 1 do
	if IsNetworkPlayerActive(i) then
		local ped = GetPlayerChar(i)
		local x, y, z = GetCharCoordinates(ped)
		-- ...
	end
end
```

The short form is `for _, i in ipairs(GetPlayers()) do`. Older scripts use `for i = 0, 31`, which works on servers with up to 32 slots.

On the server, `GetPlayers()` returns server IDs, and `source` is the server ID of the player who sent the current event.

## Player and ped

A player is a participant, a ped is his body in the world. The ped changes after a respawn or a model change, so don't keep it for long. Your own ped is `GetPlayerChar(-1)`.

| What you need | How |
|---|---|
| Health | `GetCharHealth(ped)` |
| Armour | `GetCharArmour(ped)` |
| Heading | `GetCharHeading(ped)` |
| Is he in a car | `IsCharInAnyCar(ped)` |
| His car | `GetCarCharIsUsing(ped)` |
| Is he dead | `IsPlayerDead(player)` |

## Walking and running

`SetNetworkWalkModeEnabled(set)` changes how movement works:

| Value | Without sprint | With sprint |
|---|---|---|
| `true` | Walks | Jogs |
| `false` | Jogs | Runs |

## Recognise people between visits

The server ID is new after every join, and a nickname can be changed. For saves and permissions use identifiers:

```lua
local ids = GetPlayerIdentifiers(source)
local key = ids and ids[1]
```

!!! danger "Don't give rights by nickname"
    A nickname is typed in the client, and anybody can call himself anything.
