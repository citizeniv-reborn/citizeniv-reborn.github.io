Threads and Wait
A client script shares time with the game. A thread is a function that can pause and continue later.

## Create a thread

```lua
CreateThread(function()
	while true do
		Wait(0)       -- every frame
		-- code
	end
end)
```

The code after `CreateThread` goes on at once, and the thread runs beside it. When its function ends, the thread is gone.

`Wait(ms)` pauses only the current thread. `Wait(0)` continues it on the next frame.

!!! danger "An endless loop without Wait"
    It never gives control back, and the game freezes for good.

## When you can't do without it

The most common case is waiting for a model:

```lua
CreateThread(function()
	local model = GetHashKey('comet')
	RequestModel(model)
	while not HasModelLoaded(model) do
		Wait(0)       -- skip this and the game freezes
	end
	local car = CreateCar(model, x, y, z, true)
end)
```

## How long to wait

| Task | Wait |
|---|---|
| Draw on the screen, catch a key press | `0` |
| Check whether the player got into a car | `100` to `250` |
| Check whether he entered a zone | `250` to `500` |
| Update blips, save something | `1000` and more |

The pause can depend on the situation:

```lua
CreateThread(function()
	while true do
		local x, y, z = GetCharCoordinates(GetPlayerChar(-1))
		local near = GetDistanceBetweenCoords3d(x, y, z, SHOP.x, SHOP.y, SHOP.z) < 30.0

		if near then
			DrawShopMarker()
			Wait(0)
		else
			Wait(500)
		end
	end
end)
```

## Functions

| Function | What it does |
|---|---|
| `CreateThread(f)` | Starts a thread on the nearest frame |
| `Citizen.CreateThreadNow(f)` | Starts it at once, before the next line |
| `Wait(ms)` | Pauses the current thread |
| `GetGameTimer()` | Game time in milliseconds |
| `Citizen.Trace(text)` | Writes to the ++F8++ console, but not to the log |

Event handlers run in a thread too, so `Wait` works in them.

## On the server

The server has no threads and no `Wait`. Use `SetTimeout`:

```lua
local function tick()
	SetTimeout(60000, tick)      -- plan the next run first
	print('A minute has passed')
end
SetTimeout(60000, tick)
```

With the next call planned on the first line, an error further down can't stop the timer forever.
