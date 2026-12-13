"""
The temperature of the water in a boiler from the pressure on its gauge. Marv wrote it to find out how hot a boiler would
have to get before its soft solder melted.

### How it works

The Clausius-Clapeyron equation: `1/T = 1/373.15 - (R / H) ln(P)`, with temperatures in kelvin, `P` the true pressure in
atmospheres (gauge pressure plus 14.696 psi, divided by 14.696), `R` the gas constant and `H` the heat needed to boil water,
40.7 kJ/mol. `H` really gets smaller as the water gets hotter, so the answer is a little low at high pressure: about 1 °F at 100 psi
and 6 °F at 350 psi, compared with steam tables.

### Credit

Written by Marv Klotz in September 2003. It was listed with the submitted software on Marv's website.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


R, H = 8.3143e-3, 40.7


def boil(p):
    """Boiling point in °C at gauge pressure p, psi."""
    return 1 / (1 / 373.15 - math.log((p + 14.696) / 14.696) * R / H) - 273.15


def compute(v, out):
    p = v.p * (14.5037738 if v.units == "bar" else 1)
    need(-14.6 < p <= 1500, "Use a gauge pressure from just above full vacuum up to 1500 psi (103 bar).")
    t = boil(p)
    out.main("Water temperature", t * 1.8 + 32, "°F", 1)
    out.main("", t, "°C", 1)
    out.value("True pressure", p + 14.696, "psi", 2)
    out.p, out.t = p, t


def draw(v, out):
    top = max(150, out.p * 1.4)
    xs = [top * i / 120 for i in range(121)]
    c = Chart("Boiling point of water", "Gauge pressure (psi)", "Temperature (°F)")
    c.line(xs, [boil(x) * 1.8 + 32 for x in xs], "water boils")
    if out.p >= 0:
        c.points([out.p], [out.t * 1.8 + 32], "your boiler")
    return c


calc = Calculator(
    "Boiler water temperature",
    "How hot the water is in a boiler at a given pressure.",
    [Num("p", "Boiler gauge pressure", 60.0), Choice("units", "Pressure in", ["psi", "bar"])],
    compute, draw)


if __name__ == "__main__":
    calc.main()
