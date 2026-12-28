Replace the whole map
Liberty City goes away and only your map is left. The first steps are the same, then choose one of two ways to deliver the files.

## Two methods

| | Method 1: `stream` | Method 2: `.img` |
|---|---|---|
| Loading | Files load as the player moves around | The whole map loads on the first join |
| Good | Players get in faster | Fewer crashes, even with a high ping |
| Bad | With a high ping, players lose connection or crash when they leave the spawn area | The first join can take very long. If the player quits or crashes during it, the download starts over |

## First steps

The examples use the name `testmap`. If your resource is called differently, change it in every line.

1. Create the folder `resources/testmap` with a `setup.xml`:

    ```xml
    <?xml version="1.0"?>
    <ini>
      <datfile>content.dat</datfile>
    </ini>
    ```

2. Create an empty `content.dat` there.
3. Put all `.ide` and `.wpl` files into `testmap`, except the `.wpl` files with `_stream` in their names.
4. Download [gta5.dat](files/gta5.dat) and [images.txt](files/images.txt) and put them there too.
5. In `gta5.dat`, find the line that starts with `## Add your custom ide lines in this section` and add your `.ide` files below it:

    ```text
    IDE resources:/testmap/carrier.ide
    IDE resources:/testmap/props.ide
    ```

6. Below the line that starts with `## Add your custom ipl/wpl lines in this section`, add the `.wpl` files:

    ```text
    IPL resources:/testmap/carrier.wpl
    IPL resources:/testmap/props.wpl
    ```

## Method 1: stream

7. Put the map files into the `stream` folder: `.wtd`, `.wdr`, `.wbn`, `.wbd` and the `_stream` `.wpl` files.
8. In `__resource.lua`, start with the world description:

    ```lua
    world_asset_config 'gta5/viiv' {
    	world_definition = 'gta5.dat',
    }

    files {
    	'gta5.dat',
    	'images.txt',
    	'carrier.ide',
    	'props.ide',
    	'carrier.wpl',
    	'props.wpl',
    	'content.dat',
    	'setup.xml'
    }
    ```

## Method 2: img

7. Create an archive, for example `test.img`, with OpenIV and put all map files into it. The `.nod` and `.wnv` files, paths for traffic and peds, go into the `stream` folder instead, or they won't work.
8. The first line of `gta5.dat` is switched off with `#`. Remove the `#`, so that it looks like this:

    ```text
    IMGLIST resources:/testmap/images.txt
    ```

9. If you need your own water level, put a `WATER.DAT` file into `testmap` and remove the `#` from this line too:

    ```text
    WATER resources:/testmap/WATER.DAT
    ```

10. At the end of `images.txt`, add your archive without its extension:

    ```text
    platformimg:/models/cdimages/componentpeds	1

    resources:/testmap/test

    #map xref

    #map instance
    ```

11. Write `__resource.lua` as in method 1 and add `'test.img'` to `files`. Add `'WATER.DAT'` too, if you have it.

## Finish

Add `- testmap` to the end of `AutoStartResources` in `citmp-server.yml` and start the server.

## Textures flash while driving

It happens with total conversions, because the game still hides things behind the buildings of Liberty City. The `gta5.dat` from this page has it switched off already. In a file of your own, find the occluders section and put `#` in front of this line:

```text
#IPL common:/DATA/MAPS/OCCLU.IPL
```
