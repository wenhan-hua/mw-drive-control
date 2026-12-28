#!/usr/bin/env python3
"""Scan horn count, angle, roll and gain, and print what each configuration buys.

SUPERSEDED, in part, by side_view.py.  This file assumes the two horns can flank
the travel TRANSVERSELY -- left and right in the horizontal plane -- where a
shared x-station makes them equidistant from every atom and a single source can
drive them in phase.  That mounting is not available: the horns must sit ABOVE
the travel, at the two upper corners of the side view, separated along it.  So
the ring rule and the amplitude-addition result below do not apply to the real
geometry; side_view.py replaces them.  What is still good here, because it does
not depend on where the second horn goes, is the single-horn material: the
reproduction of the notes' 20.9%, the gain/angle scan, and the finding that a
20 dBi beam is too narrow to be angled across an 11 cm travel.

Everything here follows from array_model.py; this file only asks it questions.
Run it and read outputs/sweep.txt -- every number quoted in the summary is in
there, next to the configuration that produced it.

Two metrics appear throughout and they are not the same:

  |B|       the magnitude of the microwave field, which is what the source
            notes' 20.9% uniformity figure is computed from
  coupled   the component along B_0 that actually drives |3,0> <-> |4,0>,
            which is what sets the Rabi frequency

The second is the physical one.  Where they disagree, the second wins.
"""
import math

import numpy as np

from array_model import (B0_AXIS, B0_VERT, HALF, HORNS, INCH, LAMBDA, MAX_HORNS,
                         ROLLS_ABOVE_BELOW, ROLLS_AVAILABLE, R_SHIM,
                         R_SIM, TRAVEL, Horn, beamwidth_deg, coherent_safe,
                         field, grid, metrics, opposed_pairs, placed_ring,
                         rabi, ring)

RULE = "-" * 74
WINDOW = (15.0, 60.0)          # the angle range the cell geometry allows


def head(s):
    print(f"\n{s}\n{RULE}")


# ---------------------------------------------------------------- 1
head("1. The baseline: reproducing what the source notes already have")
print("One horn, boresight down the cell axis (theta = 0), metric |B|.")
print(f"{'horn':>9}{'standoff':>11}{'mean':>10}{'RMS':>8}{'edge/edge':>11}{'pi time':>10}")
for g in (10, 15, 20):
    for R in (R_SIM, R_SHIM):
        hs = [Horn(g, 0.0, R=R)]
        m = metrics(hs)
        om = rabi(hs, grid())
        print(f"{g:>6} dBi{R*100:>9.1f}cm{m['mean_khz']:>9.2f}k"
              f"{m['rms']*100:>7.1f}%{om[-1]/om[0]:>10.2f}x"
              f"{m['pi_time_us']:>9.0f}us")
print("\nThe model is calibrated to the 20 dBi / 16 cm mean of 11.80 kHz, but the")
print("20.9% RMS is not fitted -- it comes out, and it comes out the same for all")
print("three gains, because at theta = 0 every atom is within a few degrees of")
print("boresight and the only variation left is 1/r.  That is the notes' number,")
print("and it is a property of the standoff, not of the horn.")

# ---------------------------------------------------------------- 2
head("2. Which arrangements can share one synthesizer")
print("A horn is fixed by its x-station s = R cos(theta) and its offset from the")
print("axis p = R sin(theta).  The distance to an atom at (x,0,0) is")
print("r(x) = sqrt((x-s)^2 + p^2), which depends on nothing else -- not on the")
print("horn's gain, and not on where it sits around the axis.  So horns sharing")
print("one x-station share r(x) exactly, and add in phase at every atom.")
print(f"\n{'arrangement':>36}{'x-stations':>26}{'one source?':>12}")
for name, hs in [
        ("1 horn", [Horn(15, 40.0)]),
        ("2, above + below the cell", ring(2, 15, 40.0, start_roll=90.0)),
        ("3, spaced around the axis", ring(3, 15, 40.0, start_roll=90.0)),
        ("4, spaced around the axis", ring(4, 15, 40.0, start_roll=90.0)),
        ("2+2 at opposite ends", opposed_pairs(2, 15, 40.0)),
        ("2 at different angles", [Horn(15, 30.0), Horn(15, 50.0)])]:
    st = sorted({round(h.station * 100, 2) for h in hs})
    tag = "yes" if coherent_safe(hs) else "NO"
    print(f"{name:>36}{str(st) + ' cm':>26}{tag:>12}")
print("\nThe rule is a ring: any number of horns in one transverse plane, anywhere")
print("around the cell axis, is safe.  Putting horns at both ends is not.")

# ---------------------------------------------------------------- 3
head("3. What it costs to break that rule")
print("2+2 at opposite ends of the travel, 15 dBi, 16 cm, one synthesizer:")
for th in (15.0, 30.0, 45.0, 60.0):
    hs = opposed_pairs(2, 15, th)
    mc = metrics(hs, n=20001)
    mi = metrics(hs, mode="incoherent", n=20001)
    print(f"  theta {th:>4.0f} deg   coherent RMS {mc['rms']*100:>6.1f}%"
          f"  ({mc['extrema']:>3} interior extrema)"
          f"   incoherent RMS {mi['rms']*100:>5.1f}%")
x = grid(20001)
hs = opposed_pairs(2, 15, 30.0)
spread = np.hypot(x - hs[0].station, hs[0].radius) - np.hypot(x - hs[2].station, hs[2].radius)
print(f"\n  At theta = 30 deg the path difference between the two ends sweeps")
print(f"  {spread.min()*100:+.1f} cm to {spread.max()*100:+.1f} cm across the travel"
      f" -- {(spread.max()-spread.min())/LAMBDA:.1f} wavelengths, so the two groups")
print("  run through full constructive and destructive cycles along the way.")
print("  Decorrelating them would need a frequency offset much larger than the")
print("  Rabi frequency, i.e. driving the qubit off resonance, so the incoherent")
print("  column is not available here.  Read the coherent one.")

# ---------------------------------------------------------------- 4
head("4. Angle scan on |B| -- the notes' own metric")
print("One x-station, boresight on the centre of travel.  On this metric adding")
print("horns to a ring multiplies the field by n and leaves the shape untouched,")
print("so RMS here is a property of (gain, theta, standoff) alone.  That stops")
print("being true once polarization is included and the ring members no longer")
print("couple alike -- see section 8.")
for R, rname in ((R_SIM, "16 cm"), (R_SHIM, "10.1 in")):
    print(f"\n  standoff {rname}" + " " * 8 + "RMS of |B|")
    print(f"  {'theta':>7}{'10 dBi':>10}{'15 dBi':>10}{'20 dBi':>10}")
    for th in range(15, 95, 5):
        row = f"  {th:>5} deg"
        for g in (10, 15, 20):
            row += f"{metrics([Horn(g, float(th), R=R)])['rms']*100:>9.1f}%"
        print(row)
print("\nOn this metric the 10 dBi horn just keeps improving towards broadside,")
print("while the 20 dBi horn gets rapidly worse past ~20 deg: its 16 deg beam")
print("cannot cover 11 cm of travel from the side.")

# ---------------------------------------------------------------- 5
head("5. Polarization: which way B_0 points decides where the horns go")
print("The clock transition is driven by the component of B_mw along B_0.  B_mw")
print("is transverse to the propagation direction, so the best projection a horn")
print("can reach at the centre of travel is fixed by geometry alone:")
print(f"\n{'theta':>8}{'B_0 along transport':>22}{'B_0 vertical,':>18}{'B_0 vertical,':>18}")
print(f"{'':>8}{'(any position)':>22}{'horn above':>18}{'horn beside':>18}")
for th in (0, 15, 30, 45, 60, 75, 90):
    t = float(th)
    a = Horn(15, t, roll_deg=90.0).projection(np.array([0.0]))[0]
    v_up = Horn(15, t, roll_deg=90.0).projection(np.array([0.0]), b0=B0_VERT)[0]
    v_sd = Horn(15, t, roll_deg=0.0).projection(np.array([0.0]), b0=B0_VERT)[0]
    print(f"{th:>6} deg{a:>20.3f}{v_up:>18.3f}{v_sd:>18.3f}")
print("\nThis is the one result here that can invert a decision.")
print("  - B_0 along the transport direction: coupling goes as sin(theta).  A horn")
print("    looking down the cell axis does not drive the transition at all -- the")
print("    top row is 0.000, not a small number -- and the arrangement wants to be")
print("    as close to broadside as the cell allows.  Position around the axis")
print("    makes no difference, by symmetry.")
print("  - B_0 vertical: a horn directly above or below the cell goes as")
print("    cos(theta) and wants the opposite, while a horn beside the cell in the")
print("    horizontal plane couples fully at every angle, and -- because k then")
print("    stays perpendicular to B_0 everywhere along the travel -- couples")
print("    uniformly as well, contributing no non-uniformity of its own.")
print("\nNeither source note states which way B_0 points.  Since both notes work")
print("from a horn on or near the cell axis, B_0 is presumably not along the")
print("transport, or the scheme as drawn would not drive the qubit at all.  That")
print("inference needs confirming at the bench; it is not in the notes.")

# ---------------------------------------------------------------- 6
head("6. Angle scan on the coupled field -- the physical metric")
print("Same geometry as section 4, scoring the component along B_0 instead of |B|.")
print("'axial' = B_0 along transport, horn anywhere.  'vertical' = B_0 vertical,")
print("horns beside the cell.  The |B| column is section 4, for comparison.")
for R, rname in ((R_SIM, "16 cm"), (R_SHIM, "10.1 in")):
    print(f"\n  standoff {rname}            RMS of the coupled field")
    print(f"  {'theta':>7}{'|B| only':>11}{'B_0 axial':>12}{'B_0 vertical':>14}")
    for th in range(15, 95, 5):
        hs = [Horn(15, float(th), R=R, roll_deg=0.0)]
        print(f"  {th:>5} deg"
              f"{metrics(hs)['rms']*100:>10.1f}%"
              f"{metrics(hs, polarization=True)['rms']*100:>11.1f}%"
              f"{metrics(hs, polarization=True, b0=B0_VERT)['rms']*100:>13.1f}%")
print("\n(15 dBi shown; the pattern is the same for the others.)")
print("\nWith B_0 axial the projection varies across the travel -- the horn's roll")
print("can only be set once, at the centre -- and that variation is roughly twice")
print("the 1/r variation the notes were optimising.  It would be the dominant")
print("uniformity term, and it is absent from the notes' metric.  With B_0")
print("vertical and the horns beside the cell it vanishes exactly, and the notes'")
print("|B| metric is then the right one after all.")

# ---------------------------------------------------------------- 7
head("7. How much field is available at a given uniformity")
print("Minimising RMS on its own has a useless answer: aim the beam far enough off")
print("the atoms and every atom sits in the same weak tail, which is uniform and")
print("no use.  So the question is posed the other way round -- the most field")
print("reachable subject to an RMS ceiling -- which is the trade the experiment")
print("actually faces.  Scanned over theta in 15-60 deg and aim in +/-15 cm.")


def scan(gain, R, b0, roll, ceiling, n=401):
    """Most mean coupled field at or under an RMS ceiling."""
    bst = None
    for t in np.arange(WINDOW[0], WINDOW[1] + 1e-9, 0.5):
        for a in np.arange(-0.15, 0.1501, 0.01):
            hs = [Horn(gain, float(t), R=R, aim=float(a), roll_deg=roll)]
            m = metrics(hs, polarization=True, b0=b0, n=n)
            if not np.isfinite(m["rms"]) or m["rms"] > ceiling:
                continue
            if bst is None or m["mean_khz"] > bst[0]:
                bst = (m["mean_khz"], float(t), float(a), m["rms"])
    return bst


PLANS = {}
for b0name, b0, roll in (("B_0 vertical", B0_VERT, 0.0),
                         ("B_0 axial", B0_AXIS, 90.0)):
    print(f"\n  {b0name} (one horn, best position for that orientation),"
          f" standoff 16 cm")
    print(f"  {'ceiling':>9}{'horn':>9}{'theta':>9}{'aim':>8}"
          f"{'RMS':>7}{'mean':>10}{'pi time':>10}")
    for ceil in (0.20, 0.15, 0.10, 0.05):
        for g in (10, 15, 20):
            r = scan(g, R_SIM, b0, roll, ceil)
            if r is None:
                print(f"  {ceil*100:>7.0f}%{g:>6} dBi{'  -- not reachable in the window --':>44}")
                continue
            mean, t, a, rms = r
            PLANS[(b0name, ceil, g)] = (t, a, rms, mean)
            print(f"  {ceil*100:>7.0f}%{g:>6} dBi{t:>7.1f} deg{a*100:>6.1f}cm"
                  f"{rms*100:>6.1f}%{mean:>9.2f}k{1e3/(2*mean):>9.0f}us")

# ---------------------------------------------------------------- 8
head("8. Two horns, left and right -- the only mounting that exists")
print("MECHANICAL CONSTRAINT: the horns go to the left and to the right of the")
print("travel, in the horizontal plane.  Above and below are not available, so")
print(f"the array is at most {MAX_HORNS} horns.  Both available positions are in the")
print("plane perpendicular to a vertical B_0, so both couple fully and uniformly.")
print("\nEach horn at the same power as the note's baseline, at the angle section 7")
print("found for a 15% RMS ceiling.")
print(f"\n  {'configuration':>22}{'theta':>9}{'mean':>9}{'RMS':>7}"
      f"{'pi time':>9}{'vs 11.8k':>10}{'L/W/H, in':>18}{'fits':>9}")
for g in (10, 15, 20):
    key = ("B_0 vertical", 0.15, g)
    if key not in PLANS:
        print(f"  {f'{g} dBi':>22}   cannot meet 15% anywhere in the window")
        continue
    t, a_, _, _ = PLANS[key]
    h = HORNS[g]
    over = [k for k, v, lim in (("L", h["L"], 11.0), ("W", h["W"], 4.0),
                                ("H", h["H"], 3.5)) if v > lim]
    fits = ("no: " + "+".join(over)) if over else "yes"
    size = "{:.2f}/{:.2f}/{:.2f}".format(h["L"], h["W"], h["H"])
    for n in (1, 2):
        hs = placed_ring(n, g, t, ROLLS_AVAILABLE, R=R_SIM, aim=a_)
        m = metrics(hs, polarization=True, b0=B0_VERT)
        where = "one side only" if n == 1 else "left + right"
        print(f"  {f'{n} x {g} dBi, ' + where:>22}{t:>7.1f} deg{m['mean_khz']:>8.2f}k"
              f"{m['rms']*100:>6.1f}%{m['pi_time_us']:>8.0f}us"
              f"{m['mean_khz']/11.80:>9.2f}x{size:>18}{fits:>9}")
print("\nWhat the constraint costs: if above and below were available too, a")
print("four-horn ring would reach")
t, a_, _, _ = PLANS[("B_0 vertical", 0.15, 15)]
m4 = metrics(placed_ring(2, 15, t, ROLLS_AVAILABLE, R=R_SIM, aim=a_)
             + placed_ring(2, 15, t, ROLLS_ABOVE_BELOW, R=R_SIM, aim=a_),
             polarization=True, b0=B0_VERT)
m2 = metrics(placed_ring(2, 15, t, ROLLS_AVAILABLE, R=R_SIM, aim=a_),
             polarization=True, b0=B0_VERT)
print(f"  {m4['mean_khz']:.2f} kHz at {m4['rms']*100:.1f}% instead of "
      f"{m2['mean_khz']:.2f} kHz at {m2['rms']*100:.1f}% -- "
      f"{m4['mean_khz']/m2['mean_khz']:.2f}x the field.")
print("  Not available, so not designed around.  Recorded only so the cost of the")
print("  constraint is on the page.")

# ---------------------------------------------------------------- 9
head("9. Why n horns beat one horn of n times the power")
print("Horns on a common x-station add in amplitude, not in power, so the array")
print("is worth 10 log10(n) dB of amplifier -- and amplifier power at 9.2 GHz is")
print("the expensive axis.")
print(f"{'n horns at P':>14}{'field':>10}{'1 horn at nP':>16}{'array gain':>13}")
for n in (1, 2):
    print(f"{n:>12} x {n:>8.2f}x{math.sqrt(n):>14.2f}x{10*math.log10(n):>10.1f} dB")
print("(Stops at two: only the left and right mountings exist.  Three and four")
print(" would be 4.8 and 6.0 dB, which is what the constraint costs.)")

# ---------------------------------------------------------------- 10
head("10. Headline")
print("Standoff 16 cm, 15% RMS ceiling, B_0 vertical, horns left and right.")
rows = [("1 x 20 dBi, theta = 0 (the notes)", metrics([Horn(20, 0.0, R=R_SIM)]), 20)]
for g in (15, 10):
    key = ("B_0 vertical", 0.15, g)
    if key not in PLANS:
        continue
    t, a_, _, _ = PLANS[key]
    hs = placed_ring(2, g, t, ROLLS_AVAILABLE, R=R_SIM, aim=a_)
    rows.append((f"2 x {g} dBi, left + right at {t:.0f} deg",
                 metrics(hs, polarization=True, b0=B0_VERT), g))
print(f"{'configuration':>38}{'mean':>9}{'RMS':>8}{'pi time':>9}{'fits':>10}")
for name, m, g in rows:
    h = HORNS[g]
    over = [k for k, v, lim in (("L", h["L"], 11.0), ("W", h["W"], 4.0),
                                ("H", h["H"], 3.5)) if v > lim]
    print(f"{name:>38}{m['mean_khz']:>8.2f}k{m['rms']*100:>7.1f}%"
          f"{m['pi_time_us']:>8.0f}us"
          f"{('no: ' + '+'.join(over)) if over else 'yes':>10}")
print("\nTwo 15 dBi horns, one either side of the travel, reach more field than the")
print("single 20 dBi horn with a third less spread, out of parts 5.2 x 2.5 x 1.8 in")
print("against limits of 11 x 4 x 3.5.  Power per horn is in power_budget.py.")
