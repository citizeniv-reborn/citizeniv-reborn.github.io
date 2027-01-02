Errors and fixes
Start with the messages: the reason is almost always written in the log or in the console.

## Where to look

| Where | What it holds |
|---|---|
| `CitizenFX.log` in the client folder | Startup, connection and resource downloads |
| ++F8++ console in the game | Errors and messages of client scripts. They are not written to the log, so make a screenshot |
| `scope.log` in the client folder | Work with players, meetings and partings |
| `crashes` folder | Crash dumps |
| `CitizenMP.Server.log` in the server folder | Joins, leaves, server script errors |

When you ask for help on Discord, attach the log and say what time it broke.

## Client errors

### Failed to connect to server after 3 attempts

Your connection is too weak or your ping is too high. It can also happen the first time you download a custom map from a server. Try again: files that were already downloaded are kept.

If nobody can join, the server's port is probably closed. It has to be open for both UDP and TCP.

### Recursive error: Reliable client command overflow

The client sent too many events to the server. Usual reasons:

- `TriggerServerEvent` runs in a loop without a long enough `Wait`;
- the ping is too high;
- the server went offline and events pile up.

### Invalid pool pointer passed

It is hard to say what exactly causes it, but it is linked to custom maps. Remove all `*_stream.wpl` files from the `stream` folder and from your `.img` files, and the error goes away.

### Modified vehicles.img detected

The client doesn't allow changed vehicle models in the game itself. Restore the original file or use a clean copy of the game. A server can still [stream its own models](stream-models.html).

### The client wants to update and can't

The old project website is gone, so the client shouldn't ask it for updates. Check that an empty file called `CitizenIV.exe.dev` lies next to `CitizenIV.exe`: it switches that check off.

### Your CitizenIV client does not match the version used by this server

The client and the server have different versions. Download the client from our [Discord](downloads.html#client) and unpack it over yours. If yours is already the latest, the server has not been updated yet: tell its owner.

## Script errors

### Error resuming coroutine

There is a mistake in one of the threads. That thread stops, the others keep working. The message names the file and the line: start there.

### event ... was not safe for net

The server sent an event the client didn't allow. Add `RegisterNetEvent('name')` before the handler.

### No such export ... in resource ...

The resource isn't running, or its manifest has no `export` line for this function.

## In the game

### Cars and people hang in the air

An older client could do this after a long session: update it. If it still happens, a resource has too many things at once. [Why it happens and what to do](network.html#limits-of-the-game).
