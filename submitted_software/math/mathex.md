# Formulas and equations

Work out a formula, tabulate it or solve an equation. By Dale Holt.

Work out a formula, make a table of it for several values, or solve an equation.

* **Just numbers**, such as `sqrt(2) * 3^4`, gives the answer.
* **With `x`, `y` or `z`**, such as `x^2 + 2*x`, gives the answer for each value you list.
* **With an equals sign**, such as `x + sin(x) = 4`, finds the value of the letter that makes it true. The search starts from the number you give.
  Where there is more than one answer, try other starting places.

## Writing formulas

* `+ - * /`, and `^` or `**` for powers. Round, square and curly brackets all work. Commas are ignored, so `1,234` is a number.
* `sin cos tan asin acos atan` in degrees, and `sinh cosh tanh ln log exp sqrt abs int frac`.
* `pi` is ready to use.
* Put a `*` in every multiplication: `2*x`, not `2x`.

A minus sign in front of a number belongs to the number, so `-2^2` is 4. Repeated powers go from left to right, so `2^3^2` is 64.

## How it works

To solve, the two sides are compared at the starting value and then further and further away on both sides of it. When the difference changes
sign there is an answer between, and the gap is halved until it is found. If the sign never changes, the place where the sides come closest is tried.

## Credit

The algebraic expression evaluator is by Dale Holt, copyright 1993, version 3.1 of January 2004. The file is called `mathex.py` here because
Python has a part of its own called `math`. This version was written from the instructions, and searches in a different way.

![The two sides of the equation](mathex.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Formula or equation | x + sin(x) = 4 | `f` |
| Start looking from | 1 | `start` |
| Values of x *(not always shown)* | 1, 2, 3, 4, 5 | `x` |
| Values of y *(not always shown)* | 1 | `y` |
| Values of z *(not always shown)* | 1 | `z` |

## Example

With the starting values above:

```text
x                = 3.931437306
Left side there  = 4
Right side there = 4
```

## Running it

Choose it in the Windows program, or run `python mathex.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python mathex.py name=value`.

## Original notes

*The first paragraph is by Marv Klotz. The instructions after it are by Dale Holt, for the command-line program.*

Dale Holt, in Colorado, wrote a very useful command line expression evaluator which he was kind enough to contribute to the pool of free programs.  It incorporates two important capabilities lacking in Morley's Expression Evaluator.  The ability to iteratively solve equations is extremely handy as is the ability to evaluate an expression for multiple values of a variable without the need to keep reentering the expression.  Reproduced below are Dale's instructions.  Invoking the program with no arguments will write these instructions to the screen.

```text
The algebraic expression evaluator by Dale Holt, copyright 1993.
This program takes a standard algebraic expression and calculates
an answer.  Version 3.1  2004 January 22

The functions supported are sin, cos, tan, atan, acos, asin,
sinh, cosh, tanh, ln, log, exp, sqrt, abs, int, and frac.
Either ** or ^ may be used for exponentiation.
PI or pi is acceptable for 3.14159265358979323846
The trigonometric functions operate with degrees, not radians.
Parentheses may be used to group terms.  The symbols ^ and * may
have to be quoted or escaped to get past the UNIX shell.
The entire math expression may be quoted, if desired.
The use of (, ), [, ], {, } are acceptable as parentheses.
Commas will be ignored.

If variables are included, then you will be prompted for values
to be used and the expression will be evaluated with those values.
This mode will end when a blank value is entered.

Equations will be solved if entered with an x, y, or z and an equal sign.
The starting value for a solution search is entered by appending from number.
Examples:  x = 1 + sin(x)
           y / 5 + exp(y^2) - 30 = 0
           x+sin(x) = 4 from 5
Please note that a large error means that a solution was not found!

Commas will not be placed in the output if the executable is named mathnc
```
