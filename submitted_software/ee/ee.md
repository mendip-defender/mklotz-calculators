# Expression evaluator

Type sums with functions and stored values. By Mark Morley.

A calculator you type into. Write one expression to a line, and store results under names to use on later lines.

## Writing expressions

* `+ - * / ^` as usual, `%` for the remainder after division, and brackets.
* `x = 50` stores a value. `10 * (x = 5)` stores it and goes on.
* Angles are in degrees: `sin cos tan asin acos atan`. Add an `r` for radians: `sinr cosr tanr asinr acosr atanr`.
* Also `sinh cosh tanh exp ln log sqrt floor ceil abs`, `hypot(a, b)` (or `rss`) for `sqrt(a² + b²)`, `deg` and `rad` to convert angles.
  `sqr` is the square root too, as in the original.
* Ready-made values: `pi`, `e`, `dpr` (degrees in a radian) and `rpd` (radians in a degree).
* Capital letters make no difference. Anything after a `;` is a comment.

A minus sign in front of a number belongs to the number, so `-2^2` is 4. Write `-(2^2)` for -4. Repeated powers go from left to
right. The original stopped at the first one: `2^3^2` gave 8 with no warning, and gives 64 here. It also read `1.5e3` as 1.5.

## Credit

Expression Evaluator was written by Mark Morley, copyright 1992, who asked for credit and that nobody be charged for its use. Marv Klotz
changed it to work in degrees and added functions. This version was written from its instructions.

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Expressions, one on each line | built-in example | `data` |

## Example

With the starting values above:

```text
3 + 4*sin(37)/log(50) = 4.41689382
x                     = 50
y                     = 100
hypot(x, y)           = 111.803399
((1/3) * sin(45))^2   = 0.0555555556
```

## Running it

Choose it in the Windows program, or run `python ee.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python ee.py name=value`.

## Original notes

*By Mark Morley, January 1992. This is the part about using the program.*

As it is noted in the source code, you are free to do anything you desire with this code, as long as you give credit where credit is due...

The EE module provides a handful of 'C' routines that allow you to incorporate mathematical expression evaluation into your programs.  For example, using these routines you can evaluate such expressions as:

```text
        1+1
        10 * (x=5)                 <== Assigns 5 to X first!
        ((1/3) * sin(45))^2
        X=50
        Y=100
        z=hypot(x,y)
```

As you can see, it supports variable assignments and referencing, as well as functions.  Variable and function names are limited to 16 characters in length, but this is easily modified in the .H file.  Functions may have anywhere from 1 to 3 arguments, again this is modifiable.

It also maintains a set of "read-only variables" (constants) that can be referenced just like variables, but they cannot be permanently altered by the user.  Constants are defined by you in the EE.C file.

If you supply any command line arguments to EE, it will concatenate them all into one string and attempt to evaluate them.  This saves you from having to put quotes around expressions that contain spaces.  If the evaluation is successful, the answer is displayed.  If an error is encountered a message is displayed.

If no command line arguments are passed, then EE goes into an interactive mode and displays the EE> prompt.  Anything typed at this prompt is evaluated as an expression with the exception of the following keywords:

```text
        EXIT       Exits the program.
        VARS       Shows a list a variables and their values.
        CONS       Shows a list of constants and their values.
        CLR        Erases all variables.
```

In itself EE.EXE may be a useful utility to you and you are free to use and distribute it...

Operator precedence:

```text
1) Anything enclosed in ()'s as well as variables and functions.
2) Unary + and - signs
3) "To the power of" symbol: ^
4) Times (*), divide (/), and modulus (%)
5) Plus (+) and minus (-)
6) Assignments (=)
```

The rest, about using the code in other programs, is in [EE.TXT](../../archived_utilities/submitted_software/ee/EE.TXT). Marv's version works in degrees, and has more functions than Mark's.
