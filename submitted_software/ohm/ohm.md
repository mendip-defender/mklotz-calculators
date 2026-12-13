# Ohm's law

Voltage, current, resistance and power from any two of them. By Battle Vaughan.

Ohm's law: enter any two of voltage, current, resistance and power, and leave the other two blank.

For alternating current with a phase angle between voltage and current, enter the angle as well. The resistance
is then the impedance, and the power is the true power in watts. Leave the angle at 0 for direct current, or for
heaters and filament lamps.

## How it works

`volts = amps × ohms` and `watts = volts × amps × cos(phase angle)`.

## Credit

Written by Battle Vaughan in GW-BASIC. Marv Klotz turned it into C in February 1999.

![Circuit](ohm.svg)

## Inputs

| Input | Starts as | Name |
| --- | --- | --- |
| Phase angle (0 for DC) | 0 deg | `phase` |
| Voltage | 12 volts | `volts` |
| Current | 2 amps | `amps` |
| Resistance or impedance | (blank) | `ohms` |
| Power | (blank) | `watts` |

## Example

With the starting values above:

```text
Voltage    = 12.0000 volts
Current    = 2.0000 amps
Resistance = 6.0000 ohms
Power      = 24.0000 watts
```

## Running it

Choose it in the Windows program, or run `python ohm.py` for a window of its own. Add `--cli` to be asked for each value in the terminal, or give values directly: `python ohm.py name=value`.
