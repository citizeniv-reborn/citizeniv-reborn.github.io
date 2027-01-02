Up to 150 players
GTA IV only knows 32 players. CitizenIV: Reborn goes around this limit: up to 150 can be on the server, and each of them sees up to 127 nearest ones.

## How it works

Every player has a game session of his own. The server watches where everybody is and connects those who are close. When people move more than 400 metres apart, they disappear for each other. Closer than 350 metres they are back.

In the original architecture every computer loads all players together with the cars, peds and models around them, so the more people play, the worse it gets for everybody: textures and parts of the map go missing. Here a computer loads only what is near. A distant player is just a point: his name, position and health are known, blips and scripts work.

This doesn't depend on how many people are online: even two players at opposite ends of the city don't load each other.

## Turn it on

In the server from our [Discord](downloads.html#server) it is already on. The number of slots is 32 by default: set `MaxPlayers` in `citmp-server.yml` to what you need, up to 150.

The distance is set by `LoadRadius` in the same file, in metres. Players come back 50 metres closer.

## Update a server you already have

1. Copy `CitizenMP.Server.exe`, `ScopeRelay.dll` and `resources/[managers]/sessionmanager` from that server into yours.
2. Delete the resources `moreplayers`, `fix` and `clientversion` and their lines in `citmp-server.yml`: the client and the server do their work now.
3. In your scripts, replace `exports.fix:SpawnCar` and the like with `CreateCar`, `CreateChar` and `CreateObject`. Scripts that call `exports.cleanup` still need `cleanup` and the `entity` resources.
4. Delete `cache/http-files` and start the server.

!!! note "The client and the server are updated together"
    A client and a server of different versions don't work together: the player gets a message that his client doesn't match the server.

## How many slots to choose

Every networked car, ped and object has a number, and the game has 16383 of them for the whole server. The server divides them between the slots:

| `MaxPlayers` | Cars, peds and objects per player |
|---|---|
| up to 73 | 200, as in the game |
| 100 | 151 |
| 128 | 120 |
| 150 | 103 |
| 250 | 63 |

When a player has less than a third of them free, his game makes fewer passers-by and cars of its own, so scripts can still create vehicles and objects.

The server accepts up to 250. We recommend no more than 150: with more, too little is left for each player.

## What to change in scripts

Only the upper limit of the loop:

```lua
-- before
for i = 0, 31 do
	if IsNetworkPlayerActive(i) then
		-- ...
	end
end

-- after
for i = 0, NetworkGetMaxSlots() - 1 do
	if IsNetworkPlayerActive(i) then
		-- ...
	end
end
```

Natives understand numbers above 31 by themselves. A player's number is the same on every client until he leaves.

## What natives return for a distant player

| Native | Answer |
|---|---|
| `IsNetworkPlayerActive` | `true` |
| `GetPlayerName`, `GetPlayerServerId` | Real values |
| `GetPlayerChar` | A special number. There is no real character nearby |
| `GetCharCoordinates`, `GetCharHealth`, `GetCharHeading` | Real values, updated once a second |
| Anything else about the character | The same as for a character that doesn't exist |

## Radio

All players hear the same song at the same moment on every station. One player's client tells the others what is playing, and the server passes it on. When he leaves, somebody else takes over.

In a car only the driver chooses the station, and all passengers hear the same one. They can't change it or switch it off. A taxi with a driver of the game is an exception.

The client uses only the 20 stations of 1.0.7.0, whatever version the game files are from. Songs can still differ: if a player's files don't have a song, his station plays something else until the next one. Independence FM isn't synchronised, because everybody has his own music there.

Integrity 2.0 is open from the start. A script can close it with `LockLazlowStation()` and open it again with `UnlockLazlowStation()`.

## Limits

- No more than 127 others around one player, the nearest ones.
- Things created by one player's script are only visible to those near him.
- A big crowd needs a fast connection. In our test with imitated players, 62 people in one spot meant about 50 Mbit/s for the server.
