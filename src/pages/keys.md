Keys
There are two ways to notice a press: by key and by action.

## By key

```lua
CreateThread(function()
	while true do
		Wait(0)
		if IsGameKeyboardKeyJustPressed(59) then      -- F1
			openMenu()
		end
	end
end)
```

| Function | When it returns `true` |
|---|---|
| `IsGameKeyboardKeyJustPressed(code)` | Once, at the moment of the press |
| `IsGameKeyboardKeyPressed(code)` | All the time while the key is held |

@@KEYS@@

## By action

`IsControlPressed(0, number)` and `IsControlJustPressed(0, number)` follow an action of the game, such as firing or aiming. They respect changed controls and gamepads.

| Number | Action |
|---|---|
| 4 | Fire |
| 8, 9 | Next and previous weapon |
| 87 | Aim |

These are the numbers used by the `fix` resource.
