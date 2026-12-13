"""Typed-in expressions, shared by the ee and mathex calculators. Nothing typed is ever run as Python.

Strongest first: brackets and functions, a leading + or -, powers (^ or **), then * / %, then + and -.
Equal strengths go from left to right, so -2^2 is 4 and 2^3^2 is 64, as in the original programs.
"""
import math
import re

from .util import CalcError, RPD, DPR

TOKEN = re.compile(r"\s*(?:(\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?)|([A-Za-z_]\w*)|(\*\*|[-+*/%^(),=]))")
CONSTANTS = {"pi": math.pi, "e": math.e}


def tokens(text):
    out, i, text = [], 0, text.rstrip()
    while i < len(text):
        m = TOKEN.match(text, i)
        if not m:
            raise CalcError(f"“{text[i:].strip()[:1]}” is not expected in “{text.strip()}”.")
        n, w, o = m.groups()
        out.append(("num", float(n)) if n else ("name", w.lower()) if w else ("op", "^" if o == "**" else o))
        i = m.end()
    return out


class Expression:
    """A formula that can be worked out again and again: Expression("x^2", funcs)(variables).

    funcs maps a name to (number of arguments, function). With assign=True, "x = 5" and "10 * (x = 5)" store x.
    """

    def __init__(self, text, funcs, constants=CONSTANTS, assign=False):
        self.text, self.funcs, self.constants, self.assign = text.strip(), funcs, constants, assign
        self.t, self.i, self.names = tokens(text), 0, set()
        if not self.t:
            raise CalcError("There is nothing to work out.")
        self.stores = assign and self.t[0][0] == "name" and self.t[1:2] == [("op", "=")]
        self.f = self._top()
        if self.i < len(self.t):
            self._bad()

    def __call__(self, variables):
        try:
            r = self.f(variables)
        except ZeroDivisionError:
            raise CalcError(f"Division by zero in “{self.text}”.") from None
        except (ValueError, OverflowError):
            raise CalcError(f"“{self.text}” has no answer for these values.") from None
        if isinstance(r, complex):
            raise CalcError(f"“{self.text}” has no real answer.")
        return r

    def _bad(self):
        if self.i >= len(self.t):
            raise CalcError(f"“{self.text}” is not finished. Is a bracket missing?")
        x = self.t[self.i][1]
        raise CalcError(f"“{x if isinstance(x, str) else format(x, 'g')}” is not expected in “{self.text}”.")

    def _op(self, ops):
        if self.i < len(self.t) and self.t[self.i][0] == "op" and self.t[self.i][1] in ops:
            self.i += 1
            return self.t[self.i - 1][1]
        return None

    def _top(self):
        if self.assign and self.i + 1 < len(self.t) and self.t[self.i][0] == "name" and self.t[self.i + 1] == ("op", "="):
            name = self.t[self.i][1]
            if name in self.constants:
                raise CalcError(f"“{name}” is a constant and cannot be changed.")
            self.i += 2
            f = self._sum()

            def store(v):
                v[name] = f(v)
                return v[name]
            return store
        return self._sum()

    def _chain(self, below, ops):
        f = below()
        while True:
            o = self._op(ops)
            if not o:
                return f
            f = self._join(o, f, below())

    @staticmethod
    def _join(o, a, b):
        return {"+": lambda v: a(v) + b(v), "-": lambda v: a(v) - b(v), "*": lambda v: a(v) * b(v), "/": lambda v: a(v) / b(v),
                "%": lambda v: math.fmod(a(v), b(v)), "^": lambda v: a(v) ** b(v)}[o]

    def _sum(self):
        return self._chain(self._product, "+-")

    def _product(self):
        return self._chain(self._power, "*/%")

    def _power(self):
        return self._chain(self._signed, "^")

    def _signed(self):
        s = self._op("+-")
        if not s:
            return self._item()
        f = self._signed()
        return (lambda v: -f(v)) if s == "-" else f

    def _item(self):
        if self.i >= len(self.t):
            self._bad()
        kind, x = self.t[self.i]
        if kind == "num":
            self.i += 1
            return lambda v: x
        if kind == "name":
            self.i += 1
            if self._op("("):
                if x not in self.funcs:
                    raise CalcError(f"There is no function called “{x}”.")
                n, fn = self.funcs[x]
                args = [self._top()]
                while self._op(","):
                    args.append(self._top())
                if not self._op(")"):
                    self._bad()
                if len(args) != n:
                    raise CalcError(f"“{x}” needs {n} value{'s' * (n > 1)} in its brackets.")
                return lambda v: fn(*[a(v) for a in args])
            if x in self.constants:
                return lambda v: self.constants[x]
            self.names.add(x)

            def look(v):
                if x not in v:
                    raise CalcError(f"“{x}” has no value yet.")
                return v[x]
            return look
        if self._op("("):
            f = self._top()
            if not self._op(")"):
                self._bad()
            return f
        self._bad()


def degrees(f):
    return lambda x: f(x * RPD)


def to_degrees(f):
    return lambda x: DPR * f(x)


BASIC = {"sin": (1, degrees(math.sin)), "cos": (1, degrees(math.cos)), "tan": (1, degrees(math.tan)),
         "asin": (1, to_degrees(math.asin)), "acos": (1, to_degrees(math.acos)), "atan": (1, to_degrees(math.atan)),
         "sinh": (1, math.sinh), "cosh": (1, math.cosh), "tanh": (1, math.tanh), "exp": (1, math.exp),
         "ln": (1, math.log), "log": (1, math.log10), "sqrt": (1, math.sqrt), "abs": (1, abs)}
