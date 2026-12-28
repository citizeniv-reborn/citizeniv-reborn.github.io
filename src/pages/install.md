Install the client
You need GTA IV installed and a separate folder for the client.

## Prepare the game

Before the first launch, check that your GTA IV folder has a text file called `commandline.txt` with at least these lines:

```text
-windowed
-availablevidmem 2000
-norestrictions
-nomemrestrict
```

## Install

1. Download the client from the [downloads page](downloads.html).
2. Unpack it into a folder of its own, close to the root of a drive, for example `D:\CitizenIV`.
3. Start `CitizenIV.exe`. On the first launch it asks for the folder where GTA IV is installed.
4. Type your nickname in the bottom right corner. It is saved automatically.
5. Pick a server and join. [How to find one](join.html).

!!! warning "Where not to unpack it"
    Don't put the client into the GTA IV folder or into `Program Files`. It refuses to start from the first and can't write its files in the second.

## Game versions

CitizenIV works with GTA IV 1.0.7.0 and newer, and with Episodes from Liberty City 1.1.2.0 and newer. The client checks this itself and tells you if the version doesn't fit.

## Settings

They are stored in `CitizenFX.ini` next to the client:

```ini
[Game]
IVPath=D:\Games\Grand Theft Auto IV
Eula=true
Name=MyNick
```

| Option | Meaning |
|---|---|
| `IVPath` | The game folder. Change it if you move GTA IV |
| `Name` | Your nickname. English letters, digits, spaces and `_ - . [ ] ( )` are allowed |

## Updates

If your copy has `CitizenIV-Launcher.exe`, start the game with it. It compares your version with the latest release and installs a new one by itself. Your nickname, game path and cache stay as they are.
