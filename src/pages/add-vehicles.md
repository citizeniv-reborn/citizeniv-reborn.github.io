Add new vehicles
A new vehicle needs its model, its handling line and its entry in a vehicle list.

## Files

```text
resources/test/
  __resource.lua
  setup.xml
  content.dat
  handling.dat
  vehicles.ide
  stream/
    caddy.wft
    caddy.wtd
```

## Steps

1. Create the folder `resources/test`. Any name will do, but use it everywhere below.
2. Put the vehicle's `.wft` and `.wtd` files into `stream`.
3. Create `setup.xml`:

    ```xml
    <?xml version="1.0"?>
    <ini>
      <datfile>content.dat</datfile>
    </ini>
    ```

4. Create `handling.dat` with the vehicle's handling. A line for a motorcycle, for example:

    ```text
    AKUMA 250.0 10.0 85 0.0 -0.05 -0.10 0.0 5 0.26 1.0 150.0 0.62 0.84 0.7 35.0 1.75 1.45 19.0 0.13 0.495 4.5 2.5 3.0 0.17 -0.15 0.0 0.5 0.5 1.0 0.8 1.5 0.0 25000 440800 1 0
    ! AKUMA 0.35 5.0 0.36 5.0 45.0 55.0 0.38 0.30 -1.0 -2.5 35.0 -40.0 -15.0 20.0 5.0
    ```

5. Create `vehicles.ide` with the vehicle's description. The section starts with `cars` and closes with `end`:

    ```text
    cars
    caddy, caddy, car, CADDY, CADDY, VEH@VAN, NULL, 100, 999, 0.1400, 0.1400, 1.0, 2, 1.0, 0 noboot+ext_script
    end
    txdp
    vehshare_truck, vehshare
    end
    ```

6. In `content.dat`, say where these files are:

    ```text
    HANDLING resources:/test/handling.dat
    IDE resources:/test/vehicles.ide
    ```

7. List everything in `__resource.lua`:

    ```lua
    files {
    	'handling.dat',
    	'vehicles.ide',
    	'content.dat',
    	'setup.xml'
    }
    ```

8. Add `- test` to the end of `AutoStartResources` in `citmp-server.yml`.

Now `GetHashKey('caddy')` works like the name of any other car.

!!! note "Handling and names have to match"
    The handling name in `vehicles.ide`, the fifth field, has to exist in `handling.dat` or in the game's own handling file.
