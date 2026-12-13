# Boiler water temperature

How hot the water is in a boiler at a given pressure.

The temperature of the water in a boiler from the pressure on its gauge. Marv wrote it to find out how hot a boiler would
have to get before its soft solder melted.

## How it works

The Clausius-Clapeyron equation: `1/T = 1/373.15 - (R / H) ln(P)`, with temperatures in kelvin, `P` the true pressure in
atmospheres (gauge pressure plus 14.696 psi, divided by 14.696), `R` the gas constant and `H` the heat needed to boil water,
40.7 kJ/mol. `H` really gets smaller as the water gets hotter, so the answer is a little low at high pressure: about 1 °F at 100 psi
and 6 °F at 350 psi, compared with steam tables.

## Credit

Written by Marv Klotz in September 2003. It was listed with the submitted software on Marv's website.

![Boiling point of water](steamt.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Boiler gauge pressure | 60 | `p` |
| Pressure in | psi<br>*choices: psi, bar* | `units` |

## Example

With the starting values above:

```text
Water temperature = 307.0 °F
                  = 152.8 °C
True pressure     = 74.70 psi
```

## Running it

Choose it in the Windows program, or run `python steamt.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python steamt.py name=value`.

## Original notes

*By Marv Klotz, for the DOS program.*

I built a boiler and used soft (430 degF melting point) solder to seal all the joints.  (The solder doesn't provide any mechanical strength; it merely serves to establish a water/gas seal of the joints.)

Now, we all know that you can't make hard-boiled eggs on the top of a tall mountain.  The temperature at which water boils depends on the pressure of the gas at the water surface.  The other side of this equation is, of course, that with higher pressure over the water, the boiling temperature will increase.

How high does the boiler pressure have to get before the boiling temperature of the water equals the (430 degF) melting point of the solder?

Folks with a physics background will recognize this problem as an instance of the Clausius-Clapeyron equation.  Now, isn't that a *really* impressive sounding name for an equation?  Any equation with such a formidable name cries out for a program of its own.

I wrote the program such that one inputs the pressure indicated on the boiler gage (i.e., pressure above atmospheric pressure since most boiler gages read zero at one atmosphere) and the program reports the temperature at which water will boil under that pressure.

I was relieved to discover that the boiler pressure would have to get to 350 psi before the boiling temperature reaches 430 degF.  Since the boiler is fitted with a 60 psi safety valve, I don't need to worry about a meltdown.
