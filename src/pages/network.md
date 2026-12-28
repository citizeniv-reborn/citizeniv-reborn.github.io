Networked things
Everybody sees a car, but only one player's computer controls it.

## Local and network IDs

Whatever you create gets two numbers. The local one, returned by `CreateCar`, means something only on your computer. The network ID is the same for everyone. Send the network ID in events:

```lua
-- the first player
local net = GetNetworkIdFromVehicle(car)
TriggerServerEvent('garage:lock', net)

-- the others
RegisterNetEvent('garage:lock')
AddEventHandler('garage:lock', function(net)
	if DoesVehicleExistWithNetworkId(net) then
		LockCarDoors(GetVehicleFromNetworkId(net), 2)
	end
end)
```

| What | To a network ID | Back | Does it exist here |
|---|---|---|---|
| Car | `GetNetworkIdFromVehicle` | `GetVehicleFromNetworkId` | `DoesVehicleExistWithNetworkId` |
| Ped | `GetNetworkIdFromPed` | `GetPedFromNetworkId` | `DoesPedExistWithNetworkId` |
| Object | `GetNetworkIdFromObject` | `GetObjectFromNetworkId` | `DoesObjectExistWithNetworkId` |

## Control

Only the player who controls a network ID can change the thing behind it. At first that is whoever created it. If you change somebody else's car, the change is ignored or rolled back. Ask for control:

```lua
local function takeControl(net)
	for i = 1, 50 do
		if HasControlOfNetworkId(net) then return true end
		RequestControlOfNetworkId(net)
		Wait(20)
	end
	return false
end
```

| Function | What it does |
|---|---|
| `RequestControlOfNetworkId(net)` | Tries to get control, returns whether it worked |
| `HasControlOfNetworkId(net)` | Do you control it |
| `DoesPlayerHaveControlOfNetworkId(player, net)` | Does this player control it |
| `SetNetworkIdCanMigrate(net, set)` | Whether control may move to another player |
| `SetNetworkIdExistsOnAllMachines(net, set)` | Whether it exists for all players |
| `SetNetworkIdStopCloning(net, true)` | Stops syncing. The thing stays only with the player who controlled it last, and network functions no longer work for it |

!!! warning "SetNetworkIdCanMigrate(net, false)"
    Control stays with the last owner forever, and `RequestControlOfNetworkId` stops working. Another player at the wheel won't be able to drive such a car.

## Limits of the game

| What | How many |
|---|---|
| Cars in the world at once | 140 |
| Objects in the world at once | 1300, including those of the map |
| Networked things of one player | 200, including the traffic he controls |
| Spawned things one resource can keep track of | 256 |

The last limit causes a well-known bug. A new car or ped is frozen until the ground under it has loaded, and the game unfreezes only what is on the list of its resource. When the list is full, everything new **hangs in the air**. Things that vanished on their own can stay on the list, so on a long session it fills up even if few things exist at a time.

What helps:

- spawn through `exports.fix:SpawnCar`, `SpawnPed` and `SpawnObject`. The work is spread over the `entity1`, `entity2`... resources, and each has a list of its own;
- delete what you don't need with `DeleteCar`, `DeleteChar` and `DeleteObject`;
- restarting a resource empties its list.

## Damage

GTA IV loses part of the damage between players. The `fix` resource notices a hit on the shooter's side and reports it through the server.
