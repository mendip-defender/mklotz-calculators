"""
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

### How it works

A key of width `K` in a shaft of diameter `D` leaves a sliver above its top corners of height
`Y = (D - sqrt(D² - K²)) / 2`. With key height `H`:

* keyseat depth, from its floor to the far side of the shaft, `M = D - (Y + H / 2)`
* keyway depth, from its roof to the far side of the bore, `N = M + H`
* the cuts are `D - M` deep in the shaft and `N - D` deep in the hub, both on the centre line

No clearance is included. Keys are normally given a few thousandths over the top.

### Credit

Written by Battle Vaughan in GW-BASIC. Marv Klotz turned it into C in 1999 and revised it in January 2003.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.d > 0 and v.h > 0, "The shaft and key must be greater than zero.")
    need(0 < v.k < v.d, "The key must be narrower than the shaft.")
    y = (v.d - math.sqrt(v.d ** 2 - v.k ** 2)) / 2
    m = v.d - (y + v.h / 2)
    need(m > 0, "The key is too tall for this shaft.")
    n, u = m + v.h, v.units
    out.main("Depth of cut in shaft (Q)", v.d - m, u)
    out.main("Depth of cut in hub (R)", n - v.d, u)
    out.value("Floor of keyseat to far side of shaft (M)", m, u)
    out.value("Roof of keyway to far side of bore (N)", n, u)
    out.value("Height of sliver above key corners", y, u)
    out.m, out.n = m, n


def draw(v, out):
    g = Drawing("Shaft, key and hub")
    r, k = v.d / 2, v.k / 2
    floor, roof, big = out.m - r, out.n - r, v.d * .85
    g.circle(0, 0, big, PART)
    g.circle(0, 0, r, PART2)
    g.rect(-k, floor, k, roof, TOOL, TOOLINK)
    g.cross(0, 0)
    g.dim(-big, -r, -big, floor, f"M {fx(out.m)}", 16)
    g.dim(big, -r, big, roof, f"N {fx(out.n)}", -16)
    g.line(-big, floor, -k, floor, SOFT, 1, DASH)
    g.line(k, roof, big, roof, SOFT, 1, DASH)
    g.line(-big, -r, big, -r, SOFT, 1, DASH)
    g.dim(-k, roof, k, roof, f"K {fg(v.k)}", 18)
    g.leader(0, (floor + roof) / 2, "key", 46, 40, TOOLINK)
    g.caption = f"Shaft ø {fg(v.d)} {v.units}, key {fg(v.k)} x {fg(v.h)} {v.units}"
    return g


calc = Calculator(
    "Keyway and keyseat depths",
    "Depths of cut in shaft and hub for a key. By Battle Vaughan.",
    [Num("d", "Shaft diameter (D)", 1.0), Num("k", "Key width (K)", 0.25), Num("h", "Key height (H)", 0.3), Choice("units", "Units", ["in", "mm"])],
    compute, draw)


if __name__ == "__main__":
    calc.main()
