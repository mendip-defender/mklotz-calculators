# Loads in a group of bolts

How an off-centre load is shared between bolts. After Richard Williams.

How a load is shared between a group of bolts, when the load is not at the middle of the group. It works in three dimensions: the bolts can be
anywhere, and the load can push in any direction at any point.

The part being held is taken as rigid, and each bolt as a spring. The stiffness in X, Y and Z is normally 1 for every bolt. Give one bolt 0 in a direction if it cannot take load that way,
for example in a slotted hole.

In the bolt list, each line is `x, y, z, stiffness in x, in y, in z, axis`. The axis is the way the bolt points: 1 for X, 2 for Y, 3 for Z, or 0 if it is not known. With an axis,
the load is split into a pull along the bolt and a shear across it.

## How it works

Under load the part moves a little and turns a little. Each bolt's load is its stiffness times how far the part moves there. The six unknowns, three movements and three
turns, are found from six equations, as the bolt loads must add up to the applied load and have the same turning effect about every axis.

It gives the loads only. Friction, tightening of the bolts and prying are left out, and it does not say whether a bolt is strong enough.

## Credit and conditions

After BoltLoad by Richard Williams, copyright R.W.W., March 2003, which may be used and shared free of charge for **non-commercial use**. Commercial use has to be agreed with the author.
**This is a changed version.** It was written afresh and solves the equations directly where the original closes in on the answer in steps. Richard Williams has not checked it.

![X across, Y up](boltload.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Load acts at X | 6 | `px` |
| Load acts at Y | 2 | `py` |
| Load acts at Z | 3 | `pz` |
| Load in X direction | 0 | `fx` |
| Load in Y direction | -100 | `fy` |
| Load in Z direction | 0 | `fz` |
| Bolts: x, y, z, stiffness x, y, z, axis | built-in example | `data` |

## Example

With the starting values above:

```text
Most heavily loaded bolt = 2
Load on it               = 67.3146

Load on each bolt
Bolt         X         Y         Z    Total
----  --------  --------  --------  -------
1     -25.0000    0.0000  -37.5000  45.0694
2     -25.0000  -50.0000  -37.5000  67.3146
3      25.0000  -50.0000   37.5000  67.3146
4      25.0000    0.0000   37.5000  45.0694

Bolts with a known direction
Bolt  Axis  Along the bolt    Shear
----  ----  --------------  -------
1     Z           -37.5000  25.0000
2     Z           -37.5000  55.9017
3     Z            37.5000  55.9017
4     Z            37.5000  25.0000
Non-commercial use only. See Help for the conditions.
```

## Running it

Choose it in the Windows program, or run `python boltload.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python boltload.py name=value`.

## Original notes

*Richard Williams wrote these.*

The full notes, with a beginner's guide that explains how bolts share a load, are in [Bolt.txt](../../archived_utilities/submitted_software/boltload/Bolt.txt), with drawings in [Bolt.jpg](../../archived_utilities/submitted_software/boltload/Bolt.jpg). The limits of the method are worth reading there before relying on the figures. In short: the part must be stiff compared with the bolts, an edge that digs in is not allowed for, and with more than three bolts the true loads also depend on how tightly each one fits. Richard asks everyone to check the program for themselves before using it for anything critical.
