"""
Ohm's law: enter any two of voltage, current, resistance and power, and leave the other two blank.

For alternating current with a phase angle between voltage and current, enter the angle as well. The resistance
is then the impedance, and the power is the true power in watts. Leave the angle at 0 for direct current, or for
heaters and filament lamps.

### How it works

`volts = amps × ohms` and `watts = volts × amps × cos(phase angle)`.

### Credit

Written by Battle Vaughan in GW-BASIC. Marv Klotz turned it into C in February 1999.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def scaled(x, unit):
    for k, name in ((1e6, "mega"), (1e3, "kilo"), (1, ""), (1e-3, "milli"), (1e-6, "micro")):
        if x >= k or k == 1e-6:
            return x / k, name + unit


def compute(v, out):
    u, i, z, p = v.volts or None, v.amps or None, v.ohms or None, v.watts or None
    need(sum(x is not None for x in (u, i, z, p)) == 2, "Enter exactly two of the four and leave the others blank.")
    need(all(x is None or x > 0 for x in (u, i, z, p)), "Enter values greater than zero.")
    need(abs(v.phase) < 90, "The phase angle must be less than 90 degrees.")
    c = cosd(v.phase)
    if u and i: z = u / i
    elif u and z: i = u / z
    elif u: i = p / (u * c); z = u / i
    elif i and z: u = i * z
    elif i: u = p / (i * c); z = u / i
    else: i = math.sqrt(p / (z * c)); u = i * z
    p = u * i * c
    r = "Impedance" if v.phase else "Resistance"
    for name, x, unit, given in (("Voltage", u, "volts", v.volts), ("Current", i, "amps", v.amps), (r, z, "ohms", v.ohms), ("Power", p, "watts", v.watts)):
        a, b = scaled(x, unit)
        out.value(name, a, b, main=not given)
    if v.phase:
        out.value("Apparent power", u * i, "VA")
        out.value("Power factor", c)
    out.u, out.i, out.z, out.p = u, i, z, p


def draw(v, out):
    t = lambda x, unit: f"{fg(x, 4)} {unit}"
    g = Drawing("Circuit")
    g.path([(0, 0), (0, 2), (4, 2), (4, 1.4)])
    g.path([(4, .6), (4, 0), (0, 0)])
    g.circle(0, 1, .38, PART)
    g.text(0, 1, "V" if not v.phase else "~", bold=True, size=14)
    g.rect(3.8, .5, 4.2, 1.5, TOOL)
    g.line(1.4, 2, 2.2, 2, DIM, 2, None, "last")
    g.text(.5, 1, t(out.u, "V"), anchor="w", color=DIM)
    g.text(1.8, 2, t(out.i, "A"), dy=-14, color=DIM)
    g.text(3.7, 1, t(out.z, "Ω"), anchor="e", color=DIM)
    g.text(2, 0, t(out.p, "W"), dy=14, color=DIM)
    return g


calc = Calculator(
    "Ohm's law",
    "Voltage, current, resistance and power from any two of them. By Battle Vaughan.",
    [Num("phase", "Phase angle (0 for DC)", 0.0, "deg"), Num("volts", "Voltage", 12.0, "volts", optional=True), Num("amps", "Current", 2.0, "amps", optional=True),
     Num("ohms", "Resistance or impedance", None, "ohms", optional=True), Num("watts", "Power", None, "watts", optional=True)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
