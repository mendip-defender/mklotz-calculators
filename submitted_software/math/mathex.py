"""
Work out a formula, make a table of it for several values, or solve an equation.

* **Just numbers**, such as `sqrt(2) * 3^4`, gives the answer.
* **With `x`, `y` or `z`**, such as `x^2 + 2*x`, gives the answer for each value you list.
* **With an equals sign**, such as `x + sin(x) = 4`, finds the value of the letter that makes it true. The search starts from the number you give.
  Where there is more than one answer, try other starting places.

### Writing formulas

* `+ - * /`, and `^` or `**` for powers. Round, square and curly brackets all work. Commas are ignored, so `1,234` is a number.
* `sin cos tan asin acos atan` in degrees, and `sinh cosh tanh ln log exp sqrt abs int frac`.
* `pi` is ready to use.
* Put a `*` in every multiplication: `2*x`, not `2x`.

A minus sign in front of a number belongs to the number, so `-2^2` is 4. Repeated powers go from left to right, so `2^3^2` is 64.

### How it works

To solve, the two sides are compared at the starting value and then further and further away on both sides of it. When the difference changes
sign there is an answer between, and the gap is halved until it is found. If the sign never changes, the place where the sides come closest is tried.

### Credit

The algebraic expression evaluator is by Dale Holt, copyright 1993, version 3.1 of January 2004. The file is called `mathex.py` here because
Python has a part of its own called `math`. This version was written from the instructions, and searches in a different way.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


import re
from mklotz.expr import Expression, BASIC

FUNCS = {**BASIC, "int": (1, lambda x: float(math.floor(x))), "frac": (1, lambda x: x - math.floor(x))}
LETTERS = ("x", "y", "z")


def read(text):
    t = text.replace(",", "")
    for a, b in ("[(", "{(", "])", "})"):
        t = t.replace(a, b)
    return t


def show(x):
    return f"{0.0 if abs(x) < 1e-12 else x:,.10g}"


def formula(text):
    f = Expression(text, FUNCS, {"pi": PI})
    odd = f.names - set(LETTERS)
    need(not odd, f"“{min(odd, default='')}” is not known. Use x, y or z for the unknown.")
    return f


def solve(f, start, tick):
    """A root of f near start, or None."""
    def g(x):
        try:
            y = f(x)
            return y if math.isfinite(y) else None
        except CalcError:
            return None
    best = (abs(g(start)) if g(start) is not None else math.inf, start)
    if best[0] == 0:
        return start
    last, step, off = {1: (start, g(start)), -1: (start, g(start))}, max(abs(start), 1) / 100, 0.0
    for n in range(700):
        tick()
        off += step
        step *= 1.02 if n < 200 else 1.1
        for s in (1, -1):
            x = start + s * off
            y, (x0, y0) = g(x), last[s]
            last[s] = (x, y)
            if y is None:
                continue
            best = min(best, (abs(y), x))
            if y == 0:
                return x
            if y0 is not None and (y0 < 0) != (y < 0):
                a, b, fa, size = x0, x, y0, max(abs(y0), abs(y))
                for _ in range(200):
                    m = (a + b) / 2
                    fm = g(m)
                    if fm is None or m in (a, b):
                        break
                    if fm == 0:
                        return m
                    if (fm < 0) == (fa < 0): a, fa = m, fm
                    else: b = m
                fm = g(a)
                if fm is not None and abs(fm) <= size:                          # not a jump, as in tan(90)
                    return a
        if off > 1e12:
            break
    x, w = best[1], max(abs(best[1] - start), 1) / 50                           # the sides may only touch
    for _ in range(300):
        for t in (x - w, x + w):
            y = g(t)
            if y is not None and abs(y) < best[0]:
                best = (abs(y), t)
                break
        else:
            w /= 2
        x = best[1]
    return x if best[0] < 1e-9 else None


def compute(v, out):
    text = read(v.f)
    need(text.strip(), "Type a formula, such as x + sin(x) = 4.")
    sides = text.split("=")
    need(len(sides) < 3, "Use only one equals sign.")
    fs = [formula(s) for s in sides]
    names = sorted(set().union(*(f.names for f in fs)))
    out.curve = None
    if len(fs) == 2:
        need(len(names) == 1, "An equation needs exactly one of x, y and z in it.")
        n = names[0]
        f = lambda x: fs[0]({n: x}) - fs[1]({n: x})
        r = solve(f, v.start, v.tick)
        need(r is not None, "No answer was found. Check the equation, or start from another value.")
        out.main(n, show(r))
        out.value("Left side there", show(fs[0]({n: r})))
        out.value("Right side there", show(fs[1]({n: r})))
        w = max(abs(r - v.start) * 1.3, abs(r) * .5, 1)
        out.curve = (n, [(s.strip(), lambda x, q=q: q({n: x})) for s, q in zip(v.f.split("="), fs)], r - w, r + w, [(r, fs[0]({n: r}))])
        out.root = r
    elif names:
        lists = []
        for n in names:
            try:
                lists.append([num(s) for s in re.split(r"[,;\s]+", v[n].strip()) if s])
            except ValueError:
                raise CalcError(f"The values of {n} should be numbers with commas between.") from None
            need(lists[-1], f"Give at least one value for {n}.")
        size = max(map(len, lists))
        need(all(len(q) in (1, size) for q in lists), "Give the same number of values for each letter, or just one.")
        rows = []
        for i in range(size):
            at = {n: q[i if len(q) > 1 else 0] for n, q in zip(names, lists)}
            try:
                rows.append([*(f"{x:.10g}" for x in at.values()), f"{fs[0](at):,.10g}"])
            except CalcError:
                rows.append([*(f"{x:.10g}" for x in at.values()), "no answer"])
        out.table([*names, "Result"], rows)
        if len(names) == 1 and size > 1:
            n, q = names[0], lists[0]
            out.curve = (n, [(v.f.strip(), lambda x: fs[0]({n: x}))], min(q), max(q), [])
    else:
        out.main("Answer", f"{fs[0]({}):,.10g}")


def draw(v, out):
    if not out.curve:
        return None
    n, lines, a, b, dots = out.curve
    c = Chart("The two sides of the equation" if len(lines) > 1 else "", n, "")
    for name, f in lines:
        xs, ys = [], []
        for i in range(201):
            x = a + (b - a) * i / 200
            try:
                y = f(x)
            except CalcError:
                continue
            if math.isfinite(y) and abs(y) < 1e12:
                xs.append(x)
                ys.append(y)
        if len(xs) > 1:
            c.line(xs, ys, name if len(name) < 26 else name[:24] + "...")
    if dots:
        c.points([d[0] for d in dots], [d[1] for d in dots], "answer")
    return c


unknown = lambda n: lambda v: "=" not in v.f and re.search(rf"(?<![a-z]){n}(?![a-z])", v.f.lower())
calc = Calculator(
    "Formulas and equations",
    "Work out a formula, tabulate it or solve an equation. By Dale Holt.",
    [Text("f", "Formula or equation", "x + sin(x) = 4"), Num("start", "Start looking from", 1.0, show=lambda v: "=" in v.f),
     Text("x", "Values of x", "1, 2, 3, 4, 5", show=unknown("x")), Text("y", "Values of y", "1", show=unknown("y")), Text("z", "Values of z", "1", show=unknown("z"))],
    compute, draw)


if __name__ == "__main__":
    calc.main()
