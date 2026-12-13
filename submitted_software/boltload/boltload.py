"""
How a load is shared between a group of bolts, when the load is not at the middle of the group. It works in three dimensions: the bolts can be
anywhere, and the load can push in any direction at any point.

The part being held is taken as rigid, and each bolt as a spring. The stiffness in X, Y and Z is normally 1 for every bolt. Give one bolt 0 in a direction if it cannot take load that way,
for example in a slotted hole.

In the bolt list, each line is `x, y, z, stiffness in x, in y, in z, axis`. The axis is the way the bolt points: 1 for X, 2 for Y, 3 for Z, or 0 if it is not known. With an axis,
the load is split into a pull along the bolt and a shear across it.

### How it works

Under load the part moves a little and turns a little. Each bolt's load is its stiffness times how far the part moves there. The six unknowns, three movements and three
turns, are found from six equations, as the bolt loads must add up to the applied load and have the same turning effect about every axis.

It gives the loads only. Friction, tightening of the bolts and prying are left out, and it does not say whether a bolt is strong enough.

### Credit and conditions

After BoltLoad by Richard Williams, copyright R.W.W., March 2003, which may be used and shared free of charge for **non-commercial use**. Commercial use has to be agreed with the author.
**This is a changed version.** It was written afresh and solves the equations directly where the original closes in on the answer in steps. Richard Williams has not checked it.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def solve(a, b):
    """Gaussian elimination with pivoting. None if the equations do not settle one answer."""
    n = len(b)
    m = [list(r) + [x] for r, x in zip(a, b)]
    size = max(abs(x) for r in a for x in r) or 1
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(m[k][i]))
        if abs(m[p][i]) < 1e-10 * size:
            return None
        m[i], m[p] = m[p], m[i]
        for k in range(n):
            if k != i:
                f = m[k][i] / m[i][i]
                m[k] = [x - f * y for x, y in zip(m[k], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]


def share(bolts, at, load):
    """Load on each bolt. Movement at r (from the middle of the group) is d + turn x r."""
    n = len(bolts)
    mid = [sum(b[i] for b in bolts) / n for i in range(3)]
    size = max(max(abs(b[i] - mid[i]) for b in bolts) for i in range(3)) or 1
    rows, rhs = [[0.0] * 6 for _ in range(6)], [0.0] * 6
    maps = []
    for b in bolts:
        x, y, z = ((b[i] - mid[i]) / size for i in range(3))
        m = [[1, 0, 0, 0, z, -y], [0, 1, 0, -z, 0, x], [0, 0, 1, y, -x, 0]]     # movement in x, y, z from the six unknowns
        maps.append(m)
        for i in range(3):
            for p in range(6):
                for q in range(6):
                    rows[p][q] += b[3 + i] * m[i][p] * m[i][q]
    x, y, z = ((at[i] - mid[i]) / size for i in range(3))
    m = [[1, 0, 0, 0, z, -y], [0, 1, 0, -z, 0, x], [0, 0, 1, y, -x, 0]]
    for i in range(3):
        for p in range(6):
            rhs[p] += load[i] * m[i][p]
    u = solve(rows, rhs)
    return u and [[b[3 + i] * sum(c * d for c, d in zip(m[i], u)) for i in range(3)] for b, m in zip(bolts, maps)]


def compute(v, out):
    bolts = [[atof(x) for x in r] for r in data_rows(v.data)]
    need(len(bolts) >= 3, "Enter at least three bolts.")
    need(len(bolts) <= 200, "Enter no more than 200 bolts.")
    need(all(len(b) in (3, 6, 7, 8) for b in bolts), "Each bolt needs x, y, z, three stiffnesses and an axis.")
    bolts = [(b + [1, 1, 1, 0][len(b) - 3:] if len(b) < 7 else b)[:7] for b in bolts]
    need(all(b[i] >= 0 for b in bolts for i in (3, 4, 5)), "The stiffnesses cannot be negative.")
    need(all(b[6] in (0, 1, 2, 3) for b in bolts), "The axis must be 0, 1, 2 or 3.")
    at, load = (v.px, v.py, v.pz), (v.fx, v.fy, v.fz)
    need(any(load), "Enter a load in at least one direction.")
    f = share(bolts, at, load)
    need(f, "These bolts cannot hold the load steady. They must not all be in one line, and need some stiffness in every direction.")
    res = [math.sqrt(sum(x * x for x in q)) for q in f]
    k = max(range(len(f)), key=lambda i: res[i])
    out.main("Most heavily loaded bolt", str(k + 1))
    out.main("Load on it", res[k])
    out.table(["Bolt", "X", "Y", "Z", "Total"], [(str(i + 1), *q, t) for i, (q, t) in enumerate(zip(f, res))], title="Load on each bolt")
    rows = []
    for i, (b, q) in enumerate(zip(bolts, f)):
        if b[6]:
            a = int(b[6]) - 1
            rows.append((str(i + 1), "XYZ"[a], q[a], math.sqrt(sum(x * x for j, x in enumerate(q) if j != a))))
    if rows:
        out.table(["Bolt", "Axis", "Along the bolt", "Shear"], rows, title="Bolts with a known direction")
    rows = [(str(i + 1), math.hypot(q[0], q[1]), math.hypot(q[0], q[2]), math.hypot(q[1], q[2])) for i, (b, q) in enumerate(zip(bolts, f)) if not b[6]]
    if rows:
        out.table(["Bolt", "In XY plane", "In XZ plane", "In YZ plane"], rows, title="Bolts with no direction given")
    out.text("Non-commercial use only. See Help for the conditions.")
    out.bolts, out.f = bolts, f


def draw(v, out):
    views = []
    at, load = (v.px, v.py, v.pz), (v.fx, v.fy, v.fz)
    big = max(max(abs(x) for x in q) for q in out.f) or 1
    for i, j in ((0, 1), (0, 2), (1, 2)):
        xs = [b[i] for b in out.bolts] + [at[i]]
        ys = [b[j] for b in out.bolts] + [at[j]]
        size = max(max(xs) - min(xs), max(ys) - min(ys))
        if len({(round(b[i], 6), round(b[j], 6)) for b in out.bolts}) < 3:
            continue
        g = Drawing(f"{'XYZ'[i]} across, {'XYZ'[j]} up")
        seen = {}
        for n, (b, q) in enumerate(zip(out.bolts, out.f)):
            x, y = b[i], b[j]
            g.circle(x, y, size * .03, PART)
            if math.hypot(q[i], q[j]) > big * .02:
                g.line(x, y, x + q[i] / big * size * .22, y + q[j] / big * size * .22, DIM, 2, None, "last")
            seen.setdefault((round(x, 6), round(y, 6)), []).append(str(n + 1))
        for (x, y), names in seen.items():
            g.text(x, y, ",".join(names), dx=-9, dy=11, size=11)
        g.cross(at[i], at[j], 8, TOOLINK)
        t = math.hypot(load[i], load[j])
        if t:
            g.line(at[i], at[j], at[i] + load[i] / t * size * .3, at[j] + load[j] / t * size * .3, TOOLINK, 2.4, None, "last")
        g.caption = "Orange: applied load. Blue: load on each bolt."
        views.append(g)
    return views[:2]


calc = Calculator(
    "Loads in a group of bolts",
    "How an off-centre load is shared between bolts. After Richard Williams.",
    [Num("px", "Load acts at X", 6.0), Num("py", "Load acts at Y", 2.0), Num("pz", "Load acts at Z", 3.0), Num("fx", "Load in X direction", 0.0), Num("fy", "Load in Y direction", -100.0), Num("fz", "Load in Z direction", 0.0),
     Data("data", "Bolts: x, y, z, stiffness x, y, z, axis", text="0, 0, 0, 1, 1, 1, 3\n4, 0, 0, 1, 1, 1, 3\n4, 4, 0, 1, 1, 1, 3\n0, 4, 0, 1, 1, 1, 3\n")],
    compute, draw)


if __name__ == "__main__":
    calc.main()
