Chat commands
One handler for all commands, with permissions and help.

```lua
-- server.lua
local ADMINS = {
	-- identifiers, not nicknames: the rcon command "status" shows them
}

local function tell(id, text)
	TriggerClientEvent('chatMessage', id, 'Server', { 255, 170, 60 }, text)
end

local function isAdmin(id)
	for _, v in ipairs(GetPlayerIdentifiers(id) or {}) do
		if ADMINS[v] then return true end
	end
	return false
end

local commands = {}

commands.help = function(id)
	tell(id, 'Commands: /help, /me, /kick')
end

commands.me = function(id, args)
	TriggerClientEvent('chatMessage', -1, '', { 200, 160, 255 }, '* ' .. GetPlayerName(id) .. ' ' .. table.concat(args, ' '))
end

commands.kick = function(id, args)
	if not isAdmin(id) then return tell(id, 'You are not allowed to do this') end
	local target = tonumber(args[1])
	if not target or not GetPlayerName(target) then return tell(id, 'Usage: /kick id') end
	DropPlayer(target, 'Kicked by an administrator')
end

AddEventHandler('chatMessage', function(source, name, message)
	if message:sub(1, 1) ~= '/' then return end
	CancelEvent()

	local args = {}
	for word in message:sub(2):gmatch('%S+') do args[#args + 1] = word end
	local command = table.remove(args, 1)
	local run = command and commands[command:lower()]

	if run then run(source, args) else tell(source, 'No such command. Try /help') end
end)
```

Entries in `ADMINS` look like this: `['identifier'] = true`.

!!! warning "If freeroam is running"
    It handles messages with `/` too and answers that it doesn't know the command. Keep one handler per server. The freeroam commands are in `resources/[gamemodes]/freeroam`.
