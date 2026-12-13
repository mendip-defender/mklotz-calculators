# Countersink depth

Depth to feed a countersink for a wanted diameter. By Battle Vaughan.

How deep to feed a countersink so that it leaves the diameter you want on a hole that is already drilled.

Two depths are given. Use the first if you zero the quill when the countersink touches the edge of the hole,
and the second if you zero the point of the cutter on the surface of the work.

## How it works

With `A` the included angle of the countersink, `D` the countersink diameter and `H` the hole:

* from contact with the hole, the depth is `(D - H) / (2 tan(A / 2))`
* from the surface, the depth of the point is `D / (2 tan(A / 2))`

The second figure is for a sharp point. If yours has a flat or a blunt end, use the first.

## Credit

Written by Battle Vaughan in GW-BASIC. Marv Klotz turned it into C in February 1999.

![Section through the hole](csk.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Included angle of countersink | 60 deg | `angle` |
| Drilled hole diameter | 0.5 | `hole` |
| Countersink diameter wanted | 0.6 | `csk` |
| Units | in<br>*choices: in, mm* | `units` |

## Example

With the starting values above:

```text
Depth from first contact with hole  = 0.0866 in
Depth of point from surface of work = 0.5196 in
Width of chamfer                    = 0.0500 in
```

## Running it

Choose it in the Windows program, or run `python csk.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python csk.py name=value`.
