Choices and loops
So far the program did the same thing every time. Now it learns to decide and to repeat.

## If

```lua
local money = 80

if money >= 100 then
	print('You buy a pistol')
else
	print('Not enough money')
end
```

Read it as a sentence: if there is 100 or more, then do the first thing, else the second. `end` closes the condition. The part with `else` can be left out.

When there are several cases:

```lua
local health = 45

if health > 70 then
	print('Fine')
elseif health > 30 then
	print('Wounded')
else
	print('Call a doctor')
end
```

## How to compare

| Sign | Meaning |
|---|---|
| `==` | Equal. Two signs, because one puts a value into a variable |
| `~=` | Not equal |
| `<` and `>` | Less, more |
| `<=` and `>=` | Less or equal, more or equal |

Conditions can be joined with the words `and`, `or` and `not`:

```lua
local money = 500
local hasLicence = false

if money >= 100 and hasLicence then
	print('Sold')
end

if not hasLicence then
	print('Get a licence first')
end
```

Only `false` and `nil` count as "no". Everything else is "yes", even `0` and empty text.

## Repeat a number of times

```lua
for i = 1, 5 do
	print('Lap ' .. i)
end
```

The code between `do` and `end` runs five times, and `i` is 1, 2, 3, 4, 5 in turn. The third number sets the step:

```lua
for i = 10, 0, -2 do
	print(i)      -- 10, 8, 6, 4, 2, 0
end
```

## Repeat while something is true

```lua
local fuel = 10

while fuel > 0 do
	fuel = fuel - 2
	print('Fuel left: ' .. fuel)
end
```

`break` leaves a loop early.

!!! danger "The loop has to end"
    If the condition never becomes false, the program hangs. In a client script the whole game hangs with it, so loops there use [Wait](threads.html).

## Try it yourself

Show the numbers from 1 to 20, but write "bang" instead of those that divide by 5. A hint: the remainder of such a division is zero.

```lua
for i = 1, 20 do
	if i % 5 == 0 then
		print('bang')
	else
		print(i)
	end
end
```

Next: [functions and tables](lua-functions.html).
