Your first resource
In five minutes you will have a chat command that spawns a car.

## Folder and manifest

Create the folder `resources/mycar` with three files. The first one is `__resource.lua`, with two underscores:

```lua
client_script 'client.lua'
server_script 'server.lua'
```

## The server catches the command

```lua
-- server.lua
AddEventHandler('chatMessage', function(source, name, message)
	local model = message:match('^/car%s+(%w+)$')
	if not model then return end

	CancelEvent()      -- don't show the command in the chat
	TriggerClientEvent('mycar:create', source, model)
end)
```

## The client spawns the car

```lua
-- client.lua
RegisterNetEvent('mycar:create')
AddEventHandler('mycar:create', function(name)
	local model = GetHashKey(name)
	if not IsModelInCdimage(model) then
		TriggerEvent('chatMessage', '', { 255, 80, 80 }, 'No such car: ' .. name)
		return
	end

	RequestModel(model)
	while not HasModelLoaded(model) do
		Wait(0)
	end

	local me = GetPlayerChar(-1)
	local x, y, z = GetCharCoordinates(me)
	local car = CreateCar(model, x, y, z, true)

	SetCarHeading(car, GetCharHeading(me))
	SetCarOnGroundProperly(car)
	WarpCharIntoCar(me, car)

	MarkModelAsNoLongerNeeded(model)
	MarkCarAsNoLongerNeeded(car)
end)
```

## Run it

Add `- mycar` to `AutoStartResources` and restart the server. Then type `/car infernus` in the chat.

## What matters here

- The server can't create a car, so it asks the client to do it through an [event](events.html).
- `RegisterNetEvent` lets the event come from the server. Without it, the client throws the event away.
- A model has to be loaded before it is used. `Wait(0)` inside the loop lets the game draw a frame. Without it, the game freezes.
- `MarkCarAsNoLongerNeeded` lets the game remove the car when nobody needs it. Without it, cars pile up.
