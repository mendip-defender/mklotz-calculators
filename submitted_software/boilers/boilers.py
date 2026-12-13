"""
Suggested sizes for the boiler of a model steam locomotive, in steel or copper: plate thickness, tubes, superheater, stays and
their spacing.

**These are starting suggestions only.** A boiler can kill if it fails. Have the design checked by someone qualified, follow
your club's or your country's rules, and have the finished boiler tested before it is steamed.

Leave the pressure or the wall thickness blank to use the suggested one. Leave the diameter in inches over the outside of the barrel.

### How it works

* working stress: 40,000 psi for steel, or 32,000 × 0.8 for copper, divided by a safety factor of 8
* barrel wall `pressure × diameter / (2 × working stress)`, then the next thicker Birmingham gauge
* tube plates twice the wall, rounded up to the next 1/64 inch
* boiler tube bore `sqrt(length / 65)` and superheater tube bore `0.559 × scale`, rounded up to 1/32 inch
* superheater flue bore `1.77 + 0.78 ln(superheater tube)`, rounded down to 1/32 inch
* stay diameter at the bottom of the thread `0.0829 e^(6.878 × tube plate)`, then the next fine-thread screw or bolt
* stay spacing: each stay holds up a square of plate, `sqrt(stay area × working stress / pressure)`

The steam figures come from formulas fitted to steam tables.

### Credit

Written by Eugene V. "Gene" Rutkowski in BASIC in October 1993, using books by Martin Evans, Joseph Foster Nelson, Joe D. Rice and K. N. Harris,
and Machinery's Handbook.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


GAGE = [.3, .284, .259, .238, .22, .203, .18, .165, .148, .134, .12, .109, .095, .083, .072, .065, .058, .049, .042, .035,
        .032, .028, .025, .022, .02, .018, .016, .014, .013, .012, .01, .009, .008, .007, .005, .004]
SCREWS = [("#1-72", .056), ("#2-64", .067), ("#3-56", .077), ("#4-48", .086), ("#5-44", .097), ("#6-40", .107), ("#8-36", .13), ("#10-32", .152), ("#12-28", .172),
          ("1/4-28", .204), ("5/16-24", .258), ("3/8-24", .321), ("7/16-20", .373), ("1/2-20", .435), ("9/16-18", .49), ("5/8-18", .553), ("3/4-16", .669),
          ("7/8-14", .782), ("1-14", .907)]
SCALES = [("1", "1/4 in to the foot, O gauge", .25, 45), ("2", "No. 1 gauge", .394, 60), ("3", "1/2 or 17/32 in to the foot, G gauge", .5, 70),
          ("4", "3/4 in to the foot", .75, 80), ("5", "1 in to the foot", 1.0, 90), ("6", "1 1/2 in to the foot", 1.5, 100)]


def gauge(t):
    """Thinnest gauge at least t thick: (number, inches), or None."""
    n = sum(g >= t for g in GAGE)
    return (n, GAGE[n - 1]) if n else None


def cut(x):
    return math.floor(1000 * x + 1e-9) / 1000


def up32(x):
    return cut((math.floor(x * 32) + 1) / 32)


def compute(v, out):
    _, name, scale, usual = next(s for s in SCALES if s[0] == v.scale)
    steel = v.metal == "s"
    work = 40000 / 8 if steel else .8 * 32000 / 8
    p = v.p or usual
    need(p > 0 and v.od > 0 and v.tubes > 0, "The pressure, diameter and length must be greater than zero.")
    wall = p * v.od / (2 * work)
    need(wall < v.od / 4, "The barrel would have to be impossibly thick.")
    g = gauge(wall)
    t = v.wall or (g[1] if g else wall)
    need(0 < t < v.od / 2, "The wall is too thick for that diameter.")
    out.value("Working pressure", p, "psi", 0)
    if p >= 1.5 * usual:
        out.warn(f"That is a high pressure for this scale. {usual} psi is usual.")
    out.value("Working stress", work, "psi", 0)
    if not steel and int(v.scale) > 4:
        out.warn("Steel is more usual for boilers of this scale.")
    out.heading("Barrel")
    out.value("Calculated wall thickness", wall, "in")
    out.main("Barrel wall", t, f"in  ({gauge(t)[0]} gauge)" if gauge(t) else "in", 3)
    if t < wall:
        out.warn("The wall you gave is thinner than the calculated thickness.")
    if not g:
        out.warn("That is thicker than any gauge in the table.")
    plate = cut((math.floor(2 * t * 64) + 1) / 64)
    out.main("Tube plates", plate, "in", 3)
    out.heading("Tubes")
    if not 2 * v.od < v.tubes < 5 * v.od:
        out.warn("The distance between tube plates is usually 2 to 5 times the diameter.")
    tube, sup = up32(math.sqrt(v.tubes / 65)), up32(.559 * scale - 3e-5)
    flue = cut(math.floor((1.77 + .78 * math.log(sup)) * 32) / 32)
    out.main("Boiler tube bore", tube, "in", 3)
    out.main("Superheater tube bore", sup, "in", 3)
    out.main("Superheater flue bore", flue, "in", 3)
    out.heading("Stays")
    least = cut(.0829 * 2.718 ** (6.878 * plate))
    stay = next((s for s in SCREWS if least < s[1]), None)
    if stay is None:
        stay = SCREWS[-1]
        out.warn("The stays should be bigger than 1 inch, the largest in the table.")
    pitch = cut(math.floor(math.sqrt(PI / 4 * stay[1] ** 2 * work / p) * 64) / 64)
    out.main("Stay bolts", f"{stay[0]}, {'steel' if steel else 'bronze or monel'}")
    out.value("Diameter at bottom of thread", stay[1], "in", 3)
    out.main("Spacing of stays", pitch, "in", 3)
    out.heading("Steam at this pressure")
    out.value("Temperature", math.floor(130.0558 * 4.3014 ** (1 / p) * p ** .2044), "°F")
    out.value("Enthalpy", math.floor(1151.0029 * math.exp((math.log(p) - 1.1863) ** 2 / 408.8966)), "BTU/lb")
    vol = -1.31244e-8 * (p - 1420.5062) ** 2 + .0271
    if vol > 0:
        out.value("Volume, against the water it came from", math.floor(1 / vol), "times")
    out.warn("Suggestions only. Have any boiler design checked and the boiler tested before use.")
    out.t, out.tube, out.flue, out.sup, out.plate, out.pitch, out.stay = t, tube, flue, sup, plate, pitch, stay[1]


def draw(v, out):
    g = Drawing("Barrel, looking at the tube plate")
    r, t = v.od / 2, out.t
    g.circle(0, 0, r, PART2)
    g.circle(0, 0, r - t, PART)
    fr, tr = out.flue / 2, out.tube / 2
    placed = []
    n = max(1, min(4, int((2 * r * .62) / (3.2 * fr + .01))))
    for i in range(n):
        placed.append(((i - (n - 1) / 2) * 3.2 * fr, r * .18, fr))
    step = out.tube * 1.65
    if step * 30 > v.od:
        for j in range(1, 40):
            y = r * .18 - fr - step * .75 - (j - 1) * step * .87
            for i in range(-30, 31):
                x = (i + (j % 2) / 2) * step
                if math.hypot(x, y) < r - t - step * .7:
                    placed.append((x, y, tr))
    for x, y, q in placed:
        g.circle(x, y, q, HOLE, width=1)
        if q == fr:
            g.circle(x, y, min(out.sup / 2, fr * .8), TOOL, TOOLINK, 1)
    g.dim(-r, -r, r, -r, f"ø {fg(v.od)} in", -14)
    g.leader(0, r - t / 2, f"wall {fx(t, 3)} in", 60, -16)
    g.caption = "The number and layout of the tubes are only to give the idea"
    s = Drawing("Spacing of stays")
    q = out.pitch
    s.rect(-q * .6, -q * .6, q * 2.6, q * 1.6, PART)
    for i in range(3):
        for j in range(2):
            s.circle(i * q, j * q, out.stay / 2, PART2)
    s.dim(0, 0, q, 0, f"{fx(q, 3)} in", -26)
    s.dim(0, 0, 0, q, f"{fx(q, 3)} in", 26)
    return [g, s]


calc = Calculator(
    "Model locomotive boiler",
    "Suggested sizes for a model locomotive boiler. By Gene Rutkowski.",
    [Choice("scale", "Scale", [(s[0], s[1]) for s in SCALES], "4"), Choice("metal", "Boiler made of", [("s", "Steel"), ("c", "Copper")], "c"),
     Num("p", "Working pressure (blank for the usual one)", None, "psi", optional=True), Num("od", "Outside diameter of barrel", 4.0, "in"),
     Num("wall", "Wall thickness (blank for the suggested one)", None, "in", optional=True), Num("tubes", "Distance between tube plates", 12.0, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
