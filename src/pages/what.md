What CitizenIV is
CitizenIV is a multiplayer client and server for GTA IV, with up to 150 players on one server. Anyone can run a server and write its rules in Lua.

## The three parts

| Part | What it does |
|---|---|
| Client | Starts your copy of GTA IV, connects to a server, downloads its resources and runs client scripts |
| Server | Lets players in, hands out resources and runs server scripts |
| Resource | A folder with scripts, a map, models or an interface. Everything on a server is built from resources |

The game world lives on the players' computers: cars, pedestrians and physics are calculated there. The server doesn't see the world, it passes data and events between players. Keep this in mind whenever you write a script.

## Who runs it now

The original developer has ended support. The client, the server and this wiki are looked after by the CitizenIV: Reborn community. Many of the guides here began as vlados's notes in the `#wiki` channel on Discord.

## What Reborn has added

- [Up to 150 players](moreplayers.html) instead of 32. Each computer loads only those who are near.
- [The same radio for everybody](moreplayers.html#radio): one song at one moment, and the driver chooses the station for the whole car.
- [New natives](own-natives.html): turn signals, loud speakers in cars, lists of peds, vehicles and objects.
- [Fixed bugs of the game](server-start.html#what-the-client-repairs-by-itself): lost damage, cars frozen in the air, a weapon that is never drawn.
- Weapons shoot at the same speed at any frame rate.
- [Client updates](updates.html) through a launcher.

!!! note "You need your own game"
    CitizenIV doesn't include GTA IV and doesn't replace it. The project isn't affiliated with Rockstar Games or Take-Two Interactive.

## Where to go next

- To play: [install the client](install.html).
- To run a server: [set one up](server-start.html).
- To write a game mode: [your first resource](first-resource.html).
