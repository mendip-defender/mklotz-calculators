# Model locomotive boiler

Suggested sizes for a model locomotive boiler. By Gene Rutkowski.

Suggested sizes for the boiler of a model steam locomotive, in steel or copper: plate thickness, tubes, superheater, stays and
their spacing.

**These are starting suggestions only.** A boiler can kill if it fails. Have the design checked by someone qualified, follow
your club's or your country's rules, and have the finished boiler tested before it is steamed.

Leave the pressure or the wall thickness blank to use the suggested one. Leave the diameter in inches over the outside of the barrel.

## How it works

* working stress: 40,000 psi for steel, or 32,000 × 0.8 for copper, divided by a safety factor of 8
* barrel wall `pressure × diameter / (2 × working stress)`, then the next thicker Birmingham gauge
* tube plates twice the wall, rounded up to the next 1/64 inch
* boiler tube bore `sqrt(length / 65)` and superheater tube bore `0.559 × scale`, rounded up to 1/32 inch
* superheater flue bore `1.77 + 0.78 ln(superheater tube)`, rounded down to 1/32 inch
* stay diameter at the bottom of the thread `0.0829 e^(6.878 × tube plate)`, then the next fine-thread screw or bolt
* stay spacing: each stay holds up a square of plate, `sqrt(stay area × working stress / pressure)`

The steam figures come from formulas fitted to steam tables.

## Credit

Written by Eugene V. "Gene" Rutkowski in BASIC in October 1993, using books by Martin Evans, Joseph Foster Nelson, Joe D. Rice and K. N. Harris,
and Machinery's Handbook.

![Barrel, looking at the tube plate](boilers.svg)

![Spacing of stays](boilers-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Scale | 3/4 in to the foot<br>*choices: 1/4 in to the foot, O gauge (`1`), No. 1 gauge (`2`), 1/2 or 17/32 in to the foot, G gauge (`3`), 3/4 in to the foot (`4`), 1 in to the foot (`5`), 1 1/2 in to the foot (`6`)* | `scale` |
| Boiler made of | Copper<br>*choices: Steel (`s`), Copper (`c`)* | `metal` |
| Working pressure (blank for the usual one) | (blank) | `p` |
| Outside diameter of barrel | 4 in | `od` |
| Wall thickness (blank for the suggested one) | (blank) | `wall` |
| Distance between tube plates | 12 in | `tubes` |

## Example

With the starting values above:

```text
Working pressure                       = 80 psi
Working stress                         = 3200 psi

Barrel
------
Calculated wall thickness              = 0.0500 in
Barrel wall                            = 0.058 in  (17 gauge)
Tube plates                            = 0.125 in

Tubes
-----
Boiler tube bore                       = 0.437 in
Superheater tube bore                  = 0.437 in
Superheater flue bore                  = 1.093 in

Stays
-----
Stay bolts                             = 1/4-28, bronze or monel
Diameter at bottom of thread           = 0.204 in
Spacing of stays                       = 1.140 in

Steam at this pressure
----------------------
Temperature                            = 324 °F
Enthalpy                               = 1180 BTU/lb
Volume, against the water it came from = 284 times
WARNING: Suggestions only. Have any boiler design checked and the boiler tested before use.
```

## Running it

Choose it in the Windows program, or run `python boilers.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python boilers.py name=value`.
