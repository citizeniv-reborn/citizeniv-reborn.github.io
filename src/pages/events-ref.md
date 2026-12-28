Ready-made events
Triggered by the client, the server and the default resources. Subscribe with `AddEventHandler`.

## On the server

| Event | Arguments | When |
|---|---|---|
| `playerConnecting` | `name`, `setReason` | A player is connecting. `CancelEvent()` keeps him out |
| `playerActivated` | none | A player has loaded into the game, before the spawn |
| `playerDropped` | `reason` | A player left |
| `chatMessage` | `source`, `name`, `message` | A chat message. Cancel to hide it |
| `rconCommand` | `command`, `args` | An rcon command |
| `onResourceStarting` | `resource` | A resource is about to start. Can be cancelled |
| `onResourceStart` | `resource` | A resource has started |
| `onResourceStop` | `resource` | A resource is stopping |
| `onGameTypeStart`, `onGameTypeStop` | `resource` | A game mode started or stopped |
| `onMapStart`, `onMapStop` | `resource` | A map started or stopped |

In events that come from a player (`playerActivated`, `playerDropped`, everything from `baseevents`), his server ID is in `source`. In `chatMessage` it is the first argument. All the cases are in [who sent it](events.html#who-sent-it).

## On the client

| Event | Arguments | When |
|---|---|---|
| `playerSpawned` | `spawn` | The local player has spawned |
| `onClientResourceStart` | `resource` | A resource has started. Fires for other resources too |
| `onClientResourceStop` | `resource` | A resource is stopping |
| `onClientMapStart`, `onClientMapStop` | `resource` | A map is ready or goes away |
| `onClientGameTypeStart` | `resource` | A game mode is ready |
| `sessionInitialized` | none | The game session is open |
| `chatMessage` | `name`, `color`, `message` | Trigger it yourself to write in the chat |

## From baseevents

They fire on the client and on the server.

| Event | Arguments | When |
|---|---|---|
| `baseevents:enteredVehicle` | `vehicle`, `seat`, `name` | The local player got into a vehicle |
| `baseevents:leftVehicle` | `vehicle`, `seat`, `name` | He got out |
| `baseevents:onPlayerDied` | `id`, `x`, `y`, `z` | He died by himself |
| `baseevents:onPlayerKilled` | `id`, `data` | Another player killed him |
| `baseevents:onPlayerWasted` | `id`, `x`, `y`, `z` | He died in any way |

`id` is the server ID of the one who died. Fields of `data`:

| Field | Meaning |
|---|---|
| `killer` | Server ID of the killer |
| `reason` | What he was killed with, see [weapons](weapons.html) |
| `killerinveh` | Was the killer in a vehicle |
| `killervehseat` | His seat |
| `killervehname` | Name of the vehicle |
| `killerpos` | Coordinates of the killer |

!!! warning "The client reports this"
    On the server, these events come from the player himself. They are fine for statistics. To pay for kills, add a check of your own.

## My own resource has started

```lua
AddEventHandler('onClientResourceStart', function(resource)
	if resource ~= GetCurrentResourceName() then return end
	-- first setup
end)
```
