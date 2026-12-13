"""
A calculator you type into. Write one expression to a line, and store results under names to use on later lines.

### Writing expressions

* `+ - * / ^` as usual, `%` for the remainder after division, and brackets.
* `x = 50` stores a value. `10 * (x = 5)` stores it and goes on.
* Angles are in degrees: `sin cos tan asin acos atan`. Add an `r` for radians: `sinr cosr tanr asinr acosr atanr`.
* Also `sinh cosh tanh exp ln log sqrt floor ceil abs`, `hypot(a, b)` (or `rss`) for `sqrt(a² + b²)`, `deg` and `rad` to convert angles.
  `sqr` is the square root too, as in the original.
* Ready-made values: `pi`, `e`, `dpr` (degrees in a radian) and `rpd` (radians in a degree).
* Capital letters make no difference. Anything after a `;` is a comment.

A minus sign in front of a number belongs to the number, so `-2^2` is 4. Write `-(2^2)` for -4. Repeated powers go from left to
right. The original stopped at the first one: `2^3^2` gave 8 with no warning, and gives 64 here. It also read `1.5e3` as 1.5.

### Credit

Expression Evaluator was written by Mark Morley, copyright 1992, who asked for credit and that nobody be charged for its use. Marv Klotz
changed it to work in degrees and added functions. This version was written from its instructions.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403
from mklotz.expr import Expression, BASIC

FUNCS = {**BASIC, "sinr": (1, math.sin), "cosr": (1, math.cos), "tanr": (1, math.tan), "asinr": (1, math.asin), "acosr": (1, math.acos), "atanr": (1, math.atan),
         "sqr": (1, math.sqrt), "floor": (1, lambda x: float(math.floor(x))), "ceil": (1, lambda x: float(math.ceil(x))), "hypot": (2, math.hypot), "rss": (2, math.hypot),
         "deg": (1, math.degrees), "rad": (1, math.radians)}
NAMES = {"pi": PI, "e": math.e, "dpr": DPR, "rpd": RPD}


def compute(v, out):
    store, n = {}, 0
    for line in v.data.replace("\r", "").split("\n"):
        line = line.split(";")[0].strip()
        if not line:
            continue
        n += 1
        try:
            x = Expression(line, FUNCS, NAMES, assign=True)
            r = x(store)
        except CalcError as e:
            out.value(line, "")
            out.warn(str(e))
            continue
        out.value(x.text.split("=")[0].strip() if x.stores else line, f"{r:.9g}", main=not x.stores)
        out.last = r
    need(n, "Type an expression, such as 3 + 4 * sin(37) / log(50).")


calc = Calculator(
    "Expression evaluator",
    "Type sums with functions and stored values. By Mark Morley.",
    [Data("data", "Expressions, one on each line", text="3 + 4*sin(37)/log(50)\nx = 50\ny = 100\nhypot(x, y)\n((1/3) * sin(45))^2")],
    compute)


if __name__ == "__main__":
    calc.main()
