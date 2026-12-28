Quirks of server Lua
The client runs regular Lua 5.3. The server uses NeoLua, which looks the same but behaves differently in places. These cases were met in practice.

## What is different

| Case | What happens | What to write |
|---|---|---|
| `next(t)` after the first entry was removed | Says the table is empty | Check with `for _ in pairs(t) do` |
| `t[key] = nil` when there is no such key | Adds an empty entry that `pairs` returns | Check first: `if t[key] ~= nil then` |
| Whole-number keys of different sizes in one table | An error on access | Use string keys: `t['p' .. id]` |
| Number of handler parameters | Fewer than the event sends is fine. More than it sends, or `...`: the handler doesn't run, the log says `Number of parameters` | Declare no more than the event sends |
| `table.sort` on large tables | Slow | Sort less often, or split into groups |
| `io.open` | Works | You can read and write files of the server |
| `os.time()` | The value can't be sent to a client | `math.floor(os.time())` |
| Numbers in text, when Windows uses a decimal comma | `1.5 .. ''` gives `1,5` and breaks files separated by commas | `(tostring(n):gsub('[,]', function() return '.' end))` |
| `'%%'` in the replacement of `gsub` | Becomes `$` | Use a function that returns the text |
| `io.close(nil)` | An error that stops the handler | Close only a file that has been opened |

## Is the table empty

```lua
local function isEmpty(t)
	for _ in pairs(t) do return false end
	return true
end
```

## Remove safely

```lua
local function forget(t, key)
	if t[key] ~= nil then t[key] = nil end
end

AddEventHandler('playerDropped', function()
	forget(balance, source)
end)
```

## Don't change a table while walking through it

```lua
local old = {}
for id, time in pairs(bans) do
	if time < now then old[#old + 1] = id end
end
for _, id in ipairs(old) do bans[id] = nil end
```

## What the server doesn't have

Game natives, threads and `Wait`. Only the client knows coordinates, health and cars: ask it with an event.
