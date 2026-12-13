"""
Cut a shallow groove of odd radius with an ordinary end mill, by tilting the mill over. The edge of a tilted end mill
sweeps out a curve that is close to part of a larger circle. It is often used for the bottoms of rifle scope
mounts, where they meet the barrel or receiver.

Enter the radius wanted, the error you can accept, and either the depth or the width of the groove. The program gives the
smallest cutter that will do it, then the tilt for the cutter you choose. Be sure the cutter is exactly on
centre, with the work level from side to side.

### How it works

With `R` the radius wanted, `r` the radius of the cutter, `D` the depth, `W` half the width, `E` the error in radius and
`A` the angle of the cutter's axis from vertical:

* smallest angle for a given error: `sin A = 1 / sqrt(1 + 8 (E/R) (R²/D²))`
* smallest cutter, at that angle: `r = R (2 + (D/R)(1/sin² A - 1)) / (2 / sin A)`
* angle for the cutter you use: `sin A = (D/r) / (1 - sqrt(1 - 2 R D/r² + (D/r)²))`
* error it leaves: `E = (R/8)(D²/R²)(1/sin² A - 1)`

Two simpler rules are shown as a check: `sin A = (R - sqrt(R² - W²)) / (r - sqrt(r² - W²))`, and for a very shallow
groove `sin A = r / R`.

### Credit

The method is by Horace K. B. "Steve" Steven, Jr. Marv Klotz wrote the program, between 2001 and 2004.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    R, E, u = v.radius, v.error, v.units
    need(R > 0 and E > 0, "The radius and the allowable error must be greater than zero.")
    if v.known == "w":
        need(0 < v.width < 2 * R, "The groove must be narrower than twice the radius.")
        D = R - math.sqrt(R * R - (v.width / 2) ** 2)
    else:
        D = v.depth
        need(0 < D < R, "The depth must be more than zero and less than the radius.")
    w = math.sqrt(R * R - (R - D) ** 2)
    sa = 1 / math.sqrt(1 + 8 * (E / R) * (R * R / (D * D)))
    r = R * (2 + (D / R) * (1 / (sa * sa) - 1)) / (2 / sa)
    out.value("Depth of cut", D, u, main=v.known == "w")
    out.value("Width of cut", 2 * w, u, main=v.known == "d")
    out.value("Smallest tilt for that error", asnd(sa), "deg")
    out.main("Smallest cutter that will do", 2 * r, u)
    c = (v.cutter or R + r) / 2
    out.heading(f"With a {fg(2 * c, 6)} {u} cutter")
    need(w < c, "That cutter is narrower than the groove.")
    need(r < c < R, f"The cutter must be between {fx(2 * r)} and {fx(2 * R)} {u} in diameter.")
    sa = min(1.0, (D / c) / (1 - math.sqrt(1 - 2 * (R * D / (c * c)) + (D / c) ** 2)))
    out.main("Tilt from vertical", asnd(sa), "deg")
    out.main("Error it leaves in the radius", (R / 8) * (D * D / (R * R)) * (1 / (sa * sa) - 1), u)
    out.value("Tilt by Steve's second method", asnd((R - math.sqrt(R * R - w * w)) / (c - math.sqrt(c * c - w * w))), "deg")
    out.value("Tilt by his first, rough method", asnd(c / R), "deg")
    out.D, out.w, out.c, out.a = D, w, c, asnd(sa)


def draw(v, out):
    R, D, w, c = v.radius, out.D, out.w, out.c
    g = Drawing("Groove, seen from the end")
    side, deep = w * 1.5, D + w * .5
    arc = [(x, y + R - D) for x, y in g.arc_pts(0, 0, R, 270 - asnd(w / R), 270 + asnd(w / R))]
    g.poly([(-side, 0), *arc, (side, 0), (side, -deep), (-side, -deep)], PART)
    g.dim(-w, 0, w, 0, fx(2 * w), 16)
    g.dim(side, 0, side, -D, fx(D), 16)
    g.text(0, -D, f"R {fg(R)}", dy=16, color=DIM)
    t = Drawing("Cutter, seen from the side")
    a, n = out.a, 3 * c
    ax, ay = sind(a), cosd(a)                                                   # along the cutter's axis
    tip = (0, 0)
    far = (-2 * c * ay, 2 * c * ax)
    t.poly([tip, far, (far[0] + n * ax, far[1] + n * ay), (n * ax, n * ay)], TOOL, TOOLINK)
    m = (far[0] / 2, far[1] / 2)
    t.axis(m[0] - c * .4 * ax, m[1] - c * .4 * ay, m[0] + n * 1.1 * ax, m[1] + n * 1.1 * ay)
    t.rect(far[0] - c * .4, -c * .5, c * 1.2, 0, PART)
    t.line(m[0], m[1], m[0], m[1] + n, SOFT, 1, DASH)
    t.angle(m[0], m[1], 90 - a, 90, f"{fx(a, 2)}°", 70)
    t.caption = "The lowest edge of the cutter makes the groove"
    return [g, t]


calc = Calculator(
    "Odd radius with an end mill",
    "Tilt an end mill to cut a groove of larger radius. Method by Steve Steven.",
    [Num("radius", "Radius wanted", 0.5625), Num("error", "Allowable error in the radius", 0.01), Choice("known", "Size of the groove by", [("d", "Depth"), ("w", "Width")]),
     Num("depth", "Depth of groove", 0.1, show=lambda v: v.known == "d"), Num("width", "Width of groove", 0.6, show=lambda v: v.known == "w"),
     Num("cutter", "Cutter diameter (blank to suggest one)", None, optional=True), Choice("units", "Units", ["in", "mm"])],
    compute, draw)


if __name__ == "__main__":
    calc.main()
