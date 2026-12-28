Remote console (rcon)
The server window only shows the log. Commands are sent through rcon, also while you are in the game.

## Connect

Use any rcon tool, for example IceCon. Press **Connect**, enter the address with the port and the password from `RconPassword`, then type commands in the field below. The server window shows what they did.

If the tool runs on the same network as the server, use the server's IPv4 address from the `ipconfig` command, not the public one.

## Server commands

| Command | What it does |
|---|---|
| `start name` | Start a resource |
| `stop name` | Stop a resource |
| `restart name` | Restart a resource |
| `refresh` | Find resources added to the folder |

## Commands from default resources

| Command | Resource | What it does |
|---|---|---|
| `say text` | chat | Message to everyone from `console` |
| `tell id text` | chat | Message to one player |
| `status` | rconlog | Players: number, identifiers, name, address, ping |
| `map name` | mapmanager | Change the map |

## Your own command

```lua
-- server.lua
AddEventHandler('rconCommand', function(command, args)
	if command ~= 'kick' then return end
	CancelEvent()          -- tells the server that the command was handled

	local id = tonumber(args[1])
	if not id or not GetPlayerName(id) then
		RconPrint('Usage: kick id reason\n')
		return
	end

	table.remove(args, 1)
	DropPlayer(id, table.concat(args, ' '))
	RconPrint('Done\n')
end)
```

`RconPrint` answers whoever sent the command. A plain `print` only writes to the server log.
