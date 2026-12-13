# Marv Klotz's workshop calculators

Python versions of the calculators on Marvin W. Klotz's website for home machinists, with a Windows program that puts them all in one window. Marv wrote 134 of them, and 19 were sent in by other people. The originals are here too, in [archived_utilities](archived_utilities).

[index.md](index.md) lists every calculator, with a link to its page.

## Using it

**On Windows**, [download Mklotz.Calculators.exe](https://github.com/mendip-defender/mklotz-calculators/releases/latest/download/Mklotz.Calculators.exe) from the [latest release](https://github.com/mendip-defender/mklotz-calculators/releases/latest) and run it. It needs no installation and no Python. There is a tab for each group, a list of calculators down the left side, and a search box above the list. Answers and drawings update as you type. **Help** (or F1) shows the notes for a calculator.

The exe is not signed, so Windows may show a "Windows protected your PC" message the first time it runs.

**With Python 3.10 or later** (with Tk, which the python.org installer includes) nothing else has to be installed:

    python calculators.py                                          the full window
    python home_shop_software/boltcirc/boltcirc.py                 one calculator in its own window
    python home_shop_software/boltcirc/boltcirc.py --cli           questions in the terminal, like the DOS program
    python home_shop_software/boltcirc/boltcirc.py n=8 r=2.5       straight to the answer
    python home_shop_software/boltcirc/boltcirc.py --help          the names of the inputs

## What is here

| | |
| --- | --- |
| `home_shop_software`, `mathematical_software`, `miscellaneous_software`, `submitted_software` | One folder per calculator, as in the original collection: the `.py` program, its `.DAT` data, a `.md` page with the notes, and pictures |
| `mklotz` | Code the calculators share: inputs and results, drawings, the window |
| `tests` | `python tests/test_calculators.py` |
| `archived_utilities` | The original DOS and Windows programs, source and notes |
| `tools` | `build_exe.py` makes the exe, `make_docs.py` refreshes the pages and diagrams, `make_icon.py` draws the icon, `try_exe.ps1` checks that the exe opens |

Each page keeps the author's own text under "Original notes". Where there was no text file, the page was written from the program itself. Two folders in the home shop group, `data` and `hints`, hold reference pages only. So does `gcode` in the submitted group.

The calculators use each `.DAT` file as their starting data. In the window, you can edit the data, open a file of your own, or save your version.

The Windows program is not kept in the repository itself. [A GitHub Action](.github/workflows/windows.yml) tests the calculators and builds it after every change, and publishes it as a release when a version tag such as `v1.2` is pushed. The text of the release comes from [release_notes.md](.github/release_notes.md). To build it on your own PC:

    python -m pip install pyinstaller
    python tools/build_exe.py

## The originals

Marv gave these programs away on his website, myvirtualnetwork.com/mklotz, which no longer shows them. The Wayback Machine has [a copy of the site from January 2024](https://web.archive.org/web/20240116135236/http://myvirtualnetwork.com/mklotz/). The copies in [archived_utilities](archived_utilities) were collected by Andy Goulden while the site was up, except `helix` and the submitted programs, which came from the Wayback Machine in December 2026. [archive_index.md](archived_utilities/archive_index.md) has Marv's own description of each one.

Nearly all the `.EXE` files are DOS programs and will not run directly on a modern PC. To use them, install [DOSBox](https://www.dosbox.com/) and open one with it, for example `dosbox 3WIRE.EXE`. Marv's all have their C source beside them, and most have a `.TXT` file of notes.

## Submitted programs

People also sent Marv their own programs. Thank you to all of them:

| Program | By | Conditions |
| --- | --- | --- |
| boilers, spring | Eugene "Gene" V. Rutkowski, Seattle, USA. Marv put spring into C | |
| boltload, plate (`platedev` here) | Richard Williams, UK, copyright R.W.W. | **Non-commercial use only**, and not to be sold. Ask the author about commercial use |
| changejs | Jaring M. Siemensma, the Netherlands, copyright 2005 | |
| csk, keyway, ohm, taper | Battle Vaughan. Marv put them into C | |
| cutter | Johan "Joe" Smit, South Africa | |
| ee | Mark Morley, Victoria, Canada, copyright 1992 | Free to use with credit, and nobody may be charged for it |
| gcode | Oliver Smit, South Africa | |
| gearing | Marv Windecker, copyright 1997 | Freeware, with no warranty |
| math (`mathex` here) | Dale Holt, Colorado, USA, copyright 1993 | |
| pipecon | Martin Connelly, Lincoln, UK | |
| radius | Method by Horace K. B. "Steve" Steven, Jr. Program by Marv | |
| springk | Formula by Dave Baker, Puma Race Engines, UK. Program by Marv | |
| steamhp | Don Nichols. Marv wrote this version | |
| steamt | Marv, who listed it here | |
| units | GNU units by Adrian Mariano, data copyright Free Software Foundation. Windows version by Przemek Klosowski | [GNU GPL](submitted_software/units/COPYING), version 2 or later |

The authors could not be asked before their programs were added here. **If one of these is yours and you would like it changed or removed, please [open an issue](https://github.com/mendip-defender/mklotz-calculators/issues) and it will be done.**

The Python versions are new programs, not changed copies, and the authors have not checked them. Three programs came without source code, so changejs, gearing and pipecon were written from their descriptions. gcode had no description to work from either, so only the original is here.

## How the answers were checked

The original C programs were compiled and run with the same inputs as the Python versions, and the printed numbers were compared. `tests/original_answers.json` holds the results for 113 of the 153 calculators. The others, such as the interactive ones and those that print only whole numbers or text, were checked in other ways: side by side by eye, against known values, or against the examples in the notes. They have had less checking.

Among the submitted ones, boilers and cutter were compared with their BASIC source, and units with the examples in its manual. platedev, pipecon and changejs were checked on shapes and gear trains with known answers, because the originals could not be run.

## Where the answers differ from the originals

Mistakes put right:

| Calculator | Change |
| --- | --- |
| atmos76, temp, rpc | 0 °C is 273.15 K (the originals used 273.18 or 273.16) |
| cep | The rotated axes were wrong when the two errors are correlated |
| cone | The "included angle" was half the angle |
| conrod | One clearance distance divided by the cosine where it should multiply |
| curfit | The adjusted fit figure counted one term too few, and mixed logarithms with plain values. Points that a curve cannot use are left out, with a warning |
| cutlist | Missed the last entry |
| doomsday | The leap-year test was wrong for century years. BC years and a choice of calendar change are new |
| ftaper | Taper is twice the tangent of the half angle, not twice the sine |
| gas | The unit labelled kPa was really MPa |
| gearpa | A typing error in the table, 53 for 63 |
| loft | The pitch diameter was labelled in² |
| mandrel | The phosphor-bronze constants were wrong. They now come from a published fit to the data in Kozo Hiraoka's article, so treat the result as a starting point |
| pcd | Labels put right |
| polycone | The area of each face was half what it should be |
| unit | Wrong values for the hand, pennyweight, neutron mass, square degree, light year, parsec, BTU and newton metre |
| 234 | Solves every quartic. The original could give up on some |

Among the submitted programs:

| Calculator | Change |
| --- | --- |
| cutter | 13 teeth gave no answer, 10 was refused, and 12 used the sizes for 10 |
| ee | `2^3^2` gave 8, and `1.5e3` was read as 1.5 |
| spring | For a leaf spring, the prompt asked for half the length but the formulas need the whole span, which gave twice the safe load. Two labels were also swapped |
| steamt | 0 °C is 273.15 K, as above |
| units | `au` and `arabictradepound`, which slips in the data file had lost, work again |

platedev takes a table of points instead of a DXF drawing, and boltload solves its equations directly instead of in steps.

helix gives Marv's ring and adds a second one. Marv's ring is narrower than the finished flight, so the metal has to stretch across its width. The second is full width, with a wedge cut out.

Same idea, worked more exactly: bucket, buoy, dipstick and rattle use exact formulas or finer steps. mtaper and sinebar round the stack of blocks to the nearest size instead of rounding down.

Changed to suit a window:

- change, changex, ddh, gearatio, gearfind and gearf2 list each set of gears once, best first.
- Calculators where you enter what you know (triangle, sphere, cseg and others) want exactly the number of values they need, with the rest left blank.
- scalc, mix and xymwk are forms instead of keyboard-driven screens.
- photo, which captured the DOS screen, adds results to `PHOTO.TXT` in your Documents folder.
- links starts with different example sizes.

Check any result that matters before you cut metal.

## Questions and mistakes

If an answer looks wrong, please [open an issue](https://github.com/mendip-defender/mklotz-calculators/issues) with the calculator's name and the numbers you entered.

## Credits and licence

**Marvin W. Klotz** wrote the original programs and notes, and gave them away for many years. When Andy Goulden asked to convert and share them, Marv replied:

> "I'll tell you the same thing I've told all the people who have made a similar request - you have my full permission to recode the material into whatever language you like and distribute the result however you wish."

**[Andy Goulden](https://github.com/andygoulden)** saved the originals before the website went, got that permission, and put them on GitHub as [mklotzpy](https://github.com/andygoulden/mklotzpy). This project began as a copy of that one and would not exist without it.

The Python versions, drawings and Windows program were made with the help of Claude, Anthropic's AI model.

The code written for this project is under the [MIT licence](LICENSE). That licence does not cover Marv's own programs and notes, which Marv described as freeware and shared with the permission above. It does not cover the submitted programs either. They belong to their authors, under the conditions in [the table above](#submitted-programs), and the same conditions are kept for the Python versions of boltload, platedev and ee. The data file for units is under the GNU GPL.
