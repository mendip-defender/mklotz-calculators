"""
Stiffness of a coil spring you already have, from three measurements: its outside diameter, the thickness of the wire and
its length when squeezed solid.

Dave Baker worked the formula out from many measurements, mainly of engine valve springs and some suspension springs. Most springs
get a little stiffer as they close. Dave found valve springs about 10% stiffer over their last quarter inch of travel than their first.

### How it works

With sizes in millimetres, wire `d`, mean diameter `D` (outside diameter less the wire) and closed length `L`:

* working coils `N = L / d - 1.7`, which allows for the dead coils at each end
* stiffness `60000 d⁴ / (D³ N)` pounds per inch

### Credit

The formula is by Dave Baker of Puma Race Engines. Marv Klotz wrote the program in August 2003, with Dave's permission.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def compute(v, out):
    k = 25.4 if v.units == "in" else 1
    od, d, n = v.od * k, v.wire * k, v.closed * k
    need(0 < d < od / 2, "The wire must be thinner than half the spring's diameter.")
    c = n / d - 1.7
    need(c > 0, "The closed length is too short for a spring with this wire.")
    s = d ** 4 / (od - d) ** 3 / c * 6e4
    out.main("Spring stiffness", s, "lbf/in", 3)
    out.value("", s * 4.4482216 / 25.4, "N/mm", 3)
    out.value("Working coils", c, "", 2)
    out.value("Mean diameter of coils", (od - d) / k, v.units)
    out.value("Load to compress it by a tenth of its closed length", s * n / 25.4 / 10, "lbf", 2)
    out.s, out.turns = s, n / d


def draw(v, out):
    g = Drawing("Spring squeezed solid")
    n, r, w = max(2, min(40, round(out.turns))), v.od / 2, v.closed / max(2, min(40, round(out.turns)))
    for i in range(n):
        g.rect(-r, i * w, r, (i + 1) * w, PART)
    g.dim(-r, v.closed, r, v.closed, f"ø {fg(v.od)} {v.units}", 16)
    g.dim(r, 0, r, v.closed, f"{fg(v.closed)} {v.units}", -16)
    g.dim(-r, 0, -r, w, f"wire {fg(v.wire)}", 16)
    c = Chart("Load against compression", f"Compressed by ({v.units})", "Load (lbf)")
    end = v.closed
    c.line([0, end], [0, out.s * end / (1 if v.units == "in" else 25.4)], "load")
    return [g, c]


calc = Calculator(
    "Spring stiffness",
    "Stiffness of a coil spring from its size. Formula by Dave Baker.",
    [Num("od", "Outside diameter of spring", 1.34), Num("wire", "Wire diameter", 0.157), Num("closed", "Length with the coils closed", 1.1), Choice("units", "Units", ["in", "mm"])],
    compute, draw)


if __name__ == "__main__":
    calc.main()
