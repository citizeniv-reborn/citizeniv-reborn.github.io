Saving and web requests
The simplest storage is a file on the server.

## Save and load

```lua
-- server.lua
local FILE = 'money.txt'
local money = {}

local f = io.open(FILE, 'r')
if f then
	for line in f:lines() do
		local key, value = line:match('^(.-)=(%d+)$')
		if key then money[key] = tonumber(value) end
	end
	f:close()
end

local function save()
	local out = io.open(FILE, 'w')
	if not out then return print('Could not write ' .. FILE) end
	for key, value in pairs(money) do
		out:write(key .. '=' .. value .. '\n')
	end
	out:close()
end

local function timer()
	SetTimeout(60000, timer)
	save()
end
SetTimeout(60000, timer)
```

The file appears next to `CitizenMP.Server.exe`.

- Use the player's identifier as the key, not his nickname or ID.
- Save once a minute and when a player leaves, not on every change.
- Keep backups: if the server closes while writing, the file may be cut short.

## Web requests

```lua
PerformHttpRequest('https://example.com/api', function(status, text, headers)
	if status ~= 0 then
		return print('Request failed: ' .. tostring(status))
	end
	print(text)
end, 'GET', '', {})
```

`status` is `0` when everything went well. Otherwise it holds the error code.

The answer comes later, so write everything that depends on it inside the function.
