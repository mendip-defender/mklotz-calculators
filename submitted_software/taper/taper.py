"""
Cylindrical tapers: enter any three items and leave the rest blank. Of the last three (taper, included angle and
taper angle) only one can be given, as they all say the same thing.

The taper per inch is the same number in any units, for example 0.05 inch per inch is also 0.05 mm per mm.

### How it works

`taper = (large diameter - small diameter) / length`, and the included angle is `2 atan(taper / 2)`. The taper angle,
between the side and the centre line, is half of that.

The tailstock setover is half the difference in diameter. That is right when the taper runs the whole length between
centres. For a taper on part of a longer bar, multiply it by `length between centres / length of taper`.

### Self-holding tapers

A taper holds by itself if its taper angle is less than `atan(friction coefficient)`. For steel on steel, with a
coefficient of 0.15, that is about 8.5 degrees. The original notes below list other metals, and the sizes of Morse,
Brown & Sharpe, Jarno and Jacobs tapers.

### Credit

Written by Battle Vaughan in GW-BASIC. Marv Klotz turned it into C in February 1999.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    ds, dl, n = v.ds or None, v.dl or None, v.length or None
    slope = [x for x in (v.taper, v.angle, v.phi) if x]
    need(len(slope) < 2, "Give only one of taper, included angle and taper angle.")
    need(sum(x is not None for x in (ds, dl, n)) + len(slope) == 3, "Enter exactly three items and leave the others blank.")
    need(all(x is None or x > 0 for x in (ds, dl, n, *slope)), "Enter values greater than zero.")
    need((v.angle or 0) < 180 and (v.phi or 0) < 90, "That angle is too large.")
    t = v.taper or (2 * tand(v.angle / 2) if v.angle else 2 * tand(v.phi) if v.phi else (dl - ds) / n if ds and dl else None)
    if n is None: n = (dl - ds) / t
    if dl is None: dl = ds + t * n
    if ds is None: ds = dl - t * n
    need(dl > ds, "The large diameter must be bigger than the small one.")
    need(ds > 0, "The taper comes to a point before that length.")
    u, phi = v.units, atand(t / 2)
    out.value("Small diameter", ds, u, main=not v.ds)
    out.value("Large diameter", dl, u, main=not v.dl)
    out.value("Length", n, u, main=not v.length)
    out.value("Taper", t, f"{u}/{u}", main=not v.taper)
    if u == "in":
        out.value("Taper per foot", 12 * t, "in/ft")
    out.value("Included angle", 2 * phi, "deg", main=not v.angle)
    out.value("Taper angle", phi, "deg")
    out.value("Tailstock setover", (dl - ds) / 2, u)
    out.text("Steel on steel should hold by itself." if phi < atand(.15) else "Too steep to hold by itself, steel on steel.")
    out.ds, out.dl, out.n, out.phi = ds, dl, n, phi


def draw(v, out):
    g = Drawing("Taper")
    a, b, n = out.ds / 2, out.dl / 2, out.n
    g.poly([(0, -b), (0, b), (n, a), (n, -a)], PART)
    g.axis(-n * .06, 0, n * 1.06, 0)
    g.dim(0, -b, 0, b, f"ø {fx(out.dl)}", 16)
    g.dim(n, -a, n, a, f"ø {fx(out.ds)}", -16)
    g.dim(0, -b, n, -b, f"{fx(n)}", -16)
    g.leader(n / 2, (a + b) / 2, f"{fx(2 * out.phi, 4)}° included", 30, -30)
    return g


calc = Calculator(
    "Cylindrical tapers",
    "Diameters, length, taper and angle of a taper from any three. By Battle Vaughan.",
    [Num("ds", "Small diameter", 0.572, optional=True), Num("dl", "Large diameter", 0.7, optional=True), Num("length", "Length", 2.5625, optional=True),
     Num("taper", "Taper per unit of length", None, optional=True), Num("angle", "Included angle", None, "deg", optional=True),
     Num("phi", "Taper angle (half the included angle)", None, "deg", optional=True), Choice("units", "Units", ["in", "mm"])],
    compute, draw)


if __name__ == "__main__":
    calc.main()
