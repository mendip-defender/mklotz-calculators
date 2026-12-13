# Auger flights

Flat rings to cut, slit and stretch into the screw of an auger.

Flat rings for making an auger (screw conveyor). Cut each ring from sheet, slit it along a radius, pull
it out along the shaft until it forms the screw, and weld it on.

Two answers are given. Use any units, but the same ones throughout.

* **Marv's ring** is a complete ring. Its edges are the right length for one turn of the screw, but it is
  narrower than the finished flight, so the metal has to stretch across its width as well.
* **The full-width ring** is as wide as the finished flight, and its edges are also the right length once
  a wedge is cut out. Leave the wedge in and the ring makes a little more than one turn.

Neither allows for the metal stretching as it is pulled into shape, so make a trial piece first.

## How it works

In one turn, an edge of diameter `D` on a screw of pitch `P` follows a helix of length
`L = sqrt( (π D)² + P² )`. With `L1` the length at the outside, `L2` the length at the shaft and
`W` the width of the flight, `(outside diameter - shaft diameter) / 2`:

* Marv's ring has diameters `L1 / π` and `L2 / π`
* the full-width ring has inside radius `r = W L2 / (L1 - L2)` and outside radius `r + W`, and covers an
  angle of `L2 / r` radians

![Marv's ring](helix.svg)

![Full-width ring](helix-2.svg)

![Finished auger](helix-3.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Outside diameter of finished helix | 18 | `od` |
| Inside diameter of finished helix (shaft) | 6 | `id` |
| Pitch of finished helix | 18 | `pitch` |

## Example

With the starting values above:

```text
Marv's ring (complete)
----------------------
Outside diameter of flight pattern = 18.8899
Inside diameter of flight pattern  = 8.2963
Width of ring                      = 5.2968

Full-width ring (with a wedge cut out)
--------------------------------------
Outside diameter                   = 21.3977
Inside diameter                    = 9.3977
Width of ring                      = 6.0000
Wedge to cut out                   = 42.1912 deg
Turns made if the wedge is left in = 1.1328

Finished screw
--------------
Width of flight                    = 6.0000
Length of outer edge, one turn     = 59.3443
Length of inner edge, one turn     = 26.0635
```

## Running it

Choose it in the Windows program, or run `python helix.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python helix.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program. Some prompts and file names differ here.*

One way to make an auger is to cut annular shaped (washer-shaped) pieces from flat stock, slit them along a radius, then stretch them out and weld them to a circular shaft. If the diameter of the finished auger is to be 'D', the od of the annulus must be larger than 'D' because the act of stretching the piece to form one turn of the 'screw' will cause the diameter of the annulus to 'shrink'.  The same argument applies to the id of the annulus.  It must be larger than the diameter of the shaft.  The allowance needed for these effects depends on the 'pitch' of the auger.

Think of it this way.  The outer circumference of the annulus must be equal to the distance measured along the edge of the flight as we move through one revolution.  This distance is longer than the circumference of the auger and the amount of length depends on the pitch of the auger.

As an example, using the program defaults, we get:

```text
Outside diameter of finished helix [18] ?
Inside diameter of finished helix [6] ?
Pitch of finished helix [18] ?

Outside diameter of flight pattern = 18.8899
Inside diameter of flight pattern = 8.2963
```

Here we want a finished auger that is 18 units in diameter.  (Any units can be used - just be consistent.  Answers will be in terms of whatever units were used for the inputs.)  It will be mounted on a 6 unit diameter shaft.  The pitch of the auger is 18 units - whatever the auger is moving will be moved 18 units in one revolution of the shaft.

Each flight will consist of a circular piece 18.8899 units in diameter with a 8.2963 unit diameter hole in the middle.

If you're building an auger, you should note that, once the annulus is deformed into the proper screw shape, it will not complete one full revolution of the shaft.  Keep this in mind when planning your layout.

I must admit that I've never built an auger.  If you use this program, I'd appreciate some feedback (good or bad) on how well it worked in your application.  You can contact me at:  mklotz@alum.mit.edu
