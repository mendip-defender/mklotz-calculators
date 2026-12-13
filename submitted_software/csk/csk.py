"""
How deep to feed a countersink so that it leaves the diameter you want on a hole that is already drilled.

Two depths are given. Use the first if you zero the quill when the countersink touches the edge of the hole,
and the second if you zero the point of the cutter on the surface of the work.

### How it works

With `A` the included angle of the countersink, `D` the countersink diameter and `H` the hole:

* from contact with the hole, the depth is `(D - H) / (2 tan(A / 2))`
* from the surface, the depth of the point is `D / (2 tan(A / 2))`

The second figure is for a sharp point. If yours has a flat or a blunt end, use the first.

### Credit

Written by Battle Vaughan in GW-BASIC. Marv Klotz turned it into C in February 1999.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(0 < v.angle < 180, "The included angle must be between 0 and 180 degrees.")
    need(v.hole > 0, "The hole diameter must be greater than zero.")
    need(v.csk > v.hole, "The countersink must be bigger than the hole.")
    t = tand(v.angle / 2)
    out.main("Depth from first contact with hole", (v.csk - v.hole) / 2 / t, v.units)
    out.main("Depth of point from surface of work", v.csk / 2 / t, v.units)
    out.value("Width of chamfer", (v.csk - v.hole) / 2, v.units)
    out.a, out.b = (v.csk - v.hole) / 2 / t, v.csk / 2 / t


def draw(v, out):
    g = Drawing("Section through the hole")
    r, h, w = v.csk / 2, v.hole / 2, v.csk * 1.15
    deep = max(out.b, out.a * 2) * 1.2
    for s in (-1, 1):
        g.poly([(s * w, 0), (s * r, 0), (s * h, -out.a), (s * h, -deep), (s * w, -deep)], PART)
    g.poly([(-r, 0), (r, 0), (0, -out.b)], TOOL, TOOLINK, 1.2, DASH)
    g.axis(0, deep * .12, 0, -deep * 1.05)
    g.dim(-r, 0, r, 0, f"ø {fg(v.csk)}", 16)
    g.dim(-h, -deep, h, -deep, f"ø {fg(v.hole)}", -14)
    g.dim(w, 0, w, -out.a, fx(out.a), 14)
    g.dim(-w, 0, -w, -out.b, fx(out.b), -14)
    g.angle(0, -out.b, 90 - v.angle / 2, 90 + v.angle / 2, f"{fg(v.angle)}°", 34)
    return g


calc = Calculator(
    "Countersink depth",
    "Depth to feed a countersink for a wanted diameter. By Battle Vaughan.",
    [Num("angle", "Included angle of countersink", 60.0, "deg"), Num("hole", "Drilled hole diameter", 0.5),
     Num("csk", "Countersink diameter wanted", 0.6), Choice("units", "Units", ["in", "mm"])],
    compute, draw)


if __name__ == "__main__":
    calc.main()
