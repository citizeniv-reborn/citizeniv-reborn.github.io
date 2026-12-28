Resource manifest
`__resource.lua` says what a resource consists of. A folder without this file isn't a resource.

## Scripts

One per line, or several at once:

```lua
client_script 'client.lua'
server_script 'server.lua'

client_scripts {
	'config.lua',
	'client/shop.lua'
}
server_scripts {
	'config.lua',
	'server/shop.lua'
}
```

Scripts run in the order they are listed, so put shared settings first.

## Other files

Everything that isn't a script but has to reach players goes into `file` or `files`:

```lua
files {
	'handling.dat',
	'vehicles.ide',
	'html/index.html'
}
```

Models and textures don't need this: put them into the `stream` folder. [More about models](stream-models.html).

## A complete example

```lua
description 'Clothes shop'
version '1.2'

dependencies { 'spawnmanager' }

client_script 'client.lua'
server_script 'server.lua'

ui_page 'html/index.html'
files {
	'html/index.html',
	'html/style.css',
	'html/app.js'
}

export 'openShop'
```

## All words

| Word | Meaning |
|---|---|
| `client_script`, `client_scripts` | Scripts that run on players' computers |
| `server_script`, `server_scripts` | Scripts that run on the server |
| `file`, `files` | Files for players: pages, images, `.dat`, `.ide`, `.wpl` |
| `ui_page` | The [interface](nui.html) page. The file has to be in `files` too |
| `export` | A client function for [other resources](exports.html). One per line |
| `dependency`, `dependencies` | Resources that start before this one |
| `description`, `version` | For people |
| `resource_type` | `'gametype'` for a game mode, `'map'` for a map. Added by `mapmanager` |
| `map` | A [map file](spawn.html) with spawn points |
| `world_asset_config` | Replaces the [whole world](replace-map.html) |

Unknown words cause no error. The client keeps them as metadata, and `GetResourceMetadata` reads them.

!!! danger "Everyone can read client files"
    Whatever is listed in `client_script` and `files` ends up on the player's computer. Keep passwords, keys and permission checks in `server_script`.
