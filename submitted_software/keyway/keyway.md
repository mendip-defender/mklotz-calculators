# Keyway and keyseat depths

Depths of cut in shaft and hub for a key. By Battle Vaughan.

Depths of cut for a keyseat in a shaft and the matching keyway in a hub, so that half the height of the key
sits in each, measured at the sides of the key.

Usual key sizes:

| Shaft diameter, in | Key size, in |
| --- | --- |
| 0.3125 - 0.4375 | 0.0625 - 0.1250 |
| 0.4375 - 0.5000 | 0.0625 - 0.1562 |
| 0.5000 - 0.8750 | 0.0938 - 0.3125 |
| 0.8750 - 1.1250 | 0.1250 - 0.4375 |
| 1.1250 - 1.5000 | 0.1562 - 0.5000 |
| 1.5000 - 2.0000 | 0.1875 - 0.5000 |

## How it works

A key of width `K` in a shaft of diameter `D` leaves a sliver above its top corners of height
`Y = (D - sqrt(D² - K²)) / 2`. With key height `H`:

* keyseat depth, from its floor to the far side of the shaft, `M = D - (Y + H / 2)`
* keyway depth, from its roof to the far side of the bore, `N = M + H`
* the cuts are `D - M` deep in the shaft and `N - D` deep in the hub, both on the centre line

No clearance is included. Keys are normally given a few thousandths over the top.

## Credit

Written by Battle Vaughan in GW-BASIC. Marv Klotz turned it into C in 1999 and revised it in January 2003.

![Shaft, key and hub](keyway.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Shaft diameter (D) | 1 | `d` |
| Key width (K) | 0.25 | `k` |
| Key height (H) | 0.3 | `h` |
| Units | in<br>*choices: in, mm* | `units` |

## Example

With the starting values above:

```text
Depth of cut in shaft (Q)                 = 0.1659 in
Depth of cut in hub (R)                   = 0.1341 in
Floor of keyseat to far side of shaft (M) = 0.8341 in
Roof of keyway to far side of bore (N)    = 1.1341 in
Height of sliver above key corners        = 0.0159 in
```

## Running it

Choose it in the Windows program, or run `python keyway.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python keyway.py name=value`.
