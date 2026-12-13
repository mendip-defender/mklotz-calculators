"""
Find the flat shape to cut for a plate that will be bent round formers, such as a plank or panel of a multi-chine boat. The plate must
bend in one direction only, along its length.

Put the boat or other part so that X runs along the plate. Then describe the two long edges, with at least two points on each: `TOP` on a line of its own, then `x, y, z` for each point, then `BOTTOM` and
its points. X must get bigger from point to point. Both edges must start at the same X and finish at the same X. A pointed end has both
edges at the same point. For a sloping end, carry one of the edges round the corner.

A smooth curve is drawn through the points, so give more of them where an edge bends sharply.

The result is a table of points to mark out on the flat sheet and join up. X runs along the sheet.

### How it works

At any X, the plate is taken to be straight from one edge to the other. It is cut into many narrow strips in that way. Each strip is laid out
flat beside the last, as two triangles with sides of their true length. The curve between two points is a cubic through the four nearest.

The plate should not curve tighter than about 100 times its thickness, and the sheet should stretch the same in all directions.

### The fit check

A real plate can only bend one way at a time. If the shape also twists, the straight lines from edge to edge are not really where the plate wants to bend. *Worst mismatch*
compares the corner-to-corner lengths on the flat and on the curved plate. If it is not small against the plate's thickness, try a paper model first.

### Credit and conditions

After the Plate Development Tool by Richard Williams, copyright R.W.W., November 2002, revised in May 2003. It may be used, shared and changed free of charge for **non-commercial use**, and may
not be sold. Commercial use has to be agreed with the author. **This is a changed version, and the accuracy of the changes has not been verified by Richard Williams.** It was written
afresh from the description of the method. The file is called `platedev.py` here because Marv's collection already has a `plate`. The original reads and writes DXF drawing files, finds the edges itself, and works outwards from the middle.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def edges(text):
    top, bottom, now = [], [], None
    for l in data_lines(text):
        w = l.upper().strip(" :")
        if w in ("TOP", "BOTTOM"):
            now = top if w == "TOP" else bottom
            continue
        need(now is not None, "Start the list with TOP, then its points, then BOTTOM.")
        p = [atof(x) for x in l.replace(",", " ").split()]
        need(len(p) == 3, f"Each point needs x, y, z (see “{l}”).")
        now.append(p)
    for name, e in (("top", top), ("bottom", bottom)):
        need(len(e) >= 2, f"The {name} edge needs at least two points.")
        need(all(a[0] < b[0] for a, b in zip(e, e[1:])), f"X must get bigger from point to point along the {name} edge.")
    span = top[-1][0] - top[0][0]
    need(abs(top[0][0] - bottom[0][0]) < 1e-6 * span and abs(top[-1][0] - bottom[-1][0]) < 1e-6 * span, "Both edges must start at the same X and finish at the same X.")
    return top, bottom


def at(e, x):
    """The point on an edge at x: a cubic through the four nearest given points."""
    i = next((k for k in range(1, len(e) - 1) if x < e[k][0]), len(e) - 1)
    s = max(0, min(i - 2, len(e) - 4))
    q = e[s:s + 4]
    w = [math.prod((x - b[0]) / (a[0] - b[0]) for b in q if b is not a) for a in q]
    return (x, sum(a * p[1] for a, p in zip(w, q)), sum(a * p[2] for a, p in zip(w, q)))


def place(p, q, a, b, side):
    """The point at distance a from p and b from q, on the given side of the line from p to q."""
    d = math.dist(p, q)
    if d < 1e-12:
        return None
    t = (a * a - b * b + d * d) / (2 * d)
    h = math.sqrt(max(0.0, a * a - t * t))
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    return (p[0] + t * ux - side * h * uy, p[1] + t * uy + side * h * ux)


def compute(v, out):
    top, bottom = edges(v.data)
    n = v.steps
    need(50 <= n <= 20000, "Use between 50 and 20,000 strips.")
    need(2 <= v.rows <= 200, "List between 2 and 200 points.")
    x0, x1 = top[0][0], top[-1][0]
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    A, B = [at(top, x) for x in xs], [at(bottom, x) for x in xs]
    tiny = 1e-9 * (x1 - x0)
    w0 = math.dist(A[0], B[0])
    b = [(0.0, 0.0)]
    a = [(0.0, w0)]
    worst = area = 0.0
    for i in range(n):
        if i % 500 == 0:
            v.tick()
        ab, cd = math.dist(A[i], B[i]), math.dist(A[i + 1], B[i + 1])
        ac, bc, bd, ad = math.dist(A[i], A[i + 1]), math.dist(B[i], A[i + 1]), math.dist(B[i], B[i + 1]), math.dist(A[i], B[i + 1])
        if ab > tiny:                                                           # side -1 of the line from bottom to top is ahead
            c = place(b[-1], a[-1], bc, ac, -1)
            d = place(b[-1], c, bd, cd, -1) if cd > tiny else c
        else:                                                                   # a pointed start
            c = (math.sqrt(max(0.0, ac * ac - (cd / 2) ** 2)), cd / 2)
            d = place(b[-1], c, bd, cd, -1) if cd > tiny else c
        need(c and d, "The plate closes to nothing part of the way along.")
        worst = max(worst, abs(math.dist(a[-1], d) - ad))
        p = (b[-1], a[-1], c, d)
        area += abs(sum(p[k][0] * p[(k + 1) % 4][1] - p[(k + 1) % 4][0] * p[k][1] for k in range(4))) / 2
        a.append(c)
        b.append(d)
    turn = -math.atan2((a[-1][1] + b[-1][1]) / 2 - (a[0][1] + b[0][1]) / 2, (a[-1][0] + b[-1][0]) / 2 - (a[0][0] + b[0][0]) / 2)
    s, c = math.sin(turn), math.cos(turn)
    a, b = ([(x * c - y * s, x * s + y * c) for x, y in e] for e in (a, b))
    lx, ly = min(p[0] for p in a + b), min(p[1] for p in a + b)
    a, b = ([(x - lx, y - ly) for x, y in e] for e in (a, b))
    out.main("Length of sheet needed", max(p[0] for p in a + b))
    out.main("Width of sheet needed", max(p[1] for p in a + b))
    out.value("Area of plate", area, places=3)
    out.value("Length along top edge", sum(math.dist(p, q) for p, q in zip(a, a[1:])))
    out.value("Length along bottom edge", sum(math.dist(p, q) for p, q in zip(b, b[1:])))
    total = worst * n
    out.value("Worst mismatch, added up along the plate", total)
    if total > .002 * (x1 - x0):
        out.warn("This shape twists as well as bending, so a real sheet may not follow it. Try a paper model first.")
    k = [round(i * n / (v.rows - 1)) for i in range(v.rows)]
    out.table(["On the part, X", "Top X", "Top Y", "Bottom X", "Bottom Y"], [(xs[i], *a[i], *b[i]) for i in k], title="Points to mark on the flat sheet")
    out.text("Non-commercial use only. See Help for the conditions.")
    out.a, out.b, out.A, out.B, out.k = a, b, A, B, k


def draw(v, out):
    thin = lambda e: e[::max(1, len(e) // 200)] + [e[-1]]
    g = Drawing("Flat plate")
    g.poly(thin(out.a) + thin(out.b)[::-1], PART)
    for i in out.k:
        g.line(*out.a[i], *out.b[i], SOFT, 1, DASH)
    s = Drawing("On the part")
    view = lambda p: (p[0] + .35 * p[2], p[1] + .35 * p[2])
    s.poly([view(p) for p in thin(out.A) + thin(out.B)[::-1]], PART2)
    for i in out.k:
        s.line(*view(out.A[i]), *view(out.B[i]), SOFT, 1, DASH)
    s.caption = "Z is drawn as depth"
    return [g, s]


calc = Calculator(
    "Flat shape of a curved plate",
    "Develop a plate that bends one way, such as a boat's side. After Richard Williams.",
    [Int("rows", "Number of points to list", 13), Int("steps", "Number of strips", 2000),
     Data("data", "The two long edges", text="TOP\n0, 30, 0\n30, 27, 12\n60, 26, 18\n90, 27, 18\n120, 30, 12\nBOTTOM\n0, 4, 0\n30, 2, 12\n60, 1, 18\n90, 2, 18\n120, 5, 12\n", height=14)],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
