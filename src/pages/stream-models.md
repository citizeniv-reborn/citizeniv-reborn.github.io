Replace car and ped models
Files in a folder called `stream` replace the game's models with the same names. Players download them when they join.

## Steps

1. In `resources`, create a folder called `[models]`, with the square brackets. Inside it, create a folder with any name, for example `vehicles`.
2. In `vehicles`, create a text file called `__resource.lua`, with two underscores, and a folder called `stream`. The text file can stay empty.
3. Put your `.wft`, `.wtd` and `.wdd` files into `stream`.
4. Add the resource to the end of `AutoStartResources` in `citmp-server.yml`:

```yaml
    - vehicles
```

```text
resources/
  [models]/
    vehicles/
      __resource.lua
      stream/
        infernus.wft
        infernus.wtd
```

The `[models]` folder is optional. A `stream` folder works in any resource that has a `__resource.lua`.

!!! note "Changed a model and nothing happened?"
    Stop the server, delete everything in `cache/http-files` and start it again.

To add a new car instead of replacing one, see [add new vehicles](add-vehicles.html).
