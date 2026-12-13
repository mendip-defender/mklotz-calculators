# Gear cutters from two pins

Sizes for making gear cutters with a two-pin tool. By Joe Smit.

Sizes for making your own gear cutters by the two-pin method: two hardened steel pins (or buttons) set a fixed distance apart
are fed into a blank, and form the curved sides of a cutter for diametral pitch or metric module gears.

Like bought cutters, each one covers a range of teeth. Sizes are in millimetres, with inches beside them.

## How it works

The curve of a gear tooth is close to part of a circle of diameter `module × teeth × sin(pressure angle)`, so that is the size of the pins.
The sizes for a cutter are those of the smallest gear it covers. The distance between the pins and the infeed come from the table in the article, for a module of 1,
and are multiplied by the module you need. A diametral pitch `P` is a module of `25.4 / P`.

| Cutter | Teeth |
| --- | --- |
| 1 | 135 and over |
| 2 | 55 - 134 |
| 3 | 35 - 54 |
| 4 | 26 - 34 |
| 5 | 21 - 25 |
| 6 | 17 - 20 |
| 7 | 14 - 16 |
| 8 | 12 - 13 |
| extra | 10 - 11 |

The DOS program gives no answer for 13 teeth, refuses 10 and uses the 10-tooth sizes for 12. Here those gears use the table above.

## Credit

Written in BASIC by Johan "Joe" Smit, with calculations from *Making Gear Cutters, an Update*, Model Engineers' Workshop no. 41, March/April 1997.

![Pins and cutter blank](cutter.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Gears are | Diametral pitch<br>*choices: Diametral pitch (`dp`), Metric module (`m`)* | `system` |
| Pressure angle | 20°<br>*choices: 14.5° (`14.5`), 20° (`20`), 30° (`30`)* | `pa` |
| Number of teeth on the gear | 30 | `teeth` |
| Diametral pitch | 24 | `dp` |
| Module *(not always shown)* | 1 mm | `module` |

## Example

With the starting values above:

```text
Module                       = 1.0583 mm
Cutter                       = number 4, for 26 to 34 teeth
Pin diameter                 = 9.409 mm  (0.3704 in)
Distance between pin centres = 10.319 mm  (0.4062 in)
Infeed                       = 3.037 mm  (0.1196 in)
Width of cutter              = 4.233 mm  (0.1667 in)
Diameter of gear blank       = 33.867 mm  (1.3333 in)
Depth of teeth               = 2.328 mm  (0.0917 in)
```

## Running it

Choose it in the Windows program, or run `python cutter.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python cutter.py name=value`.

## Original notes

*By Marv Klotz, for Joe Smit's DOS program.*

Johan (Joe) Smit of South Africa helped simplify the process of making cutters to make gears.  He took the calculations from an article in "Model Engineers' Workshop" - Making Gear Cutters an Update, No. 41, March/April 1997 - and incorporated them into a Visual Basic program.

Joe didn't provide any writeup but rather recommends the excellent treatise on the subject written by John Stevenson.  Said writeup can be found at:

www.metalwebnews.com/howto/gear/gear1.html

(That website has moved or gone. The Wayback Machine may have a copy.)
