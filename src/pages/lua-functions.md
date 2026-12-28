Functions and tables
The last two things you need to write real scripts.

## Functions

A function is a piece of code with a name. You write it once and call it as many times as you like:

```lua
local function greet(name)
	print('Hello, ' .. name)
end

greet('Niko')
greet('Roman')
```

`name` in brackets is a parameter: a variable that gets its value at every call.

A function can give an answer. `return` does that:

```lua
local function ridePrice(distance)
	return 5 + distance * 2
end

local price = ridePrice(12)
print(price)      -- 29
```

`print` is a function too, and so are all the commands of the game: `GetCharHealth(ped)` takes a ped and returns his health.

## A list

A table holds many values at once. The simplest table is a list:

```lua
local cars = { 'infernus', 'comet', 'banshee' }

print(cars[1])      -- infernus
print(#cars)        -- 3, the number of items

cars[#cars + 1] = 'sultan'      -- add to the end
table.remove(cars, 1)           -- remove the first one
```

Counting starts from 1. To go through the whole list:

```lua
for number, car in ipairs(cars) do
	print(number .. ': ' .. car)
end
```

## A table with names

Instead of numbers, values can have names. This is how one thing with several properties is described:

```lua
local player = { name = 'Niko', money = 100, alive = true }

player.money = player.money + 50
print(player.name .. ': ' .. player.money)
```

`pairs` goes through such a table, in no particular order:

```lua
local prices = { pistol = 600, knife = 100, armour = 500 }

for item, price in pairs(prices) do
	print(item .. ' costs ' .. price)
end
```

If the name is in a variable, use square brackets: `prices[item]`. If there is no such name, the answer is `nil`.

## A list of tables

Shops, houses and garages are usually written like this:

```lua
local shops = {
	{ name = 'Gun shop', x = 80.0, y = -345.0 },
	{ name = 'Cafe', x = 120.0, y = -90.0 },
}

for _, shop in ipairs(shops) do
	print(shop.name, shop.x, shop.y)
end
```

`_` is an ordinary variable. It is named like that when the value isn't needed.

## Where a variable is visible

A variable with `local` lives until the nearest `end`:

```lua
if true then
	local secret = 42
end
print(secret)      -- nil: outside there is no such variable
```

If you need it later, create it above the condition. Without `local` the variable is visible everywhere in the resource, and two scripts can spoil each other's values. So write `local` always.

## Try it yourself

Write a function `buy(item)` for the table `prices`. It has to say that there is no such item, that there isn't enough money, or sell the item.

```lua
local prices = { pistol = 600, knife = 100, armour = 500 }
local money = 650

local function buy(item)
	local price = prices[item]
	if not price then
		return 'There is no ' .. item
	end
	if money < price then
		return 'You need ' .. price .. ', you have ' .. money
	end
	money = money - price
	return 'Sold: ' .. item .. ', money left: ' .. money
end

print(buy('pistol'))
print(buy('knife'))
print(buy('tank'))
```

If you understand every line here, you are ready to write [a game in the chat](lua-practice.html).
