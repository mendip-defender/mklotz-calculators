# Change wheels, metric lathe

Wheels for metric or imperial threads on a metric lathe. After Jaring Siemensma.

Choose change wheels for a lathe with a metric leadscrew, to cut metric or imperial threads, or for a fine feed.

A fixed wheel on the headstock spindle drives the first wheel on the quadrant. The quadrant has one or two axles, each with a pair of wheels fixed together, and the last
drives the wheel on the leadscrew.

The data has two versions of the Emco Compact 8, the lathe the original program came with: one with its standard wheels and one with every wheel from 20 to 80. Add your own lathe by copying one
of them. Each starts with `LATHE =` and a name, and needs these lines:

| Line | Meaning |
| --- | --- |
| `SPINDLE` | teeth on the spindle wheel |
| `LEADSCREW` | pitch of the leadscrew, mm |
| `AXLES` | axles on the quadrant, 1 or 2 |
| `SMALLEST FIRST` | fewest teeth on the first wheel, so that it reaches the spindle wheel |
| `DIFFERENCE` | how many more teeth the first wheel must have than the one fixed to it, so that the second clears the spindle wheel |
| `MODULE` and `CENTRES` | size of the teeth, and distance from spindle to leadscrew, mm |
| `WHEELS` | your wheels. Write a range as `20-80`, and give a wheel twice if you have two |

## How it works

`pitch = leadscrew pitch × driving wheels multiplied together / driven wheels multiplied together`. Every set of wheels is tried. Sets that cannot reach from the spindle to the leadscrew are left out. Check the rest on the
lathe, as the length and shape of the quadrant are not known.

## Credit

After ChangeWheels by Jaring M. Siemensma, copyright 2005. That Windows program came without its source code, so this one was written from its
description and its lathe data.

![Best set of wheels](changejs.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Lathe | EMCO Compact 8<br>*choices: EMCO Compact 8, EMCO Compact 8 (20-80)* | `lathe` |
| Thread | M8, 1.25 mm<br>*choices: M3, 0.5 mm (`0.5`), M4, 0.7 mm (`0.7`), M5, 0.8 mm (`0.8`), M6, 1 mm (`1`), M8, 1.25 mm (`1.25`), M10, 1.5 mm (`1.5`), M12, 1.75 mm (`1.75`), Another pitch, in mm (`mm`), Threads per inch (`tpi`)* | `pitch` |
| Pitch *(not always shown)* | 0.1 mm | `mm` |
| Threads per inch *(not always shown)* | 20 | `tpi` |
| Error allowed | 0.1 % | `tol` |
| Lathes and their wheels | data in `CHANGEJS.DAT` | `data` |

## Example

With the starting values above:

```text
Pitch wanted    = 1.2500 mm
Best wheels     = 40:80  25:30  70:35
Pitch they give = 1.25000 mm
                = 20.3200 threads per inch
Error           = 0.0000 %

20 sets of wheels
Spindle  First axle  Second axle  Leadscrew  Pitch, mm  Error, %
-------  ----------  -----------  ---------  ---------  --------
40       80 / 25     30 / 70      35           1.25000    0.0000
40       50 / 25     30 / 75      60           1.25000    0.0000
40       40 / 25     30 / 80      80           1.25000    0.0000
40       60 / 25     20 / 80      80           1.25000    0.0000
40       40 / 30     45 / 75      60           1.25000    0.0000
40       45 / 35     40 / 75      70           1.25000    0.0000
40       60 / 35     30 / 75      70           1.25000    0.0000
40       60 / 40     20 / 50      80           1.25000    0.0000
40       60 / 40     30 / 75      80           1.25000    0.0000
40       60 / 45     30 / 50      60           1.25000    0.0000
40       60 / 50     30 / 60      80           1.25000    0.0000
40       80 / 50     40 / 60      45           1.25000    0.0000
40       60 / 50     35 / 70      80           1.25000    0.0000
40       60 / 50     40 / 80      80           1.25000    0.0000
40       80 / 50     30 / 80      80           1.25000    0.0000
40       80 / 60     45 / 75      60           1.25000    0.0000
40       65 / 50     35 / 55      58           1.25047    0.0379
40       60 / 35     25 / 58      65           1.24923   -0.0615
40       65 / 35     20 / 58      75           1.24923   -0.0615
40       75 / 58     40 / 70      65           1.24923   -0.0615
On each axle, the first wheel is driven and the second one drives.
```

## Running it

Choose it in the Windows program, or run `python changejs.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python changejs.py name=value`.
