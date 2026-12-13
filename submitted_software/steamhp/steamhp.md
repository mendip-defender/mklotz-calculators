# Steam engine power

Rough horsepower of a steam engine. After a program by Don Nichols.

The power a steam engine could make, roughly, from its steam pressure, size and speed.

It assumes full steam pressure for the whole stroke and no friction, so a real engine gives a good deal less.

## How it works

`horsepower = pressure × stroke (ft) × piston area × strokes per minute / 33000`, for each end of the cylinder that gets steam.
The end with the piston rod has a slightly smaller area.

Count one stroke per minute, for each end, for every turn of the crank. A double-acting engine running at 1000 rpm is 1000 here.

## Credit

Modelled on a program by Don Nichols. Marv Klotz wrote this one in May 2002, and Don checked it and agreed to its publication.

![Double acting](steamhp.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Steam pressure | 60 psi | `p` |
| Stroke | 1.5 in | `stroke` |
| Strokes per minute, for each end | 1000 | `spm` |
| Piston diameter | 1.5 in | `d` |
| Piston rod diameter (0 if single acting) | 0.25 in | `rod` |

## Example

With the starting values above:

```text
Power from the head end      = 0.4016 hp
Power from the rod end       = 0.3905 hp
Total power                  = 0.7921 hp
                             = 590.7 watts
Push on the piston, head end = 106.0 lbf
Push on the piston, rod end  = 103.1 lbf
```

## Running it

Choose it in the Windows program, or run `python steamhp.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python steamhp.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program.*

Don Nichols wrote a handy program to calculate the approximate horsepower produced by a steam engine, given the various parameters that contribute to the calculation.

I rewrote his program to make the input more explicit.  Don has reviewed the new program and given his permission to publish it here.

For those of you who prefer the original, unix-compatible version written by Don, you can find it at:

http://www.d-and-d.com/shop-programs/plan/
