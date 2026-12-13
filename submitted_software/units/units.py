"""
Convert between more than 2,000 units, from everyday ones to the obscure, and work out sums that mix them. It knows physical constants,
the densities of some materials and historic measures too.

Type what you have in the first box and what you want in the second. Leave the second empty to see what something is made of, with a list of other units of
the same kind.

| You have | You want | |
| --- | --- | --- |
| `2 liters` | `quarts` | a plain conversion |
| `12 ft + 3 in` | `cm` | adding unlike units |
| `furlongs per fortnight` | `m/s` | dividing with `per` or `/` |
| `tempF(350)` | `tempC` | a temperature on a scale |
| `45 degF` | `degC` | a difference in temperature |
| `brwiregauge(10)` | `mm` | wire gauges, and similar numbered sizes |
| `38030 mW hr` | `g tnt` | anything that is the same kind of thing |

### Writing units

* A space, `*` or `-` multiplies, and goes **before** division: `1/2 meter` means 1/(2 meter). Write a fraction as `1|2 meter`.
* `^` is a power, and `cm3` is the same as `cm^3`.
* A hyphen never subtracts. Write `20 degrees + -12 arcmin`.
* Metric prefixes and plurals work: `micrometer`, `kilofeet`. Capital letters matter.
* Functions: `sin cos tan asin acos atan ln log log2 exp sqrt cuberoot`.
* British sizes that differ from US ones start with `br`, as in `brgallon` and `brpint`. `pound` is a weight in the sense of mass. Use `lbf` for force.

You can add your own units in the last box, one to a line, a name and then what it equals.

**Prices and exchange rates in the data are from 2002 or before**, so do not use them for money.

### How it works

`units.dat` defines every unit in terms of others, down to a few basic ones: metre, kilogram, second, ampere, kelvin and so on. Both sides are
reduced to those and divided. If one side turns out to be the other upside down, such as miles per gallon and litres per 100 km, the program says so and converts it.

### Credit and licence

After GNU `units` by Adrian Mariano. Przemek Klosowski compiled the Windows version that Marv listed, in March 2005.

The data file `units.dat`, version 1.34, is copyright 1996-2002 Free Software Foundation, Inc. It is free software under the
GNU General Public License, version 2 or later, which is in the file `COPYING` beside it, and it comes with no warranty. It is unchanged, but the program adds `au` and `arabictradepound`, which
slips in the file had lost. The Python program was written from the manual and contains none of the
original code. The current GNU units, with its source code, is at [gnu.org/software/units](https://www.gnu.org/software/units/).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


import functools
import re
from fractions import Fraction

TOKEN = re.compile(r"\s*(?:((?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)|(\*\*|[-+*/|^()~])|([^\s+\-*/|^()~\d.][^\s+\-*/|^()~]*))")
FUNCS = ("sin", "cos", "tan", "asin", "acos", "atan", "ln", "log", "log2", "exp", "sqrt", "cuberoot")
NONE = {}
MISSING = "au astronomicalunit\narabictradepound traderotl\n"                # lost from units.dat by slips in typing


class Q:
    """A number with dimensions: {basic unit: power}."""

    def __init__(self, n, d=NONE):
        self.n, self.d = n, d

    def times(self, o, sign=1):
        d = dict(self.d)
        for k, p in o.d.items():
            d[k] = d.get(k, 0) + sign * p
        try:
            n = self.n * o.n if sign > 0 else self.n / o.n
        except ZeroDivisionError:
            raise CalcError("That divides by zero.") from None
        return Q(n, {k: p for k, p in d.items() if p})

    def power(self, p):
        try:
            n = self.n ** p
        except (ZeroDivisionError, OverflowError):
            raise CalcError("A power in that expression has no answer.") from None
        need(not isinstance(n, complex), "That is the root of a negative number.")
        need(not self.d or abs(p) < 100, "That power is too large.")
        f = Fraction(p).limit_denominator(60)
        return Q(n, {k: x * f for k, x in self.d.items() if x * f})

    def kind(self):
        """Dimensions with angles left out, as they are only ratios."""
        return {k: p for k, p in self.d.items() if k not in ("radian", "sr")}

    def __str__(self):
        part = lambda items: " ".join(k if p == 1 else f"{k}^{p}" for k, p in items)
        top, under = sorted((k, p) for k, p in self.d.items() if p > 0), sorted((k, -p) for k, p in self.d.items() if p < 0)
        return " ".join(x for x in (f"{self.n:.8g}", part(top), "/ " + part(under) if under else "") if x)


class Book:
    """The units, prefixes and scales in a units.dat file."""

    def __init__(self, text):
        self.units, self.prefix, self.scales, self.tables, self.done, self.busy = {}, {}, {}, {}, {}, set()
        use = True
        for line in re.sub(r"\\[ \t]*\n", " ", text.replace("\r", "")).split("\n"):
            line = line.split("#")[0].strip()
            if line.startswith("!"):
                w = line.split()
                use = w[0] != "!locale" or w[1:] == ["en_US"]
                continue
            name, *rest = line.split(None, 1) if line else ("",)
            if not rest or not use:
                continue
            body = rest[0]
            if m := re.match(r"([^\s()\[\]]+)\((\w+)\)\s*(?:\[[^\]]*\])?(.*)", line):
                there, _, back = m[3].partition(";")
                self.scales[m[1]] = (m[2], there.strip(), back.strip())
            elif m := re.match(r"([^\s()\[\]]+)\[([^\]]*)\](.*)", line):
                q = [float(x) for x in m[3].replace(",", " ").split()]
                self.tables[m[1]] = (m[2], list(zip(q[::2], q[1::2])))
            elif name.endswith("-"):
                self.prefix[name[:-1]] = body
            else:
                self.units[name] = body

    def look(self, name):
        """The value of one name, or None."""
        if name in self.done:
            return self.done[name]
        need(name not in self.busy, f"“{name}” is defined in terms of itself.")
        self.busy.add(name)
        try:
            r = self._look(name)
        finally:
            self.busy.discard(name)
        if r:
            self.done[name] = r
        return r

    def _look(self, name):
        if name in self.units:
            body = self.units[name]
            return Q(1.0, {name: Fraction(1)}) if "!" in body else self.work(body)
        for end in ("s", "es"):
            if name.endswith(end) and len(name) > len(end) + 1 and name[:-len(end)] in self.units:
                return self.look(name[:-len(end)])
        for n in range(len(name), 0, -1):
            if name[:n] in self.prefix:
                p = self.work(self.prefix[name[:n]])
                if n == len(name):
                    return p
                rest = name[n:]
                u = next((r for r in (rest, rest[:-1] if rest.endswith("s") else "", rest[:-2] if rest.endswith("es") else "") if r in self.units), None)
                return p.times(self.look(u)) if u else None
        return None

    def work(self, text, names=NONE):
        r = Reader(self, text, names)
        q = r.sum()
        need(r.i == len(r.t), f"“{r.t[r.i][1] if r.i < len(r.t) else ''}” is not expected in “{text}”.")
        return q

    def to(self, name, x):
        """A number on a scale, such as tempF(32), as a plain quantity."""
        if name in self.tables:
            need(not x.kind(), f"{name}() needs a plain number.")
            unit, t = self.tables[name]
            return Q(between(t, x.n, name)).times(self.work(unit))
        p, there, _ = self.scales[name]
        return self.work(there, {p: x})

    def back(self, name, q):
        """A quantity as a number on a scale."""
        if name in self.tables:
            unit, t = self.tables[name]
            r = q.times(self.work(unit), -1)
            need(not r.kind(), f"That is not the same kind of thing as {name}.")
            return Q(between([(b, a) for a, b in t], r.n, name))
        back = self.scales[name][2]
        need(back, f"{name} can only be used to start from.")
        return self.work(back, {name: q})


def between(t, x, name):
    t = sorted(t)
    need(t[0][0] <= x <= t[-1][0], f"That is outside the table for {name}.")
    for (a, p), (b, q) in zip(t, t[1:]):
        if x <= b:
            return p + (q - p) * (x - a) / (b - a)


class Reader:
    """Works out a unit expression. Loosest first: + , then / , then multiplying, then powers, then |."""

    def __init__(self, book, text, names):
        self.book, self.text, self.names, self.t, self.i = book, text, names, [], 0
        i, text = 0, text.rstrip()
        while i < len(text):
            m = TOKEN.match(text, i)
            need(m, f"“{text[i:].strip()[:1]}” is not expected in “{text}”.")
            kind = ("n", "o", "w")[m.lastindex - 1]
            s = m[m.lastindex]
            self.t.append(("o", "/") if s == "per" else ("o", "^") if s == "**" else (kind, s))
            i = m.end()
        need(self.t, "There is nothing to convert.")

    def peek(self, *ops):
        return self.i < len(self.t) and self.t[self.i][0] == "o" and self.t[self.i][1] in ops

    def take(self, *ops):
        ok = self.peek(*ops)
        self.i += ok
        return ok

    def sum(self):
        q = self.ratio()
        while self.take("+"):
            r = self.ratio()
            need(q.kind() == r.kind(), f"“{self.text.strip()}” adds things of different kinds.")
            q = Q(q.n + r.n, q.d)
        return q

    def ratio(self):
        q = Q(1.0) if self.peek("/") else self.product()                      # /s is 1/s
        while self.take("/"):
            q = q.times(self.product(), -1)
        return q

    def product(self):
        sign = -1 if self.take("-") else 1                                      # only at the start of a product
        q = self.raised()
        while self.i < len(self.t) and not self.peek("+", "/", ")", "^", "|"):
            if self.take("*", "-") and self.take("-"):
                sign = -sign
            q = q.times(self.raised())
        return Q(sign * q.n, q.d)

    def raised(self):
        q = self.item()
        if self.take("^"):
            sign = -1 if self.take("-") else 1
            p = self.raised()
            need(not p.kind(), "A power must be a plain number.")
            q = q.power(sign * p.n)
        return q

    def number(self):
        need(self.i < len(self.t) and self.t[self.i][0] == "n", "The | sign goes between two plain numbers.")
        self.i += 1
        return float(self.t[self.i - 1][1])

    def bracket(self):
        need(self.take("("), f"A bracket is missing in “{self.text.strip()}”.")
        q = self.sum()
        need(self.take(")"), f"A closing bracket is missing in “{self.text.strip()}”.")
        return q

    def item(self):
        need(self.i < len(self.t), f"“{self.text.strip()}” is not finished.")
        kind, s = self.t[self.i]
        if kind == "n":
            x = self.number()
            while self.take("|"):
                y = self.number()
                need(y, "That divides by zero.")
                x /= y
            return Q(x)
        if self.peek("("):
            return self.bracket()
        if self.take("~"):
            name = self.t[self.i][1]
            self.i += 1
            return self.book.back(name, self.bracket())
        need(kind == "w", f"“{s}” is not expected in “{self.text.strip()}”.")
        self.i += 1
        if s in self.names:
            return self.names[s]
        if s in FUNCS and self.peek("("):
            return self.func(s, self.bracket())
        if s in self.book.scales or s in self.book.tables:
            need(self.peek("("), f"Write {s} with a number in brackets, such as {s}(10).")
            return self.book.to(s, self.bracket())
        q = self.book.look(s)
        if q is None and s[-1] in "23456789":                                   # cm3 is cm^3
            q = self.names.get(s[:-1]) or self.book.look(s[:-1])
            q = q and q.power(int(s[-1]))
        need(q, f"“{s}” is not a unit in the list.")
        return q

    @staticmethod
    def func(s, q):
        if s in ("sqrt", "cuberoot"):
            return q.power(1 / 2) if s == "sqrt" else Q(-(-q.n) ** (1 / 3), q.power(1 / 3).d if q.d else NONE) if q.n < 0 else q.power(1 / 3)
        need(not q.kind(), f"{s} needs a plain number{' or an angle' if s in ('sin', 'cos', 'tan') else ''}.")
        f = {"ln": math.log, "log": math.log10}.get(s) or getattr(math, s)
        try:
            return Q(f(q.n), {"radian": Fraction(1)} if s in ("asin", "acos", "atan") else NONE)
        except (ValueError, OverflowError):
            raise CalcError(f"{s} has no answer for {q.n:g}.") from None


@functools.lru_cache(2)
def book(own):
    return Book((pathlib.Path(__file__).resolve().parent / "units.dat").read_text(encoding="latin-1") + "\n" + MISSING + own)


def same_kind(b, q, tick):
    """Names of units with the same dimensions, and their size."""
    out, kind = [], q.kind()
    for i, name in enumerate(b.units):
        if i % 50 == 0:
            tick()
        try:
            u = b.look(name)
        except CalcError:
            continue
        if u and u.kind() == kind and u.n:
            out.append((name, f"{q.n / u.n:.8g}"))
    return sorted(out, key=lambda r: r[0].lower())


def compute(v, out):
    b = book(v.own)
    have, want = v.have.strip(), v.want.strip()
    need(have, "Type what you have, such as 2 liters.")
    q = b.work(have)
    if not want:
        out.main(have, str(q))
        rows = same_kind(b, q, v.tick) if q.kind() else []
        if rows:
            out.table(["Unit", "How many"], rows, title=f"{len(rows)} unit{'s' * (len(rows) > 1)} of the same kind")
        return
    if want in b.scales or want in b.tables:
        out.main(have, f"{b.back(want, q).n:.8g}", want)
        return
    w = b.work(want)
    need(w.n, "What you want works out as nothing.")
    if q.kind() == w.kind():
        r = q.n / w.n
    elif q.kind() == Q(1.0).times(w, -1).kind():
        need(q.n, "What you have works out as nothing.")
        r = 1 / (q.n * w.n)
        out.text("These are the opposite way up, so one over what you have was converted.")
        have = f"1 / ({have})"
    else:
        raise CalcError(f"These are not the same kind of thing. You have {q}, and want {w}.")
    unit = want if not want[0].isdigit() else f"× {want}"
    out.main(have, f"{r:.8g}", unit)
    if r:
        out.value("The other way round: 1 divided by that", f"{1 / r:.8g}")


calc = Calculator(
    "Units, the big list",
    "Convert between over 2,000 units, and sums that mix them. After GNU units.",
    [Text("have", "You have", "12 ft + 3 in"), Text("want", "You want (blank for a list)", "cm"),
     Data("own", "Your own units: a name, then what it equals", text="smoot2    5 ft + 7 in\n", height=5)],
    compute)


if __name__ == "__main__":
    calc.main()
