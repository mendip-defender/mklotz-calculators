# Vehicle gearing

Road speed, rpm, axle ratio, tyres and overdrive. After Marv Windecker.

Road speed, engine speed, axle ratio, tyre size and overdrive ratio for a vehicle. Enter any four and leave the unknown one blank.

* For the tyre, measure from the road to the middle of the hub and double it. That allows for the tyre squashing under load.
* The overdrive ratio is turns of the engine for each turn of the propeller shaft, so it is below 1 for an overdrive and 1 for direct
  drive. You can put in a lower gear's ratio instead, for example 2.80 for first gear.
* Without a locked torque converter, an automatic slips. A value of 1.10 in place of 1 allows for 10%.

## How it works

`mph = rpm × π × tyre diameter × 60 / (63360 × axle ratio × overdrive ratio)`. There are 63,360 inches in a mile.

## Credit

After the Redneck Gear Ratio Calculator by Marv Windecker, version 2.20, 1997. That program came without its source code, so this one
was written from its description.

![Road speed in this gear](gearing.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Axle ratio | 3.23 to 1 | `axle` |
| Engine speed | 2500 rpm | `rpm` |
| Road speed | (blank) | `mph` |
| Tyre diameter | 29 in | `tyre` |
| Overdrive ratio | 1 to 1 | `od` |

## Example

With the starting values above:

```text
Axle ratio              = 3.230 to 1
Engine speed            = 2500 rpm
Road speed              = 66.8 mph
                        = 107.5 km/h
Tyre diameter           = 29.0 in
Overdrive ratio         = 1.000 to 1
Speed for each 1000 rpm = 26.71 mph
```

## Running it

Choose it in the Windows program, or run `python gearing.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python gearing.py name=value`.

## Original notes

*By Marv Windecker, for the Redneck Gear Ratio Calculator.*

- One thing I would like to stress is the "tire height" entry. Since tire squat reduces effective tire diameter, the best method is to measure from the ground to axle centerline and then multiply this figure by 2. This will result in a more accurate result than simply measuring the tire's diameter. Side note here: while calibrating a new electronic speedo in a highway tractor with the aid of a GPS unit, we noticed a difference of several percent in the speedo reading when going from empty to loaded due to tire squat. I might add that the tires were properly inflated and legal weight loads were being carried.

- Another factor to consider is torque-converter slippage in auto-trans equipped vehicles (this would not apply to lockup converters - when they're locked) I can't give you a figure for slippage, unfortunately. There are too many variables. 5 to 10 % might be close for a "normal" vehicle at highway speeds. A value of 1.10 in the OD ratio slot would automatically add 10 % slippage to your results. (assuming no actual overdrive in trans)

- The OD slot can also be used for entering transmission reduction ratios; for instance, if you have a 2.80 to 1 first gear ratio, you can find out how fast she'll travel in first. Enter the other parameters in the normal fashion.

Happy motoring, trucking, pulling, plowing or whatever to ya!!!

The full text, with its disclaimer of warranties, is in [Readme.txt](../../archived_utilities/submitted_software/gearing/Readme.txt).
