"""
Road speed, engine speed, axle ratio, tyre size and overdrive ratio for a vehicle. Enter any four and leave the unknown one blank.

* For the tyre, measure from the road to the middle of the hub and double it. That allows for the tyre squashing under load.
* The overdrive ratio is turns of the engine for each turn of the propeller shaft, so it is below 1 for an overdrive and 1 for direct
  drive. You can put in a lower gear's ratio instead, for example 2.80 for first gear.
* Without a locked torque converter, an automatic slips. A value of 1.10 in place of 1 allows for 10%.

### How it works

`mph = rpm × π × tyre diameter × 60 / (63360 × axle ratio × overdrive ratio)`. There are 63,360 inches in a mile.

### Credit

After the Redneck Gear Ratio Calculator by Marv Windecker, version 2.20, 1997. That program came without its source code, so this one
was written from its description.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


K = PI * 60 / 63360


def compute(v, out):
    a, s, m, t, o = v.axle or None, v.rpm or None, v.mph or None, v.tyre or None, v.od or None
    need(sum(x is None for x in (a, s, m, t, o)) == 1, "Enter exactly four items and leave the unknown one blank.")
    need(all(x is None or x > 0 for x in (a, s, m, t, o)), "Enter values greater than zero.")
    if a is None: a = s * t * K / (m * o)
    elif s is None: s = m * a * o / (t * K)
    elif m is None: m = s * t * K / (a * o)
    elif t is None: t = m * a * o / (s * K)
    else: o = s * t * K / (a * m)
    out.value("Axle ratio", a, "to 1", 3, main=not v.axle)
    out.value("Engine speed", s, "rpm", 0, main=not v.rpm)
    out.value("Road speed", m, "mph", 1, main=not v.mph)
    out.value("", m * 1.609344, "km/h", 1)
    out.value("Tyre diameter", t, "in", 1, main=not v.tyre)
    out.value("Overdrive ratio", o, "to 1", 3, main=not v.od)
    out.value("Speed for each 1000 rpm", 1000 * m / s, "mph", 2)
    out.a, out.s, out.m, out.t, out.o = a, s, m, t, o


def draw(v, out):
    c = Chart("Road speed in this gear", "Engine speed (rpm)", "Road speed (mph)")
    top = max(1000, out.s * 1.6)
    c.line([0, top], [0, top * out.m / out.s], "road speed")
    c.points([out.s], [out.m], "your figures")
    return c


calc = Calculator(
    "Vehicle gearing",
    "Road speed, rpm, axle ratio, tyres and overdrive. After Marv Windecker.",
    [Num("axle", "Axle ratio", 3.23, "to 1", optional=True), Num("rpm", "Engine speed", 2500.0, "rpm", optional=True), Num("mph", "Road speed", None, "mph", optional=True),
     Num("tyre", "Tyre diameter", 29.0, "in", optional=True), Num("od", "Overdrive ratio", 1.0, "to 1", optional=True)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
