Colour codes
They work in chat messages and in the server name. Put a code before the text it should colour.

## Codes

@@COLORS@@

`^0` and `^7` return to the normal colour. `^8` and `^9` look the same.

## Examples

```lua
TriggerClientEvent('chatMessage', -1, '', { 255, 255, 255 }, '^1Red ^2green ^7and normal')
```

```yaml
Hostname: ^0Ra^1in^2bow
```

## On the screen

Messages drawn by the game itself use other codes: `~r~`, `~g~`, `~b~`, `~y~` and `~w~`. See [text and blips](draw.html).
