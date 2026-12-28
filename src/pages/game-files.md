Replace game files
Handling, timecycle, HUD colours, blips and many other files can be sent from the server.

## Steps

1. Create a folder in `resources`, for example `test`, and put your files into it.
2. Create `setup.xml`:

    ```xml
    <?xml version="1.0"?>
    <ini>
      <datfile>content.dat</datfile>
    </ini>
    ```

3. In `content.dat`, write one line for every file except `content.dat` and `setup.xml`:

    ```text
    FILETYPE resources:/resourcename/filename.extension
    ```

    For example:

    ```text
    HANDLING resources:/test/handling.dat
    TIMECYCLE resources:/test/timecyc.dat
    ```

4. List everything in `__resource.lua`:

    ```lua
    files {
    	'handling.dat',
    	'timecyc.dat',
    	'content.dat',
    	'setup.xml'
    }
    ```

5. Add `- test` to the end of `AutoStartResources` in `citmp-server.yml`.

!!! note "Changed a file and nothing happened?"
    Stop the server, delete everything in `cache/http-files` and start it again.

## File types

These can be used in `content.dat`:

@@FILETYPES@@

These exist in the game, but don't work in `content.dat`:

| Type | Why |
|---|---|
| `EPISODEVERSION` | Doesn't really exist |
| `IMGLIST` | Only for `gta.dat`, used when you [replace the map](replace-map.html) |
| `FONTDATJ`, `FONTSTRTXDR`, `FONTTXDJ`, `IMG`, `THROWNWEAPONINFO`, `WATER` | Not read from `content.dat` |

## frontend_360.wtd

This file needs a different approach. Put it into the `stream` folder and point to the cache instead of the resource:

```text
FTXDFILE cache:/test/frontend_360.wtd
```

`test` is the name of your resource. The file isn't listed in `files`, only `content.dat` and `setup.xml` are.
