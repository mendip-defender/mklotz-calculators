"""
Sizes for making your own gear cutters by the two-pin method: two hardened steel pins (or buttons) set a fixed distance apart
are fed into a blank, and form the curved sides of a cutter for diametral pitch or metric module gears.

Like bought cutters, each one covers a range of teeth. Sizes are in millimetres, with inches beside them.

### How it works

The curve of a gear tooth is close to part of a circle of diameter `module × teeth × sin(pressure angle)`, so that is the size of the pins.
The sizes for a cutter are those of the smallest gear it covers. The distance between the pins and the infeed come from the table in the article, for a module of 1,
and are multiplied by the module you need. A diametral pitch `P` is a module of `25.4 / P`.

| Cutter | Teeth |
| --- | --- |
| 1 | 135 and over |
| 2 | 55 - 134 |
| 3 | 35 - 54 |
| 4 | 26 - 34 |
| 5 | 21 - 25 |
| 6 | 17 - 20 |
| 7 | 14 - 16 |
| 8 | 12 - 13 |
| extra | 10 - 11 |

The DOS program gives no answer for 13 teeth, refuses 10 and uses the 10-tooth sizes for 12. Here those gears use the table above.

### Credit

Written in BASIC by Johan "Joe" Smit, with calculations from *Making Gear Cutters, an Update*, Model Engineers' Workshop no. 41, March/April 1997.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


# fewest teeth, cutter number, then (distance between pins, infeed) for 14.5, 20 and 30 degrees, at module 1
TABLE = [(135, "1", {"14.5": (34.2, 4.42), "20": (44.78, 3.93), "30": (59.64, 3.15)}), (55, "2", {"14.5": (14.81, 3.61), "20": (19.07, 3.42), "30": (25.0, 2.92)}),
         (35, "3", {"14.5": (9.96, 3.18), "20": (12.64, 3.1), "30": (16.34, 2.74)}), (26, "4", {"14.5": (7.78, 2.9), "20": (9.75, 2.87), "30": (12.45, 2.61)}),
         (21, "5", {"14.5": (6.57, 2.7), "20": (8.15, 2.71), "30": (10.28, 2.5)}), (17, "6", {"14.5": (5.61, 2.51), "20": (6.86, 2.54), "30": (8.55, 2.38)}),
         (14, "7", {"14.5": (4.88, 2.33), "20": (5.9, 2.39), "30": (7.26, 2.27)}), (12, "8", {"14.5": (4.4, 2.19), "20": (5.27, 2.26), "30": (6.4, 2.17)}),
         (10, "extra", {"14.5": (3.92, 2.01), "20": (4.63, 2.11), "30": (5.54, 2.05)})]


def compute(v, out):
    need(v.teeth >= 10, "The table starts at 10 teeth.")
    size = v.dp if v.system == "dp" else v.module
    need(size > 0, "The pitch or module must be greater than zero.")
    m = 25.4 / size if v.system == "dp" else size
    k = next(i for i, r in enumerate(TABLE) if v.teeth >= r[0])
    low, number, row = TABLE[k]
    gap, feed = row[v.pa]
    pin = round(low * sind(float(v.pa)), 2)
    if v.system == "dp":
        out.value("Module", m, "mm")
    upto = "and over" if k == 0 else f"to {TABLE[k - 1][0] - 1}"
    out.value("Cutter", f"number {number}, for {low} {upto} teeth" if number != "extra" else f"extra, for {low} {upto} teeth")
    rows = [("Pin diameter", pin * m, 1), ("Distance between pin centres", gap * m, 1), ("Infeed", feed * m, 1), ("Width of cutter", 4 * m, 0),
            ("Diameter of gear blank", (v.teeth + 2) * m, 1), ("Depth of teeth", (2.2 if v.system == "dp" else 2.25) * m, 1)]
    for name, x, main in rows:
        out.value(name, x, f"mm  ({fx(x / 25.4)} in)", 3, bool(main))
    out.pin, out.gap, out.feed, out.wide = pin * m, gap * m, feed * m, 4 * m


def draw(v, out):
    g = Drawing("Pins and cutter blank")
    r, c, f, w = out.pin / 2, out.gap / 2, out.feed, out.wide / 2
    top = r - f                                                                 # edge of the blank, with the pins' lowest points at -r
    edge = []
    for i in range(121):
        x = -w + 2 * w * i / 120
        d = min(abs(x - c), abs(x + c))
        edge.append((x, min(-top, -math.sqrt(r * r - d * d)) if d < r else -top))
    base = -r - max(f, w * .5)
    g.poly([*edge, (w, base), (-w, base)], PART)
    if r <= 3 * out.wide:
        for s in (-1, 1):
            g.circle(s * c, 0, r, "", TOOLINK)
            g.cross(s * c, 0)
        g.dim(-c, 0, c, 0, f"{fx(2 * c, 3)}", 30)
        g.leader(c + r * .7, r * .7, f"pin ø {fx(2 * r, 3)}", 30, -20)
    else:
        for s in (-1, 1):
            g.path([(s * c + r * cosd(a), r * sind(a)) for a in [270 + s * i * .5 for i in range(-int(90 * w / r) * 2, int(90 * w / r))] if abs(s * c + r * cosd(a)) < w * 1.3], TOOLINK)
        g.caption = f"Pins {fx(2 * r, 2)} mm in diameter, {fx(2 * c, 2)} mm apart, are too big to show whole"
    g.dim(-w, base, w, base, f"{fx(2 * w, 3)}", -16)
    g.dim(w, -top, w, -r, f"infeed {fx(f, 3)}", 110)
    return g


calc = Calculator(
    "Gear cutters from two pins",
    "Sizes for making gear cutters with a two-pin tool. By Joe Smit.",
    [Choice("system", "Gears are", [("dp", "Diametral pitch"), ("m", "Metric module")]), Choice("pa", "Pressure angle", [("14.5", "14.5°"), ("20", "20°"), ("30", "30°")], "20"),
     Int("teeth", "Number of teeth on the gear", 30), Num("dp", "Diametral pitch", 24.0, show=lambda v: v.system == "dp"),
     Num("module", "Module", 1.0, "mm", show=lambda v: v.system == "m")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
