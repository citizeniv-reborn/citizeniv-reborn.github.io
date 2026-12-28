Events
Resources talk to each other through events. So do the client and the server.

## Three directions

| From and to | Function | Who allows it |
|---|---|---|
| The same side: called on the client it works on this client, called on the server it works on the server | `TriggerEvent(name, ...)` | Not needed |
| Client to server | `TriggerServerEvent(name, ...)` | `RegisterServerEvent(name)` on the server |
| Server to client | `TriggerClientEvent(name, target, ...)` | `RegisterNetEvent(name)` on the client |

`target` is the server ID of the player who gets the event. To answer the one who has just sent you an event, use `source`. `-1` sends to everyone.

## There and back

```lua
-- client.lua
TriggerServerEvent('bank:balance')

RegisterNetEvent('bank:show')
AddEventHandler('bank:show', function(money)
	TriggerEvent('chatMessage', 'Bank', { 90, 200, 120 }, 'Balance: ' .. money)
end)
```

```lua
-- server.lua
local balance = {}

RegisterServerEvent('bank:balance')
AddEventHandler('bank:balance', function()
	local id = source
	TriggerClientEvent('bank:show', id, balance[id] or 0)
end)
```

## Who sent it

In a server handler, `source` is the server ID of the player whose client sent the event. You don't declare it and the client doesn't send it: the server sets it by itself, so it can't be faked. It changes with every event, so save it at the very beginning:

```lua
AddEventHandler('shop:buy', function()
	local id = source
	SetTimeout(1000, function()
		TriggerClientEvent('shop:ready', id)
	end)
end)
```

## What source is equal to

| Where | Value of `source` |
|---|---|
| Event sent by a client with `TriggerServerEvent` | Server ID of this player |
| `playerActivated`, `playerDropped` | Server ID of this player |
| `playerConnecting` | `0`: the player has no number yet |
| Event triggered on the server with `TriggerEvent`, `SetTimeout`, `onResourceStart`, `rconCommand` | `-1`: nobody sent it |
| `chatMessage` | Also `-1`. The number of the player comes as the first argument, that's why it is usually called `source` too |

!!! warning "TriggerEvent changes source"
    After `TriggerEvent` inside a handler, `source` is already `-1`. One more reason to write `local id = source` in the first line.

## Don't trust the client

A player can send any registered event with any values. Check them on the server:

```lua
local PRICE = { bread = 5, water = 3 }

RegisterServerEvent('shop:buy')
AddEventHandler('shop:buy', function(item, count)
	local id = source
	local price = PRICE[item]
	if not price then return end                          -- no such item
	if type(count) ~= 'number' or count < 1 or count > 100 then return end
	count = math.floor(count)

	local cost = price * count                            -- the server decides the price
	if (balance[id] or 0) < cost then return end
	balance[id] = balance[id] - cost
end)
```

Never send a price, a reward or admin rights from the client. Send only the wish, and let the server decide.

## Cancel an event

```lua
AddEventHandler('chatMessage', function(source, name, message)
	if message:find('bad word', 1, true) then
		CancelEvent()
	end
end)
```

`CancelEvent()` asks to skip the default action. Whoever triggered the event checks it with `WasEventCanceled()`.

## Names

Event names are shared by all resources. Put the resource name first: `bank:show`, not `show`.

Ready-made events are in the [reference](events-ref.html).
