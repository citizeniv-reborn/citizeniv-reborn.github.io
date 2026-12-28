citmp-server.yml
All server settings are in one file. Indentation matters: use spaces, never tabs.

## Example

```yaml
ListenPort: 30120

PreParseResources:
    - mapmanager

AutoStartResources:
    - baseevents
    - sessionmanager
    - spawnmanager
    - mapmanager
    - chat
    - freeroam

Hostname: ^1My ^7server
RconPassword: choose_your_own
MaxPlayers: 32
Game: GTA4
Encryption: true
```

## All options

| Option | Meaning |
|---|---|
| `ListenPort` | Port for the game (UDP) and for resource downloads (TCP) |
| `PreParseResources` | Resources to read before the others. Keep `mapmanager` here: it adds its own words to manifests |
| `AutoStartResources` | What starts with the server, in this order |
| `Hostname` | Name in the server list. [Colour codes](colors.html) work here |
| `Website` | Link to a website or Discord |
| `Language` | Server language, only shown in the list |
| `MaxPlayers` | Number of slots, 1 to [150](players64.html) |
| `Password` | Password to join |
| `RconPassword` | Password for the [remote console](rcon.html) |
| `ScriptHookAllowed` | Whether client-side mods such as trainers are allowed |
| `CheckGameFiles` | Whether to check that game files are unchanged |
| `Encryption` | Encrypt client scripts on the way to players |
| `Branch` | Client branch, `stable` or `beta`. Encryption works only with `beta` |
| `ServerIcon` | Server icon, a PNG file |
| `ScriptDebug` | More detail in script errors |
| `DebugLog` | Write a log |
| `Downloads` | Serve resources from another address if the server's connection is slow |

!!! danger "Change RconPassword"
    The default password is known to everybody, and it gives control over your server. Never publish your `citmp-server.yml`.

## Encryption and non-English text

In older builds, `Encryption: true` turned Cyrillic and other non-English letters in client scripts into garbage: the server read the file in one encoding and the client decoded it in another. The Reborn build with 150-player support fixes it. Save scripts as UTF-8 and write normally.
