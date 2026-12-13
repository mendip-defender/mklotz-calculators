# Spring stiffness

Stiffness of a coil spring from its size. Formula by Dave Baker.

Stiffness of a coil spring you already have, from three measurements: its outside diameter, the thickness of the wire and
its length when squeezed solid.

Dave Baker worked the formula out from many measurements, mainly of engine valve springs and some suspension springs. Most springs
get a little stiffer as they close. Dave found valve springs about 10% stiffer over their last quarter inch of travel than their first.

## How it works

With sizes in millimetres, wire `d`, mean diameter `D` (outside diameter less the wire) and closed length `L`:

* working coils `N = L / d - 1.7`, which allows for the dead coils at each end
* stiffness `60000 d⁴ / (D³ N)` pounds per inch

## Credit

The formula is by Dave Baker of Puma Race Engines. Marv Klotz wrote the program in August 2003, with Dave's permission.

![Spring squeezed solid](springk.svg)

![Load against compression](springk-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Outside diameter of spring | 1.34 | `od` |
| Wire diameter | 0.157 | `wire` |
| Length with the coils closed | 1.1 | `closed` |
| Units | in<br>*choices: in, mm* | `units` |

## Example

With the starting values above:

```text
Spring stiffness                                    = 105.398 lbf/in
                                                    = 18.458 N/mm
Working coils                                       = 5.31
Mean diameter of coils                              = 1.1830 in
Load to compress it by a tenth of its closed length = 11.59 lbf
```

## Running it

Choose it in the Windows program, or run `python springk.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python springk.py name=value`.

## Original notes

*By Marv Klotz, quoting Dave Baker.*

Dave Baker, responding to a question in rec.crafts.metalworking about calculating spring constants, wrote the following:

> My own formula is an adaptation of the textbook one derived empirically from many measurements of mainly engine valve springs and also some suspension springs. Those are very different in terms of length and wire diameter so a formula that applies to both ought to be fairly comprehensive. I use it for designing special valve springs for race engines.
>
> With dimensions in mm.
>
> Spring diameter (D) = mean diameter i.e. o/d minus wire thickness (or i/d plus wire thickness of course)
>
> Number of working coils (N) = fully compressed length divided by wire diameter minus a further 1.7 (to allow for dead coils at each end)
>
> (d) = Wire diameter
>
> Spring rate in pounds/inch is
>
> d^4 / D^3 / N * 60,000
>
> Note that most helically wound coil springs don't have a perfectly linear spring rate. The rate increases as the amount of compression increases. From my own measurements of valve springs which have a travel of about 3/4" to 1" the rate over the last 1/4" travel is on average about 10% higher than the rate over the first 1/4" travel.
>
> I've seen springs with a rate rise of as much as 20% and others that were close to linear. I've found no particular explanation of why they vary and find it can't be predicted from looking at the spring design. In any case all engine valve springs are very similar in size and number of coils. It's something I'd like to find the reason for.

Since Dave's formula has the obvious advantage of having been verified in actual usage, I thought it deserved a place in the 'Submitted Software' section of my page.  Dave was generous enough to give his permission to publish his work.
