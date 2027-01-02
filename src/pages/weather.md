Weather and time
The player who hosts the session controls the weather and the time, and the others follow him.

## Weather

| Number | Weather |
|---|---|
| 0 | Extra sunny |
| 1 | Sunny |
| 2 | Sunny and windy |
| 3 | Cloudy |
| 4 | Rain |
| 5 | Drizzle |
| 6 | Fog |
| 7 | Thunderstorm |
| 8 | Extra sunny, second version |
| 9 | Sunny and windy, second version |

```lua
ForceWeatherNow(4)      -- rain at once
ReleaseWeather()        -- back to normal changes
local now = GetCurrentWeather()
```

The numbers come from commonly known GTA IV lists. Check the ones you need in the game before you rely on them.

## Time

```lua
SetTimeOfDay(13, 30)
local hour, minute = GetTimeOfDay()
```

## The same for everybody

```lua
SetSyncWeatherAndGameTime(true)
```

The default `sessionmanager` already does this. Everyone has a session of his own, so the server passes the weather and the time on. It takes them from one player, usually the first.
