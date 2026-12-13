# Flat shape of a curved plate

Develop a plate that bends one way, such as a boat's side. After Richard Williams.

Find the flat shape to cut for a plate that will be bent round formers, such as a plank or panel of a multi-chine boat. The plate must
bend in one direction only, along its length.

Put the boat or other part so that X runs along the plate. Then describe the two long edges, with at least two points on each: `TOP` on a line of its own, then `x, y, z` for each point, then `BOTTOM` and
its points. X must get bigger from point to point. Both edges must start at the same X and finish at the same X. A pointed end has both
edges at the same point. For a sloping end, carry one of the edges round the corner.

A smooth curve is drawn through the points, so give more of them where an edge bends sharply.

The result is a table of points to mark out on the flat sheet and join up. X runs along the sheet.

## How it works

At any X, the plate is taken to be straight from one edge to the other. It is cut into many narrow strips in that way. Each strip is laid out
flat beside the last, as two triangles with sides of their true length. The curve between two points is a cubic through the four nearest.

The plate should not curve tighter than about 100 times its thickness, and the sheet should stretch the same in all directions.

## The fit check

A real plate can only bend one way at a time. If the shape also twists, the straight lines from edge to edge are not really where the plate wants to bend. *Worst mismatch*
compares the corner-to-corner lengths on the flat and on the curved plate. If it is not small against the plate's thickness, try a paper model first.

## Credit and conditions

After the Plate Development Tool by Richard Williams, copyright R.W.W., November 2002, revised in May 2003. It may be used, shared and changed free of charge for **non-commercial use**, and may
not be sold. Commercial use has to be agreed with the author. **This is a changed version, and the accuracy of the changes has not been verified by Richard Williams.** It was written
afresh from the description of the method. The file is called `platedev.py` here because Marv's collection already has a `plate`. The original reads and writes DXF drawing files, finds the edges itself, and works outwards from the middle.

![Flat plate](platedev.svg)

![On the part](platedev-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Number of points to list | 13 | `rows` |
| Number of strips | 2000 | `steps` |
| The two long edges | built-in example | `data` |

## Example

With the starting values above:

```text
Length of sheet needed                   = 123.7874
Width of sheet needed                    = 29.2581
Area of plate                            = 3103.121
Length along top edge                    = 124.0212
Length along bottom edge                 = 123.9380
Worst mismatch, added up along the plate = 0.0000

Points to mark on the flat sheet
On the part, X     Top X    Top Y  Bottom X  Bottom Y
--------------  --------  -------  --------  --------
        0.0000    0.1051  29.2581    0.0000    3.2583
       10.0200   11.1585  27.9890   11.0555    2.4962
       19.9800   21.8831  26.9496   21.7814    1.7765
       30.0000   32.4437  26.1274   32.3426    1.1276
       40.0200   42.8130  25.5290   42.7122    0.5910
       49.9800   52.9706  25.1559   52.8697    0.2056
       60.0000   63.0806  25.0035   62.9796    0.0037
       70.0200   73.1250  25.0745   73.0240    0.0747
       79.9800   83.0881  25.3662   82.9871    0.3664
       90.0000   93.1343  25.8820   93.0333    0.8822
      100.0200  103.2480  26.6207  103.1469    1.6209
      109.9800  113.4109  27.5756  113.3098    2.5758
      120.0000  123.7874  28.7581  123.6864    3.7583
Non-commercial use only. See Help for the conditions.
```

## Running it

Choose it in the Windows program, or run `python platedev.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python platedev.py name=value`.

## Original notes

*Richard Williams wrote these.*

The full notes, about preparing a CAD drawing for the DOS program and the mathematics it uses, are in [AboutPlate.txt](../../archived_utilities/submitted_software/plate/AboutPlate.txt).
