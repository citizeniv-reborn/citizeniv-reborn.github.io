Text and blips
Simple things are easier to draw with the game itself, without HTML.

## A message at the bottom of the screen

```lua
function ShowText(text, time)
	PrintStringWithLiteralStringNow('STRING', text, time or 2000, 1)
end

ShowText('~g~Done.~w~ The car is waiting outside.', 4000)
```

Colours inside the text: `~r~` red, `~g~` green, `~b~` blue, `~y~` yellow, `~w~` white.

## Text anywhere

```lua
CreateThread(function()
	while true do
		Wait(0)
		SetTextScale(0.3, 0.4)
		SetTextColour(255, 255, 255, 255)
		SetTextDropshadow(1, 0, 0, 0, 255)
		DisplayTextWithLiteralString(0.02, 0.5, 'STRING', 'Money: 250')
	end
end)
```

Coordinates go from 0 to 1: `0, 0` is the top left corner, `1, 1` the bottom right. Draw it every frame.

## Chat

```lua
-- on the client, only this player sees it
TriggerEvent('chatMessage', 'Server', { 255, 170, 60 }, 'Hello!')

-- on the server, everybody sees it
TriggerClientEvent('chatMessage', -1, 'Server', { 255, 170, 60 }, 'Hello!')
```

Parts of a message can have [their own colour](colors.html).

## A blip on the map

```lua
local blip = AddBlipForCoord(-238.5, 954.0, 11.0)
ChangeBlipColour(blip, 2)
ChangeBlipNameFromAscii(blip, 'Garage')
```

`RemoveBlip(blip)` removes it. Blips of other players are in the [recipes](blips.html).

!!! note "Non-English letters"
    The game's fonts depend on its language. If you see strange symbols, show the text through [HTML](nui.html).
