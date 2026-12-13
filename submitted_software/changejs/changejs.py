"""
Choose change wheels for a lathe with a metric leadscrew, to cut metric or imperial threads, or for a fine feed.

A fixed wheel on the headstock spindle drives the first wheel on the quadrant. The quadrant has one or two axles, each with a pair of wheels fixed together, and the last
drives the wheel on the leadscrew.

The data has two versions of the Emco Compact 8, the lathe the original program came with: one with its standard wheels and one with every wheel from 20 to 80. Add your own lathe by copying one
of them. Each starts with `LATHE =` and a name, and needs these lines:

| Line | Meaning |
| --- | --- |
| `SPINDLE` | teeth on the spindle wheel |
| `LEADSCREW` | pitch of the leadscrew, mm |
| `AXLES` | axles on the quadrant, 1 or 2 |
| `SMALLEST FIRST` | fewest teeth on the first wheel, so that it reaches the spindle wheel |
| `DIFFERENCE` | how many more teeth the first wheel must have than the one fixed to it, so that the second clears the spindle wheel |
| `MODULE` and `CENTRES` | size of the teeth, and distance from spindle to leadscrew, mm |
| `WHEELS` | your wheels. Write a range as `20-80`, and give a wheel twice if you have two |

### How it works

`pitch = leadscrew pitch × driving wheels multiplied together / driven wheels multiplied together`. Every set of wheels is tried. Sets that cannot reach from the spindle to the leadscrew are left out. Check the rest on the
lathe, as the length and shape of the quadrant are not known.

### Credit

After ChangeWheels by Jaring M. Siemensma, copyright 2005. That Windows program came without its source code, so this one was written from its
description and its lathe data.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from mklotz import *  # noqa: E402,F403


from bisect import bisect_left, bisect_right
from itertools import combinations, permutations
from mklotz.gears import draw_train

PITCHES = [("0.5", "M3, 0.5 mm"), ("0.7", "M4, 0.7 mm"), ("0.8", "M5, 0.8 mm"), ("1", "M6, 1 mm"), ("1.25", "M8, 1.25 mm"), ("1.5", "M10, 1.5 mm"), ("1.75", "M12, 1.75 mm"),
           ("mm", "Another pitch, in mm"), ("tpi", "Threads per inch")]


def lathes(text):
    out, now = [], None
    for l in data_lines(text):
        if "=" not in l:
            continue
        k, x = (s.strip() for s in l.split("=", 1))
        k = k.upper()
        if k == "LATHE":
            now = {"LATHE": x}
            out.append(now)
        elif now is not None:
            now[k] = x
    return out


def wheels(text):
    out = []
    for w in text.replace(",", " ").split():
        a, _, b = w.partition("-")
        need(a.isdigit() and (not b or b.isdigit()), f"“{w}” is not a wheel or a range of wheels.")
        out += list(range(int(a), int(b or a) + 1))
    need(all(5 <= w <= 400 for w in out), "Wheels must have between 5 and 400 teeth.")
    need(len(out) <= 100, "Use no more than 100 wheels.")
    return sorted(out)


def find(L, want, tol, tick):
    """([(error, drivers, driven, pitch)], whether some were left out), best first. Drivers start with the spindle wheel."""
    z0, screw, axles = int(L["SPINDLE"]), L["LEADSCREW"], int(L["AXLES"])
    gap = 2 * L["CENTRES"] / L["MODULE"]                                        # in teeth
    ok = lambda a, b: a >= L["SMALLEST FIRST"] and a - b >= L["DIFFERENCE"]
    have = L["WHEELS"]
    count = {w: have.count(w) for w in have}
    best, cut = {}, False
    order = lambda s: (round(s[1][0], 10), len(s[1][1]), s[1][1], s[1][2])
    for n in range(1, axles + 1):
        drv = sorted({c for c in combinations(have, n)}, key=math.prod)
        prods = [math.prod(d) for d in drv]
        for i, dvn in enumerate({c for c in combinations(have, n + 1)}):
            if i % 200 == 0:
                tick()
            need_p = want / screw * math.prod(dvn) / z0
            for k in range(bisect_left(prods, need_p * (1 - tol) - 1e-9), bisect_right(prods, need_p * (1 + tol) + 1e-9)):
                d = drv[k]
                used = d + dvn
                if any(used.count(w) > count[w] for w in used):
                    continue
                p = screw * z0 * prods[k] / math.prod(dvn)
                if abs(p / want - 1) > tol + 1e-12:
                    continue
                for a in permutations(dvn):
                    done = False
                    for b in permutations(d):
                        reach = [z0 + a[0]] + [b[j] + a[j + 1] for j in range(n)]
                        if ok(a[0], b[0]) and sum(reach) >= gap and 2 * max(reach) <= sum(reach) + gap:
                            best.setdefault((d, dvn), (abs(p / want - 1), (z0, *b), a, p))
                            done = True
                            break
                    if done:
                        break
            if len(best) > 6000:                                                # plenty: keep the closest and look only for better
                best, cut = dict(sorted(best.items(), key=order)[:1000]), True
                tol = min(tol, max(s[0] for s in best.values()))
    return [s for _, s in sorted(best.items(), key=order)], cut


def compute(v, out):
    L = next((dict(x) for x in lathes(v.data) if x["LATHE"] == v.lathe), None)
    need(L, "The data needs at least one lathe, starting with LATHE = and its name.")
    for k in ("SPINDLE", "LEADSCREW", "AXLES", "SMALLEST FIRST", "DIFFERENCE", "MODULE", "CENTRES"):
        need(k in L, f"The data for this lathe has no {k} line.")
        L[k] = atof(L[k])
    need("WHEELS" in L, "The data for this lathe has no WHEELS line.")
    L["WHEELS"] = wheels(L["WHEELS"])
    need(min(L["SPINDLE"], L["LEADSCREW"], L["MODULE"]) > 0 and L["AXLES"] in (1, 2), "Check the spindle wheel, leadscrew, module and number of axles.")
    want = 25.4 / v.tpi if v.pitch == "tpi" and v.tpi else v.mm if v.pitch == "mm" else 0 if v.pitch == "tpi" else float(v.pitch)
    need(want > 0, "The pitch must be greater than zero.")
    need(0 <= v.tol <= 5, "Allow an error between 0 and 5%.")
    out.value("Pitch wanted", want, "mm")
    got, cut = find(L, want, v.tol / 100, v.tick)
    out.best = got[0] if got else None
    if not got:
        out.warn("No set of wheels is close enough. Allow a larger error.")
        return
    _, b, a, p = got[0]
    out.main("Best wheels", "  ".join(f"{x}:{y}" for x, y in zip(b, a)))
    out.value("Pitch they give", p, "mm", 5)
    out.value("", 25.4 / p, "threads per inch")
    out.value("Error", 100 * (p / want - 1), "%")
    rows = []
    for _, b, a, p in got[:100]:
        rows.append((str(b[0]), f"{a[0]} / {b[1]}", f"{a[1]} / {b[2]}" if len(b) > 2 else "-", str(a[-1]), p, 100 * (p / want - 1)))
    out.table(["Spindle", "First axle", "Second axle", "Leadscrew", "Pitch, mm", "Error, %"], rows, [0, 0, 0, 0, 5, 4], "The closest 100 sets of wheels" if cut else f"{'Best 100 of ' if len(got) > 100 else ''}{len(got)} set{'s' * (len(got) > 1)} of wheels")
    out.text("On each axle, the first wheel is driven and the second one drives.")


def draw(v, out):
    if not out.best:
        return None
    return draw_train(out.best[1], out.best[2], "Best set of wheels")


calc = Calculator(
    "Change wheels, metric lathe",
    "Wheels for metric or imperial threads on a metric lathe. After Jaring Siemensma.",
    [Choice("lathe", "Lathe", lambda v: [x["LATHE"] for x in lathes(v.data)]), Choice("pitch", "Thread", PITCHES, "1.25"), Num("mm", "Pitch", 0.1, "mm", show=lambda v: v.pitch == "mm"),
     Num("tpi", "Threads per inch", 20.0, show=lambda v: v.pitch == "tpi"), Num("tol", "Error allowed", 0.1, "%"), Data("data", "Lathes and their wheels", "CHANGEJS.DAT")],
    compute, draw, slow=True)


if __name__ == "__main__":
    calc.main()
