First steps
For those who have never programmed. Run every example and change something in it: that is how it sticks.

## A program is a list of commands

```lua
print('Hello')
print('Welcome to Liberty City')
```

The computer reads the commands from top to bottom and does them one by one. `print` shows text. The brackets hold what to show, and text always goes in quotes.

## Notes for yourself

```lua
-- the computer skips this line
print('Hello')      -- and everything after two dashes
```

## Variables

A variable is a box with a name. You put a value into it and use it later by the name:

```lua
local name = 'Niko'
local money = 100

money = money + 50      -- add 50 to the old value

print(name)
print(money)            -- 150
```

- `local` is written once, when the variable is created.
- `=` means "put into the box". It has nothing to do with being equal.
- A name consists of English letters, digits and `_`, and doesn't start with a digit.
- `money` and `Money` are two different variables.

## Kinds of values

| Value | Example | What it is for |
|---|---|---|
| Text | `'Niko'` or `"Niko"` | Names, messages |
| A number | `100`, `2.5`, `-7` | Money, health, coordinates |
| Yes or no | `true`, `false` | Is the door open, is the player alive |
| Nothing | `nil` | The box is empty or doesn't exist |

`'100'` in quotes is text, `100` without quotes is a number. `tonumber('100')` turns text into a number.

## Arithmetic

```lua
print(10 + 5 * 2)      -- 20
print(7 / 2)           -- 3.5
print(7 % 2)           -- 1, the remainder of the division
```

## Joining text

Two dots glue pieces together:

```lua
local name = 'Niko'
local money = 150
print(name .. ' has ' .. money .. ' dollars')
```

## Try it yourself

A taxi ride costs 5 dollars plus 2 dollars for every kilometre. Make a variable with the distance and show the price of the ride. Check yourself:

```lua
local distance = 12
local price = 5 + distance * 2
print('The ride costs ' .. price .. ' dollars')      -- 29
```

Next: [choices and loops](lua-logic.html).
