# Coil and leaf springs

Design a compression or leaf spring. By Gene Rutkowski.

Design a round-wire compression spring or a leaf spring.

* **Coil spring, find the wire:** give the load, outside diameter, free length and how far it should compress.
* **Coil spring, wire known:** give the size, wire and number of coils. The program gives the movement under load.
* **Leaf spring:** give the size and number of leaves. The program gives the greatest load and the movement.

The coil figures are for steel wire up to 0.299 inch, with the ends ground square.

## How it works

Coil springs, with load `F`, mean diameter `D`, wire `d` and `N` full coils:

* movement `8 F N D³ / (G d⁴)`, with `G` 11,500,000 psi
* stress `8 F D K / (π d³)`, where `K = 2.120672 (D/d)^-0.268606` allows for the curve of the wire
* allowable stress for average service `43094 - 11037 ln d` psi

Leaf springs, with `n` leaves of width `b` and thickness `t`, span `L` between the supports and allowable stress `S`:

* greatest load, at the middle, `2 S b t² n / (3 L)`
* movement at that load `S L² / (4 E t)`

`S` is 80,000 psi and `E` 25,400,000 psi for steel, and 31,000 and 7,000,000 psi for phosphor bronze. A full elliptical
spring (two sets, bowed apart) carries the same load and moves twice as far.

The DOS program asks for half the length of a leaf spring, from the middle to one support. Its formulas need the whole span, so following that
prompt gave twice the safe load. Enter the whole span here.

## Credit

Written by Eugene V. "Gene" Rutkowski in BASIC in December 1991, from Machinery's Handbook, 13th edition. Marv Klotz turned it
into C in November 1998.

![Free and loaded](spring.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Spring | Coil, find the wire size<br>*choices: Coil, find the wire size (`find`), Coil, wire size known (`known`), Leaf spring (`leaf`)* | `kind` |
| Load | 20 lbf | `load` |
| Outside diameter | 0.75 in | `od` |
| Free length | 2.5 in | `length` |
| Movement under load | 0.75 in | `defl` |
| Wire diameter *(not always shown)* | 0.08 in | `wire` |
| Number of full coils *(not always shown)* | 10 | `coils` |
| Leaf material *(not always shown)* | Carbon steel<br>*choices: Carbon steel (`s`), Phosphor bronze (`b`)* | `mat` |
| Thickness of each leaf *(not always shown)* | 0.0359 in | `t` |
| Width of leaves *(not always shown)* | 0.5 in | `b` |
| Span between the supports *(not always shown)* | 4 in | `span` |
| Number of leaves *(not always shown)* | 5 | `n` |

## Example

With the starting values above:

```text
Wire for that movement          = 0.0859 in
Smallest wire for the load      = 0.0836 in
Number of full coils            = 10
Pitch of coils                  = 0.2778 in/coil
Stress in wire                  = 65323 psi
Allowable stress for this wire  = 70184 psi
Stiffness                       = 26.67 lbf/in
Length under load               = 1.7500 in
Length with coils closed, about = 0.9449 in
```

## Running it

Choose it in the Windows program, or run `python spring.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python spring.py name=value`.
