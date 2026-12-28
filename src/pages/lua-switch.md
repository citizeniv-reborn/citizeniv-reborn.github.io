Lua for programmers
If you know JavaScript, Python, C# or anything similar, this page is enough to start writing.

## At a glance

| Topic | In Lua |
|---|---|
| Blocks | `if x then ... end`, `for ... do ... end`, no braces |
| Semicolons and indents | Not needed, they mean nothing |
| Comments | `-- line`, `--[[ several lines ]]` |
| Not equal | `~=` |
| Logic | `and`, `or`, `not` |
| Joining strings | `..` |
| Length | `#list`, `#text` |
| No value | `nil` |
| `+=`, `++` | None, write `i = i + 1` |
| `continue` | None, use `goto` or turn the condition around |
| `switch` | None, use `elseif` or a table of functions |
| Array, object, map | All of them are a table |

## What trips people up

**Variables are global by default.** Write `local` before each one. Files of one resource share their globals.

**Lists start from 1.** `t[0]` works, but `#` and `ipairs` don't see it.

**`0` and `''` are true.** Only `nil` and `false` are false.

**`#` doesn't like gaps.** If a list has a `nil` in the middle, its length is unpredictable. Remove items with `table.remove`.

**Division gives a fraction.** `6 / 2` is `3.0`, whole division is `6 // 2`.

**Assigning `nil` deletes a key.** There is no separate command for that. The server has [an exception](server-lua.html).

**Different types aren't equal.** `'1' == 1` is false, and comparing them with `<` is an error.

## Tables

```lua
local list = { 'a', 'b', 'c' }
local map = { name = 'Niko', ['two words'] = true }

for i, v in ipairs(list) do print(i, v) end      -- in order
for k, v in pairs(map) do print(k, v) end        -- in any order
```

Tables are passed by reference. `==` compares references, not contents.

## Functions

```lua
local function divide(a, b)
	if b == 0 then return nil, 'division by zero' end
	return a / b
end

local result, err = divide(1, 0)
print(result, err)

local function log(...)
	print(select('#', ...), ...)
end
log('a', 'b')
```

There can be several answers. Missing arguments become `nil`, extra ones are dropped, and there are no default values: write `count = count or 1`.

Functions are ordinary values with closures, so callbacks work the way you are used to.

## The conditional operator

```lua
local alive = true
local text = alive and 'alive' or 'dead'
```

It fails if the middle value is `false` or `nil`.

## Methods and classes

`obj:method(x)` is short for `obj.method(obj, x)`. Classes are made with metatables:

```lua
local Account = {}
Account.__index = Account

function Account.new(money)
	return setmetatable({ money = money }, Account)
end

function Account:pay(sum)
	if self.money < sum then return false end
	self.money = self.money - sum
	return true
end

local a = Account.new(100)
print(a:pay(30), a.money)
```

A plain table with functions is enough for most scripts.

## Strings

Instead of regular expressions Lua has simpler patterns: `%d` is a digit, `%a` a letter, `%s` a space, `%w` a letter or a digit. There is no choice with `|`.

```lua
local id, sum = ('/pay 5 200'):match('^/pay%s+(%d+)%s+(%d+)$')
print(id, sum)
print(string.format('%.2f', 3.14159))
```

`#` and `sub` count bytes, not letters. A letter outside English takes two or more.

## Errors

```lua
local ok, err = pcall(function()
	error('something went wrong')
end)
print(ok, err)
```

`pcall` replaces `try` and `catch`.

## What is special in CitizenIV

- There is no `require`. Files of a resource are listed in [the manifest](manifest.html) and run in that order.
- Instead of `async` and `await` there are [threads](threads.html): `CreateThread` and `Wait`. They are coroutines, not threads of the system.
- The client runs Lua 5.3, the server runs [NeoLua](server-lua.html).
- Client and server talk through [events](events.html).
