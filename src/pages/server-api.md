Server functions
Everything server scripts can use besides Lua itself.

## Players

`id` everywhere below is the server ID of a player. In an event sent by a client it is `source`.

| Function | What it returns or does |
|---|---|
| `GetPlayers()` | Table of server IDs |
| `GetPlayerName(id)` | Nickname, or `nil` if there is no such player |
| `SetPlayerName(id, name)` | Changes the nickname |
| `GetPlayerIdentifiers(id)` | Table of identifiers |
| `GetPlayerGuid(id)` | GUID of the player |
| `GetPlayerPing(id)` | Ping in milliseconds |
| `GetPlayerEP(id)` | Address in the form `ip:port` |
| `GetPlayerLastMsg(id)` | Milliseconds since the last data from him |
| `GetHostId()` | ID of the player who hosts the session |
| `GetMaxPlayers()` | Number of slots. Only in the build with 150-player support |
| `DropPlayer(id, reason)` | Disconnects |
| `TempBanPlayer(id, reason)` | Disconnects and blocks for a while |

## Events

| Function | What it does |
|---|---|
| `source` | Not a function but a variable: server ID of the player whose client sent the current event. See [who sent it](events.html#who-sent-it) |
| `AddEventHandler(name, f)` | Handles an event |
| `RegisterServerEvent(name)` | Lets clients send this event |
| `TriggerEvent(name, ...)` | Triggers an event on the same side, here on the server. Clients don't get it. Returns `false` if it was cancelled |
| `TriggerClientEvent(name, id, ...)` | Sends to the client of the player with this server ID. `source` answers the one who sent the current event, `-1` is everybody |
| `CancelEvent()` | Cancels the current event |
| `WasEventCanceled()` | Whether the last event was cancelled |

## Resources and the server

| Function | What it does |
|---|---|
| `StartResource(name)`, `StopResource(name)` | Starts or stops a resource |
| `GetInvokingResource()` | Which resource made the call |
| `SetGameType(text)` | Game mode name in the server list |
| `GetInstanceId()` | A random number of this launch |

## Everything else

| Function | What it does |
|---|---|
| `SetTimeout(ms, f)` | Runs a function later |
| `PerformHttpRequest(url, f, method, data, headers)` | [Web request](saves.html#web-requests) |
| `print(...)` | Writes to the server log |
| `RconPrint(text)` | Answers in rcon |
| `RconLog(table)` | A record for outside programs that read the log |
