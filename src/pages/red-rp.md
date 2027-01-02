Red RP: a roleplay server
A complete roleplay gamemode to run as it is or to learn from: jobs, factions, houses, businesses, a phone, races and gang wars.

## What is inside

| Part | What it has |
|---|---|
| Work | Loader, builder, trucker, fisher, bus, taxi, mechanic, subway and more |
| Factions | Police, Medic, NOOSE and three gangs, with leaders, ranks and a radio |
| Property | 16 houses with garages and wardrobes, 26 businesses, 107 cars with tuning |
| Life | Inventory, phone with calls and messages, needs, licenses, casino, street races |
| Voice | Voice chat nearby, by phone and by faction radio |
| Administration | An in-game menu, bans, prison |

## Start it

1. Download the archive from our [Discord](downloads.html#redrp), from the same channel as the server, and unpack it. It is a whole server, nothing else is needed.
2. Open `citmp-server.yml`, change `RconPassword` and `Hostname`.
3. Open port 30120, TCP and UDP.
4. Start `CitizenMP.Server.exe` and join. The first download takes a while: the server has about 250 MB of models.

## Make somebody an administrator

He joins and chooses a password first. Then type in [rcon](rcon.html):

```text
rpadmin nickname
```

The same command takes the rights away, and `rpunban nickname` lifts a ban. The admin menu opens with ++F5++.

## Keys

| Key | Action |
|---|---|
| ++F1++ | Hold to see the list |
| ++Up arrow++ | Phone |
| ++I++ | Inventory |
| ++G++ | Interaction with the player you look at |
| ++X++ | Work menu |
| ++E++ | Use, buy, open |
| ++N++, ++J++ | Voice nearby, faction radio |

`/help` in the chat shows all commands.

## Settings

Everything is in `resources/rp`:

| File | What to change there |
|---|---|
| `config.lua` | Limits of earnings, prices and levels for factions, length of gang wars |
| `prices.lua` | Prices the server checks purchases against |
| `house.lua`, `biz.lua`, `carshop.lua` | Places and lists the players see |

!!! warning "Two files for one price"
    A new house goes into `houseinfo` in `house.lua` and its price into `HOUSE_PRICE` in `prices.lua`. The same goes for businesses and cars. Always add to the end: saves keep the number, not the name.

## How it is protected

The client asks, the server decides. Passwords are stored as hashes. Factions, ranks, administrator rights, transfers, houses, businesses and cars are checked on the server.

Income from jobs and the casino is still counted by the player's own game. The server only limits how fast it can come, see `config.lua`.

## Add your own script

To send something to one player from a client script:

```lua
SendTo('sendMessageToPlayer', player, 'Hello')
```

To take money and give it to somebody:

```lua
money = money - 500
SaveStats()                                     -- the server sees that 500$ were paid
SendTo('sendMoneyToPlayer', player, 500)        -- and lets exactly this sum go
```

A new event has to be registered on the server. In a server file of the resource, `GetAccount(source)` returns the player only after he has entered his password:

```lua
RegisterServerEvent('rp:wave')
AddEventHandler('rp:wave', function(target)
	local a, b = GetAccount(source), GetAccount(target)
	if a and b and Calm(a) then SendTo(b, 'wave', a, {}) end
end)
```

```lua
-- client
On('wave', function(me, sender)
	ChatMessage(GetPlayerName(sender) .. ' waves at you.')
end)
```

## Moving from an old Red RP

Copy the old `saves` folder into the new server. Passwords are converted when their owners log in.
