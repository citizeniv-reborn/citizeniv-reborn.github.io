Add a map
A new island or building on top of Liberty City. To remove the city itself, see [replace the map](replace-map.html).

## Files

```text
resources/testmap/
  __resource.lua
  setup.xml
  content.dat
  carrier.ide
  carrier.wpl
  props.ide
  props.wpl
  stream/
    .wtd .wdr .wbn .wbd files
    carrier_stream.wpl
```

## Steps

1. Create the folder `resources/testmap`.
2. Create `setup.xml`:

    ```xml
    <?xml version="1.0"?>
    <ini>
      <datfile>content.dat</datfile>
    </ini>
    ```

3. Put the map files into `stream`: `.wtd`, `.wdr`, `.wbn`, `.wbd`, and those `.wpl` files that have `_stream` in their names.
4. Put all `.ide` files and the other `.wpl` files next to `content.dat`.
5. List them in `content.dat`, `.ide` first:

    ```text
    IDE resources:/testmap/carrier.ide
    IDE resources:/testmap/props.ide
    IPL resources:/testmap/carrier.wpl
    IPL resources:/testmap/props.wpl
    ```

6. List everything outside `stream` in `__resource.lua`:

    ```lua
    files {
    	'carrier.ide',
    	'props.ide',
    	'carrier.wpl',
    	'props.wpl',
    	'content.dat',
    	'setup.xml'
    }
    ```

7. Add `- testmap` to the end of `AutoStartResources` in `citmp-server.yml`.

!!! warning "Invalid pool pointer passed"
    If this error appears, remove the `*_stream.wpl` files. The rest of the map keeps working.

Peds and traffic don't know the way around a new map until it has its own `.wnv` and `.nod` files.
