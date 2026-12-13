# Odd radius with an end mill

Tilt an end mill to cut a groove of larger radius. Method by Steve Steven.

Cut a shallow groove of odd radius with an ordinary end mill, by tilting the mill over. The edge of a tilted end mill
sweeps out a curve that is close to part of a larger circle. It is often used for the bottoms of rifle scope
mounts, where they meet the barrel or receiver.

Enter the radius wanted, the error you can accept, and either the depth or the width of the groove. The program gives the
smallest cutter that will do it, then the tilt for the cutter you choose. Be sure the cutter is exactly on
centre, with the work level from side to side.

## How it works

With `R` the radius wanted, `r` the radius of the cutter, `D` the depth, `W` half the width, `E` the error in radius and
`A` the angle of the cutter's axis from vertical:

* smallest angle for a given error: `sin A = 1 / sqrt(1 + 8 (E/R) (R²/D²))`
* smallest cutter, at that angle: `r = R (2 + (D/R)(1/sin² A - 1)) / (2 / sin A)`
* angle for the cutter you use: `sin A = (D/r) / (1 - sqrt(1 - 2 R D/r² + (D/r)²))`
* error it leaves: `E = (R/8)(D²/R²)(1/sin² A - 1)`

Two simpler rules are shown as a check: `sin A = (R - sqrt(R² - W²)) / (r - sqrt(r² - W²))`, and for a very shallow
groove `sin A = r / R`.

## Credit

The method is by Horace K. B. "Steve" Steven, Jr. Marv Klotz wrote the program, between 2001 and 2004.

![Groove, seen from the end](radius.svg)

![Cutter, seen from the side](radius-2.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Radius wanted | 0.5625 | `radius` |
| Allowable error in the radius | 0.01 | `error` |
| Size of the groove by | Depth<br>*choices: Depth (`d`), Width (`w`)* | `known` |
| Depth of groove | 0.1 | `depth` |
| Width of groove *(not always shown)* | 0.6 | `width` |
| Cutter diameter (blank to suggest one) | (blank) | `cutter` |
| Units | in<br>*choices: in, mm* | `units` |

## Example

With the starting values above:

```text
Depth of cut                    = 0.1000 in
Width of cut                    = 0.6403 in
Smallest tilt for that error    = 25.2394 deg
Smallest cutter that will do    = 0.6716 in

With a 0.898291 in cutter
-------------------------
Tilt from vertical              = 48.2036 deg
Error it leaves in the radius   = 0.0018 in
Tilt by Steve's second method   = 48.2036 deg
Tilt by his first, rough method = 52.9853 deg
```

## Running it

Choose it in the Windows program, or run `python radius.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python radius.py name=value`.

## Original notes

*By Marv Klotz, up to the line. The rest is by Steve Steven, whom Marv's notes call Steve Horace.*

If you tilt an endmill off vertical and then use it to cut a shallow groove in a workpiece, it will cut a radiused groove with a radius different from the half-diameter of the endmill.  Machinists use this trick to cut odd-sized radii when a cutter of the required diameter is not to hand.  A typical application might be recessing the bottom of rifle scope mounts to fit a barrel/receiver radius.

The calculations that relate groove radius and depth, endmill diameter and tilt off vertical are complicated and non-intuitive.  Thankfully, Steve Horace has beaten the problem to death.  In his writeup below, Steve supplies three methods of making the required calculations.  I've programmed the most complex (and most accurate) third method.  As a check it calculates, internally, the width of the cut and solves Steve's second relation.  The first method is trivial enough to carry out on a scientific calculator and requires no program.

For those of you who have back issues of HSM (Home Shop Machinist magazine), pg.10 of the May/June 1988 issue has a treatise on deriving Steve's second relation.

---

```text
Listed below are three methods for getting a non-standard radius from a mill
cutter.  

The first is for a rough approximation, the second for a closer approximation,
and the third for setting the error you are willing to accept.

* denotes multiplication, / denotes division, [] denotes expotientals (squares
and square roots),
() and {} denote groupings of operators

Method 1:R=radius desired, r=radius of cutter, R must be greater than r 
Formula: r/R = sine of angle from vertical to cutter axis

Method 2: R = radius desired, r = radius of cutter, W = half-width of cut, R
must be greater than r

         R-(R[2]-W[2])[1/2]
Formula: ------------------- = sine of angle from vertical to cutter axis
         r-(r[2]-W[2])[1/2]

Method 3: First the deviation from the ideal radius must be defined, and then
the  depth of the cut, and the ideal radius desired.  

Let E = error allowable in cut, D = depth of cut, R = radius desired, alpha =
angle from  vertical to set cutter, and r = radius of cutter.  Find alpha and
r with D,R and E known.    All dimensions in inches and decimal inches.

Calculate D from the geometry of the job.  


Formula 1:
                            D/r 
sin alpha = ----------------------------------   = sine of angle from vertical
            1-{1-2*(R*D/r[2]) + (D/r)[2]}[1/2]        to  cutter axis 
                           

Formula 2
               2 + (D/R)*{(1/sin[2]alpha) -1} 
      r = R* {--------------------------------} =     exact radius of cutter
                         (2/sin alpha)                at minimum angle alpha

Formula 3: 

E = (R/8)*(D[2]/R[2])*{(1/sin[2] alpha) -1}  =  error in radius 

Formula 4:
                          1
sin alpha = ------------------------------  = sin of minimum angle of
           {1 + 8*(E/R)*(R[2]/D[2])}[1/2]     inclination at specified error


Procedure: Select the D, R and E for the job.  E is calculated from the width
and radius of the cut.

Next, calculate an angle using formula 4.

Then, use Formula 2 to find the cutter radius for that angle.  It will
normally not be a  standard size. 

Now, select an available cutter larger than the size found, but smaller than
the radius desired.  

Compute the new angle alpha for the available cutter using Formula 1. 

Formula 3 will calculate the exact error if needed.

When to use which method depends on the accuracy required and tools available.
If a tool close  to the desired size is available, either method 1 or 2 will
give good results.  If the need is  for a 6" radius and  the largest cutter is
3.5" radius, method 3 will give best results.

Set up the work in the mill at the angle required and cut until the full
surface is radiused.   Be careful to be on center before cutting, and to have
the work level left to right.
```
