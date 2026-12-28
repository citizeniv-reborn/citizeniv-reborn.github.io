Errors and how to find them
Everybody makes mistakes in code. An error message says where to look, so learn to read it.

## How to read a message

```
client.lua:12: attempt to index a nil value (local 'player')
```

The file comes first, then the number of the line, then what went wrong. Look at this line and at the one above it.

Client errors are in the ++F8++ console, server errors in the server window.

## Common messages

| Message | What happened |
|---|---|
| `attempt to index a nil value` | You take a field from something that doesn't exist: `player.name` while `player` is empty |
| `attempt to call a nil value` | There is no such function. Check the name, capital letters too |
| `attempt to perform arithmetic on a nil value` | You count with an empty variable |
| `attempt to concatenate a nil value` | You glue text with an empty variable |
| `attempt to compare number with string` | A number and text are compared. Use `tonumber` |
| `'end' expected` | An `end` is missing. The message says which line opened the block |
| `'then' expected` | `then` is missing, or there is `=` instead of `==` |
| `unexpected symbol near` | A typo: an extra bracket, a comma, a quote |

The server words some of these differently, but the meaning is the same.

## No error, but it doesn't work

Show what is in the variables:

```lua
print('money', money, type(money))
```

In a client script it is `Citizen.Trace(tostring(money) .. '\n')`. Put such lines before and after the suspicious place. If the first one appears and the second doesn't, the mistake is between them.

## What to check first

- Is the resource in `AutoStartResources`, and is the file listed in `__resource.lua`?
- Did you restart the resource after the change?
- Are the names the same everywhere? `Money` and `money` are different.
- Is there a `RegisterNetEvent` or `RegisterServerEvent` for the event?
- Is a value `nil` because it was created inside another block with `local`?

If the error has a name of its own, look at [Errors and fixes](trouble.html).
