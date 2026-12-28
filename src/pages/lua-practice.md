Practice: a game in the chat
The server thinks of a number, the players guess it. It takes one file and everything from the lessons.

## Prepare the resource

Create the folder `resources/guess` with two files. The first one, `__resource.lua`, says what the resource consists of:

```lua
server_script 'server.lua'
```

The second one, `server.lua`, stays empty for now. Add `- guess` to `AutoStartResources` in `citmp-server.yml`.

## Step 1: answer the player

```lua
AddEventHandler('chatMessage', function(source, name, message)
	if message == '!guess' then
		CancelEvent()      -- don't show the command in the chat
		TriggerClientEvent('chatMessage', source, 'Game', { 255, 200, 60 }, 'Hello, ' .. name)
	end
end)
```

`AddEventHandler` says: when somebody writes in the chat, call this function. It gets the number of the player, his name and the text. `TriggerClientEvent` sends an answer to that player, and the three numbers set the colour.

Start the server, join it and write `!guess`.

## Step 2: think of a number

Replace everything in `server.lua`:

```lua
local secret = math.random(1, 100)

local function say(target, text)
	TriggerClientEvent('chatMessage', target, 'Game', { 255, 200, 60 }, text)
end

AddEventHandler('chatMessage', function(source, name, message)
	local text = message:match('^!guess%s+(%d+)$')
	if not text then return end      -- some other message
	CancelEvent()

	local number = tonumber(text)
	if number < secret then
		say(source, number .. ' is too small')
	elseif number > secret then
		say(source, number .. ' is too big')
	else
		say(-1, name .. ' guessed it: ' .. secret)      -- -1 means everybody
		secret = math.random(1, 100)
	end
end)
```

`match` takes the number out of the text: `%s+` stands for spaces, `(%d+)` for digits. If the message is different, it returns `nil`.

Restart the resource with `restart guess` in [rcon](rcon.html), or restart the server. Now write `!guess 50`.

## Step 3: count the attempts

Every player gets a counter of his own in a table:

```lua
local secret = math.random(1, 100)
local tries = {}      -- number of the player = how many times he tried

local function say(target, text)
	TriggerClientEvent('chatMessage', target, 'Game', { 255, 200, 60 }, text)
end

AddEventHandler('chatMessage', function(source, name, message)
	local text = message:match('^!guess%s+(%d+)$')
	if not text then return end
	CancelEvent()

	tries[source] = (tries[source] or 0) + 1      -- nothing yet counts as 0

	local number = tonumber(text)
	if number < secret then
		say(source, number .. ' is too small')
	elseif number > secret then
		say(source, number .. ' is too big')
	else
		say(-1, name .. ' guessed it: ' .. secret .. ', attempts: ' .. tries[source])
		secret = math.random(1, 100)
		tries = {}
	end
end)

AddEventHandler('playerDropped', function()
	if tries[source] then tries[source] = nil end      -- the player left
end)
```

## Now on your own

- Say it when the number is above 100.
- Add the command `!record` with the best result and its owner.
- Give a hint when the player is within 5 of the number.

After that, make [your first resource](first-resource.html) with a client part: a command that spawns a car.
