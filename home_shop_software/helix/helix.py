"""
Flat rings for making an auger (screw conveyor). Cut each ring from sheet, slit it along a radius, pull
it out along the shaft until it forms the screw, and weld it on.

Two answers are given. Use any units, but the same ones throughout.

* **Marv's ring** is a complete ring. Its edges are the right length for one turn of the screw, but it is
  narrower than the finished flight, so the metal has to stretch across its width as well.
* **The full-width ring** is as wide as the finished flight, and its edges are also the right length once
  a wedge is cut out. Leave the wedge in and the ring makes a little more than one turn.

Neither allows for the metal stretching as it is pulled into shape, so make a trial piece first.

### How it works

In one turn, an edge of diameter `D` on a screw of pitch `P` follows a helix of length
`L = sqrt( (π D)² + P² )`. With `L1` the length at the outside, `L2` the length at the shaft and
`W` the width of the flight, `(outside diameter - shaft diameter) / 2`:

* Marv's ring has diameters `L1 / π` and `L2 / π`
* the full-width ring has inside radius `r = W L2 / (L1 - L2)` and outside radius `r + W`, and covers an
  angle of `L2 / r` radians
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.od > v.id >= 0, "The outside diameter must be bigger than the shaft diameter.")
    need(v.pitch > 0, "The pitch must be greater than zero.")
    l1, l2 = math.hypot(PI * v.od, v.pitch), math.hypot(PI * v.id, v.pitch)
    w = (v.od - v.id) / 2
    r = w * l2 / (l1 - l2)
    ang = l2 / r * DPR
    out.heading("Marv's ring (complete)")
    out.main("Outside diameter of flight pattern", l1 / PI)
    out.main("Inside diameter of flight pattern", l2 / PI)
    out.value("Width of ring", (l1 - l2) / TWOPI)
    out.heading("Full-width ring (with a wedge cut out)")
    out.main("Outside diameter", 2 * (r + w))
    out.main("Inside diameter", 2 * r)
    out.value("Width of ring", w)
    out.main("Wedge to cut out", 360 - ang, "deg")
    out.value("Turns made if the wedge is left in", 360 / ang)
    out.heading("Finished screw")
    out.value("Width of flight", w)
    out.value("Length of outer edge, one turn", l1)
    out.value("Length of inner edge, one turn", l2)
    out.l1, out.l2, out.r, out.w, out.ang = l1, l2, r, w, ang


def draw(v, out):
    m = Drawing("Marv's ring")
    a, b = out.l1 / TWOPI, out.l2 / TWOPI
    m.circle(0, 0, a, PART)
    m.circle(0, 0, b, HOLE)
    m.line(0, b, 0, a, TOOLINK, 2)
    m.leader(0, (a + b) / 2, "slit", 40, -34, TOOLINK)
    m.cross(0, 0)
    m.dim(-a, 0, a, 0, f"ø {fx(2 * a)}", -150)
    m.dim(-b, 0, b, 0, f"ø {fx(2 * b)}")

    f = Drawing("Full-width ring")
    r, q, cut = out.r, out.r + out.w, 360 - out.ang
    s = 90 + cut / 2
    f.sector(0, 0, q, s, s + out.ang, PART, inner=r)
    f.line(0, 0, q * cosd(s), q * sind(s), SOFT, 1, DASH)
    f.line(0, 0, q * cosd(s - cut), q * sind(s - cut), SOFT, 1, DASH)
    f.cross(0, 0)
    f.angle(0, 0, s - cut, s, f"{fx(cut, 2)}°", 60)
    f.dim(-q, 0, q, 0, f"ø {fx(2 * q)}", -150)
    f.dim(-r, 0, r, 0, f"ø {fx(2 * r)}")

    g = Drawing("Finished auger")
    p, big, small = v.pitch, v.od / 2, v.id / 2

    def half(mid, fill):
        """Half a turn of the flight, seen from the side, centred on `mid` turns along the shaft."""
        t = [mid * 360 - 90 + 180 * i / 40 for i in range(41)]
        g.poly([(p * x / 360, big * sind(x)) for x in t] + [(p * x / 360, small * sind(x)) for x in reversed(t)], fill)

    for i in range(3):
        half(i - .5, PART2)
    if small:
        g.rect(-p * .95, -small, 2.45 * p, small, TOOL)
    for i in range(3):
        half(i, PART)
    g.axis(-p * 1.05, 0, 2.55 * p, 0)
    g.dim(p * .25, big, p * 1.25, big, f"pitch {fg(v.pitch)}", 16)
    g.dim(-p * .95, -big, -p * .95, big, f"ø {fg(v.od)}", 14)
    if small:
        g.dim(2.45 * p, -small, 2.45 * p, small, f"ø {fg(v.id)}", -14)
    return [m, f, g]


calc = Calculator(
    "Auger flights",
    "Flat rings to cut, slit and stretch into the screw of an auger.",
    [Num("od", "Outside diameter of finished helix", 18.0), Num("id", "Inside diameter of finished helix (shaft)", 6.0),
     Num("pitch", "Pitch of finished helix", 18.0)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
