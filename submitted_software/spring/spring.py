"""
Design a round-wire compression spring or a leaf spring.

* **Coil spring, find the wire:** give the load, outside diameter, free length and how far it should compress.
* **Coil spring, wire known:** give the size, wire and number of coils. The program gives the movement under load.
* **Leaf spring:** give the size and number of leaves. The program gives the greatest load and the movement.

The coil figures are for steel wire up to 0.299 inch, with the ends ground square.

### How it works

Coil springs, with load `F`, mean diameter `D`, wire `d` and `N` full coils:

* movement `8 F N D³ / (G d⁴)`, with `G` 11,500,000 psi
* stress `8 F D K / (π d³)`, where `K = 2.120672 (D/d)^-0.268606` allows for the curve of the wire
* allowable stress for average service `43094 - 11037 ln d` psi

Leaf springs, with `n` leaves of width `b` and thickness `t`, span `L` between the supports and allowable stress `S`:

* greatest load, at the middle, `2 S b t² n / (3 L)`
* movement at that load `S L² / (4 E t)`

`S` is 80,000 psi and `E` 25,400,000 psi for steel, and 31,000 and 7,000,000 psi for phosphor bronze. A full elliptical
spring (two sets, bowed apart) carries the same load and moves twice as far.

The DOS program asks for half the length of a leaf spring, from the middle to one support. Its formulas need the whole span, so following that
prompt gave twice the safe load. Enter the whole span here.

### Credit

Written by Eugene V. "Gene" Rutkowski in BASIC in December 1991, from Machinery's Handbook, 13th edition. Marv Klotz turned it
into C in November 1998.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


G = 11500000.0


def allowed(d):
    return 43094 - 11037 * math.log(d)


def whal(c):
    return 2.120672 * c ** -0.268606


def coil(v, out):
    need(v.load > 0 and v.od > 0 and v.length > 0, "The load, diameter and length must be greater than zero.")
    if v.kind == "find":
        need(v.defl > 0, "The movement must be greater than zero.")
        d = (8 * v.load * .8 * v.od * 1.5 / (PI * 69000)) ** (1 / 3)
        for _ in range(500):
            need(0 < d < v.od / 2, "No wire is strong enough for this load at this diameter.")
            m = v.od - d
            s = math.floor(allowed(d))
            need(s > 0, "No wire is strong enough for this load at this diameter.")
            n = (8 * v.load * m * whal(m / d) / (PI * s)) ** (1 / 3)
            if abs(d - n) / n <= .0005:
                break
            d = n
        dmin = d2 = n
        coils = math.ceil(.5 * (.5 * (v.length / dmin - 1) + 4))
        for _ in range(5000):
            need(coils > 1, "The spring is too short for this load and movement.")
            need(0 < d2 < v.od, "No sensible wire size gives that movement.")
            d3 = (8 * v.load * coils * (v.od - d2) ** 3 / (v.defl * G)) ** .25
            if abs(d3 - d2) > .0005:
                d2 = (d3 + d2) / 2
            elif d3 * (2 * coils - 1) > v.length:
                coils -= 1
            else:
                break
        else:
            raise CalcError("No wire size settles for these figures.")
        d, defl = d3, v.defl
        out.main("Wire for that movement", d, "in")
        out.value("Smallest wire for the load", dmin, "in")
        if d < dmin:
            out.warn("The wire that gives this movement is too thin for the load, so the spring would be overstressed.")
        if d > .299:
            out.warn("The figures are only meant for wire up to 0.299 in.")
    else:
        d, coils = v.wire, v.coils
        need(0 < d <= .299, "The wire must be no thicker than 0.299 in.")
        need(d < v.od / 2 and coils > 1, "Check the wire, diameter and number of coils.")
        defl = 8 * v.load * coils * (v.od - d) ** 3 / (G * d ** 4)
        out.main("Movement under load", defl, "in")
    m = v.od - d
    stress, ok = 8 * v.load * m * whal(m / d) / (PI * d ** 3), math.floor(allowed(d))
    solid = (coils + 1) * d
    out.value("Number of full coils", coils, places=0 if coils == int(coils) else 2)
    out.value("Pitch of coils", v.length / (coils - 1), "in/coil")
    out.value("Stress in wire", stress, "psi", 0, main=True)
    out.value("Allowable stress for this wire", ok, "psi", 0)
    out.value("Stiffness", v.load / defl, "lbf/in", 2)
    out.value("Length under load", v.length - defl, "in")
    out.value("Length with coils closed, about", solid, "in")
    if v.kind != "find":
        if stress > ok:
            out.warn("The wire is overstressed at this load.")
        if v.length - defl < solid:
            out.warn("The coils close up before the spring takes this load.")
    out.d, out.coils, out.defl = d, coils, defl


def leaf(v, out):
    need(min(v.t, v.b, v.span, v.n) > 0, "All the sizes must be greater than zero.")
    need(v.t <= .9, "The leaves must be no thicker than 0.9 in.")
    s, e = (31000, 7000000) if v.mat == "b" else (80000, 25400000)
    load, defl = 2 * s * v.b * v.t ** 2 * v.n / (3 * v.span), s * v.span ** 2 / (4 * e * v.t)
    out.main("Greatest load", load, "lbf")
    out.main("Movement at that load", defl, "in")
    out.value("Movement, full elliptical spring", 2 * defl, "in")
    out.value("Stiffness", load / defl, "lbf/in")
    out.value("Allowable stress", s, "psi", 0)
    out.value("Modulus of elasticity", e, "psi", 0)
    if defl > v.span / 4:
        out.warn("That is a very large movement for the span, so the figures will not be accurate.")
    out.defl = defl


def compute(v, out):
    (leaf if v.kind == "leaf" else coil)(v, out)


def side_view(g, x, od, d, length, coils, label, dim):
    """One coil spring standing on y = 0."""
    r, n = (od - d) / 2, max(1, min(60, round(coils)))
    p = max(length - d, d) / n
    for i in range(n):
        y = d / 2 + i * p
        g.line(x - r, y, x + r, y + p / 2, SOFT, 1.4)
        g.line(x + r, y + p / 2, x - r, y + p, INK, 3.2)
    g.dim(x + dim * od / 2, 0, x + dim * od / 2, length, label, -24 * dim)


def draw(v, out):
    if v.kind == "leaf":
        g = Drawing("Half elliptical spring, at rest and at full load")
        h = out.defl
        bow = lambda y, s: [(s * v.span / 2 * i / 20, y * (1 - (i / 20) ** 2)) for i in range(-20, 21)]
        for k in range(int(min(v.n, 12))):
            g.path([(x, y + k * v.t * 1.6) for x, y in bow(h, 1 - k / max(v.n, 1))], INK, 2)
        g.line(-v.span / 2, 0, v.span / 2, 0, SOFT, 1, DASH)
        g.dim(-v.span / 2, 0, v.span / 2, 0, f"span {fg(v.span)} in", -18)
        g.dim(0, 0, 0, h, f"{fx(h)} in", -18)
        return g
    g = Drawing("Free and loaded")
    short = max(v.length - out.defl, out.d * 2)
    side_view(g, 0, v.od, out.d, v.length, out.coils, f"{fg(v.length)} in", -1)
    side_view(g, v.od * 1.9, v.od, out.d, short, out.coils, f"{fx(v.length - out.defl, 3)} in", 1)
    g.dim(-v.od / 2, 0, v.od / 2, 0, f"ø {fg(v.od)}", -16)
    return g


coils = lambda v: v.kind != "leaf"
calc = Calculator(
    "Coil and leaf springs",
    "Design a compression or leaf spring. By Gene Rutkowski.",
    [Choice("kind", "Spring", [("find", "Coil, find the wire size"), ("known", "Coil, wire size known"), ("leaf", "Leaf spring")]),
     Num("load", "Load", 20.0, "lbf", show=coils), Num("od", "Outside diameter", 0.75, "in", show=coils), Num("length", "Free length", 2.5, "in", show=coils),
     Num("defl", "Movement under load", 0.75, "in", show=lambda v: v.kind == "find"), Num("wire", "Wire diameter", 0.08, "in", show=lambda v: v.kind == "known"),
     Num("coils", "Number of full coils", 10.0, show=lambda v: v.kind == "known"),
     Choice("mat", "Leaf material", [("s", "Carbon steel"), ("b", "Phosphor bronze")], show=lambda v: v.kind == "leaf"),
     Num("t", "Thickness of each leaf", 0.0359, "in", show=lambda v: v.kind == "leaf"), Num("b", "Width of leaves", 0.5, "in", show=lambda v: v.kind == "leaf"),
     Num("span", "Span between the supports", 4.0, "in", show=lambda v: v.kind == "leaf"), Int("n", "Number of leaves", 5, show=lambda v: v.kind == "leaf")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
