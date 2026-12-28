Exports
An export lets other resources call your client function and get an answer.

## Offer a function

```lua
-- __resource.lua
export 'getMoney'
```

```lua
-- client.lua: the function has to be global, without local
function getMoney()
	return money
end
```

## Call it

```lua
exports.bank:openMenu()
exports.bank:pay(250)
local money = exports.bank:getMoney()
```

If the resource name has a hyphen: `exports['my-bank']:getMoney()`.

!!! note "Use the colon"
    Write `exports.bank:pay(5)`. With a dot, the first argument is lost.

## If the resource is missing

Calling a missing export raises `No such export`. Add the resource to `dependencies`, or wrap the call:

```lua
local ok, money = pcall(function() return exports.bank:getMoney() end)
```

## On the server

In the default build, exports work only on the client. Server resources use [events](events.html), and an answer can come through a function:

```lua
-- the bank resource
AddEventHandler('bank:get', function(id, reply)
	reply(balance[id] or 0)
end)

-- another resource
TriggerEvent('bank:get', source, function(money)
	Citizen.Trace('Money: ' .. money .. '\n')
end)
```

## Useful exports you already have

| Call | What it does |
|---|---|
| `exports.spawnmanager:setAutoSpawn(true)` | Respawn the player automatically |
| `exports.spawnmanager:forceRespawn()` | Respawn now |
| `exports.spawnmanager:addSpawnPoint{...}` | Add a spawn point |
| `exports.spawnmanager:setAutoSpawnCallback(f)` | Respawn with your own function |
| `exports.fix:SpawnCar(model, x, y, z, heading)` | Spawn a car that won't freeze in the air |
