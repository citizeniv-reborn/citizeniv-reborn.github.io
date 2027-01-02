Set up a server
The server is an ordinary Windows program. It needs .NET Framework, which Windows 10 and 11 already have.

## First start

1. Download the server from our [Discord](downloads.html#server) and unpack it.
2. Open `citmp-server.yml` and change at least `Hostname` and `RconPassword`. [All options](config.html).
3. Open the port from that file, 30120 by default, for both **TCP and UDP**.
4. Start `CitizenMP.Server.exe`.
5. Start the client and pick your server from the list, or add it by address.

## How many players

32 by default, up to 150 if you want. Only change `MaxPlayers` in `citmp-server.yml`. More about it in [Up to 150 players](moreplayers.html).

## The folder

```text
CitizenMP.Server.exe     the server
citmp-server.yml         settings
CitizenMP.Server.log     log
resources/               resources
  [managers]/            sessions, spawning, maps
  [system]/              chat, basic events, rcon
  [gamemodes]/           game modes
  [maps]/                maps
cache/http-files/        packed resources for players
system/                  internal scripts, leave them alone
```

A folder in square brackets isn't a resource, only a shelf for keeping things tidy. The server looks for resources inside it too.

## Let others in

In a Radmin VPN network it is enough to allow the port in Windows Firewall. To play over the internet, forward the same port on your router, TCP and UDP.

## What the default server contains

| Resource | What it does |
|---|---|
| `freeroam` | The game mode and its chat commands. `gameclient.lua` also draws player blips |
| `playerlist` | The player list on ++Tab++ |
| `betaguns` | Weapon pickups with blips. Remove it to get rid of the blips |
| `sessionmanager` | Lets players into the game. Leave it on |

## What the client repairs by itself

- damage between players that the game loses;
- cars and people that freeze in the air after spawning;
- a character who reaches for his weapon and never takes it out;
- a jump that never ends, and the speed of shooting at any frame rate.

No resources are needed for this, and things are spawned with [ordinary natives](cars.html).

## After changing files

Restart the resource with the [rcon](rcon.html) command `restart name`, or restart the server.

!!! note "Players still get the old files?"
    Stop the server, delete everything in `cache/http-files` and start it again. The files are packed anew.
