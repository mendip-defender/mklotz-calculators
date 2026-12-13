"""
The power a steam engine could make, roughly, from its steam pressure, size and speed.

It assumes full steam pressure for the whole stroke and no friction, so a real engine gives a good deal less.

### How it works

`horsepower = pressure × stroke (ft) × piston area × strokes per minute / 33000`, for each end of the cylinder that gets steam.
The end with the piston rod has a slightly smaller area.

Count one stroke per minute, for each end, for every turn of the crank. A double-acting engine running at 1000 rpm is 1000 here.

### Credit

Modelled on a program by Don Nichols. Marv Klotz wrote this one in May 2002, and Don checked it and agreed to its publication.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    need(v.p > 0 and v.stroke > 0 and v.spm > 0 and v.d > 0, "Pressure, stroke, speed and piston diameter must be greater than zero.")
    need(0 <= v.rod < v.d, "The rod must be thinner than the piston.")
    hp = lambda a: v.p * v.stroke / 12 * a * v.spm / 33000
    a1 = PI / 4 * v.d ** 2
    a2 = a1 - PI / 4 * v.rod ** 2 if v.rod else 0
    out.value("Power from the head end", hp(a1), "hp")
    out.value("Power from the rod end", hp(a2), "hp")
    out.main("Total power", hp(a1) + hp(a2), "hp")
    out.value("", 745.6999 * (hp(a1) + hp(a2)), "watts", 1)
    out.value("Push on the piston, head end", v.p * a1, "lbf", 1)
    if a2:
        out.value("Push on the piston, rod end", v.p * a2, "lbf", 1)


def draw(v, out):
    g = Drawing("Double acting" if v.rod else "Single acting")
    r, s = v.d / 2, v.stroke
    t, w = v.d * .12, v.d * .3
    end = s + w
    g.rect(-t, -r - t, end + (t if v.rod else 0), r + t, PART)
    g.rect(0, -r, end, r, WATER if v.rod else HOLE)
    x = s * .45
    g.rect(0, -r, x, r, WATER)
    rod = v.rod / 2 or v.d * .08
    g.rect(x + w, -rod, end + s * .9 + t, rod, PART2)
    g.rect(x, -r, x + w, r, PART2)
    g.dim(-t, -r, -t, r, f"ø {fg(v.d)} in", 18)
    g.dim(0, r + t, s, r + t, f"stroke {fg(s)} in", 16)
    g.text(x / 2, 0, f"{fg(v.p)} psi", color=DIM, size=11)
    if v.rod:
        g.text(end + s * .9, -rod, f"rod ø {fg(v.rod)}", dy=14, color=DIM, size=11, anchor="e")
    return g


calc = Calculator(
    "Steam engine power",
    "Rough horsepower of a steam engine. After a program by Don Nichols.",
    [Num("p", "Steam pressure", 60.0, "psi"), Num("stroke", "Stroke", 1.5, "in"), Num("spm", "Strokes per minute, for each end", 1000.0),
     Num("d", "Piston diameter", 1.5, "in"), Num("rod", "Piston rod diameter (0 if single acting)", 0.25, "in")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
