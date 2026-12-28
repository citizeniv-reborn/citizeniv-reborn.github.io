Speed and memory
If the game stutters or gets worse after half an hour, one of these is almost always to blame.

## What to check first

| Symptom | Common cause |
|---|---|
| Low FPS from the start | Many threads with `Wait(0)`, heavy work every frame |
| FPS drops over time | Blips, cars, objects or event handlers pile up |
| Cars and people hang in the air | The [list of spawned things](network.html#limits-of-the-game) is full |
| A stutter every few seconds | A large loop without pauses, or frequent large events |
| Everybody lags at once | The server is busy with a heavy calculation |

## Only the necessary every frame

```lua
-- bad: a distance check for every slot in every frame
while true do
	Wait(0)
	for i = 0, NetworkGetMaxSlots() - 1 do checkDistance(i) end
end

-- good: calculate four times a second, draw every frame
local near = {}
CreateThread(function()
	while true do
		Wait(250)
		near = findNear()
	end
end)
CreateThread(function()
	while true do
		Wait(0)
		for _, p in ipairs(near) do drawName(p) end
	end
end)
```

## Clean up after yourself

- You loaded a model: `MarkModelAsNoLongerNeeded`.
- You created a car and no longer need it: `DeleteCar` or `MarkCarAsNoLongerNeeded`.
- A blip isn't needed: `RemoveBlip`.
- A player left: erase his data in `playerDropped`.
- Never call `AddEventHandler` inside another handler or a loop. Every call adds one more handler.

## Save bandwidth

- Don't send events every frame. Two to four times a second is usually enough.
- Don't send what hasn't changed.
- Don't send to everybody (`-1`) what only one needs.

## Find the culprit

Stop resources one at a time with the `stop` command and watch when it gets better. This is faster than reading all the code.
