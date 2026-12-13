"""
Change the shape of a bent pipe between corner coordinates and bending instructions. Use it to bend a pipe by hand, or on a machine, to a route taken
from a drawing. It also gives the length of pipe to cut.

* **Coordinates** are the corners where the centre lines of the straight parts would meet, starting at one end of the pipe and finishing at the
  other. Enter `x, y, z` for each, one to a line.
* **Bending instructions** have a line for each bend: the straight length before it, the plane of the bend and the angle of the bend. The last line is the
  straight length left at the end.

The *plane of bend* is how far to turn the pipe about its own length since the last bend, so the first is always 0. Looking along the pipe, away from the end already bent
towards the rest, positive is clockwise.

When instructions are turned into coordinates, the first straight goes along Y and the first bend is in the XY plane, towards X. Your own
coordinates are also shown turned round to that position.

### How it works

At a corner where the pipe turns through `A`, a bend of centre-line radius `R` uses up `R tan(A / 2)` of the straight on each side, and its
own length is `R A` with `A` in radians. The plane of bend is the angle between the flat surfaces that hold two neighbouring bends.

### Credit

Written by Martin Connelly in QuickBASIC in July 1990, at Ruston Gas Turbines. That program came without its source code, so this one was written from
its notes, and its sign for the plane of bend may differ.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def unit(a): return tuple(x / math.sqrt(dot(a, a)) for x in a)


def turn(p, axis, deg):
    """p turned about a unit axis through the origin."""
    c, s, k, d = cosd(deg), sind(deg), cross(axis, p), dot(axis, p)
    return tuple(x * c + y * s + z * d * (1 - c) for x, y, z in zip(p, k, axis))


def bends(pts, r):
    """Corner points -> ([straight, plane, bend], ...), last straight."""
    dirs = [unit(sub(b, a)) for a, b in zip(pts, pts[1:])]
    lens = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    rows, normal, used = [], None, 0.0
    for i, (a, b) in enumerate(zip(dirs, dirs[1:])):
        c = cross(a, b)
        ang = atan2d(math.sqrt(dot(c, c)), dot(a, b))
        need(ang < 179.9, f"The pipe turns straight back on itself at point {i + 2}.")
        if ang < 1e-7:
            rows.append([None, 0.0, 0.0])                                       # a point along a straight
            continue
        n = unit(c)
        plane = 0.0 if normal is None else atan2d(dot(cross(normal, n), a), dot(normal, n))
        rows.append([None, plane, ang])
        normal = n
    out, carry, back = [], 0.0, 0.0
    for length, row in zip(lens, rows):
        carry += length
        if row[2]:
            t = r * tand(row[2] / 2)
            out.append((carry - back - t, row[1], row[2]))
            carry, back = 0.0, t
    return out, carry + lens[-1] - back


def corners(rows, last, r):
    """Bending instructions -> corner points, first straight along Y and first bend towards X."""
    p, d, n = (0.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, -1.0)
    pts, back = [p], 0.0
    for i, (s, plane, ang) in enumerate(rows):
        t = r * tand(ang / 2)
        p = tuple(a + b * (back + s + t) for a, b in zip(p, d))
        pts.append(p)
        if i:
            n = turn(n, d, plane)
        d = turn(d, n, ang)
        back = t
    pts.append(tuple(a + b * (back + last) for a, b in zip(p, d)))
    return pts


def compute(v, out):
    r = v.r
    need(r >= 0, "The bend radius cannot be negative.")
    rows = [[atof(x) for x in q] for q in data_rows(v.xyz if v.start == "xyz" else v.ybc)]
    if v.start == "xyz":
        need(len(rows) >= 2 and all(len(q) == 3 for q in rows), "Enter at least two points, each as x, y, z.")
        pts = [tuple(q) for q in rows]
        need(all(math.dist(a, b) > 1e-9 for a, b in zip(pts, pts[1:])), "Two points in a row are the same.")
        if v.flip == "y":
            pts.reverse()
        steps, last = bends(pts, r)
        std = corners(steps, last, r)
    else:
        need(rows and all(len(q) == 3 for q in rows[:-1]) and len(rows[-1]) == 1, "Enter length, plane, angle for each bend, and then the last straight on its own.")
        steps, last = [tuple(q) for q in rows[:-1]], rows[-1][0]
        need(all(0 < s[2] < 179.9 for s in steps), "Each bend must be more than 0 and less than 180 degrees.")
        std = corners(steps, last, r)
        if v.flip == "y":
            steps, last = bends(std[::-1], r)
            std = corners(steps, last, r)
        pts = std
    total = last + sum(s[0] + r * s[2] * RPD for s in steps)
    out.main("Length of pipe", total)
    out.value("Number of bends", len(steps))
    out.table(["Bend", "Straight before", "Plane of bend", "Degree of bend"], [(str(i + 1), *s) for i, s in enumerate(steps)], [0, 4, 3, 3], "Bending instructions")
    out.value("Straight at the end", last)
    short = [str(i + 1) for i, s in enumerate(steps) if s[0] < -1e-9] + (["the end"] if last < -1e-9 else [])
    if short:
        out.warn("There is not enough room for the bend radius before " + ", ".join(short) + ".")
    out.table(["Point", "X", "Y", "Z"], [(str(i + 1), *p) for i, p in enumerate(std)], [0, 4, 4, 4], "Corners, with the first straight along Y")
    out.pts, out.steps, out.last = pts, steps, last


def centre_line(pts, r):
    """Points along the pipe, rounding each corner."""
    line = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        u, w = unit(sub(a, b)), unit(sub(c, b))
        half = acsd(dot(u, w)) / 2
        if half > 89.9999 or r == 0:
            line.append(b)
            continue
        t = r / tand(half)
        o = unit(tuple(x + y for x, y in zip(u, w)))
        mid = tuple(x + y * r / sind(half) for x, y in zip(b, o))
        s, e = (sub(tuple(x + y * t for x, y in zip(b, q)), mid) for q in (u, w))
        ax, full = unit(cross(s, e)), 180 - 2 * half
        line += [tuple(x + y for x, y in zip(mid, turn(s, ax, full * i / 12))) for i in range(13)]
    return line + [pts[-1]]


def draw(v, out):
    line = centre_line(out.pts, v.r)
    views = []
    for name, i, j in (("Front: X, Y", 0, 1), ("Side: Z, Y", 2, 1), ("Above: X, Z", 0, 2)):
        g = Drawing(name)
        if all(abs(p[i] - line[0][i]) < 1e-9 and abs(p[j] - line[0][j]) < 1e-9 for p in line):
            continue
        g.path([(p[i], p[j]) for p in out.pts], SOFT, 1, DASH)
        g.path([(p[i], p[j]) for p in line], DIM, 5)
        seen = {}
        for k, p in enumerate(out.pts):
            seen.setdefault((round(p[i], 6), round(p[j], 6)), []).append(str(k + 1))
        for (x, y), names in seen.items():
            g.dot(x, y, 3)
            g.text(x, y, ",".join(names), dx=10, dy=-10, bold=True)
        views.append(g)
    return views


calc = Calculator(
    "Pipe bending",
    "Turn corner coordinates into bending instructions, or back. After Martin Connelly.",
    [Choice("start", "Start from", [("xyz", "Coordinates"), ("ybc", "Bending instructions")]), Num("r", "Centre-line radius of bends", 0.5), Choice("flip", "Start from the other end of the pipe", [("n", "No"), ("y", "Yes")]),
     Data("xyz", "Corner points: x, y, z", text="0, 0, 0\n0, 2, 0\n1, 3, 1.4\n2, 1, 4.4\n", show=lambda v: v.start == "xyz", height=8),
     Data("ybc", "Each bend: straight, plane, angle. Then the last straight", text="8, 0, 90\n6, 45, 60\n8\n", show=lambda v: v.start == "ybc", height=8)],
    compute, draw)


if __name__ == "__main__":
    calc.main()
