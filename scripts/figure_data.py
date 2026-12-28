#!/usr/bin/env python3
"""Numbers the visual summary's figures are drawn from, printed so each figure
can be checked against a source rather than trusted.

Nothing here is new physics; it restates geometry_check.py / error_budget.py in
the exact form the figures consume (normalised field curves, Rayleigh bars,
footprint rectangles). Run it if a figure looks wrong.

The first blocks predate the restructure: the near-field and envelope figures
were cut from the summary, but the numbers are still cited from
docs/horn-geometry.md, so they are kept here rather than deleted. The blocks
labelled "Fig 2" onwards match the figures the summary now carries. Figures 3-5
-- the array geometry, the error budget and the composite pulse -- are computed
in horn-array/scripts/side_view.py and scripts/composite_pulse.py; this file
restates their headline numbers so a figure can be checked without re-running
them.
"""
import math

C, F = 2.99792458e8, 9.192631770e9
LAM = C / F
IN = 0.0254
TRAVEL = 0.11

print(f"lambda = {LAM*100:.3f} cm   travel = {TRAVEL*100:.0f} cm\n")

print("Standoff scan -- normalised field along the travel, Omega ~ 1/(R + x)")
print(f"{'standoff':>10}{'near edge':>12}{'far edge':>11}{'RMS':>8}")
for R in (0.16, 10.1 * IN):
    n = 20001
    xs = [-TRAVEL/2 + TRAVEL*i/(n-1) for i in range(n)]
    om = [1/(R+x) for x in xs]
    mean = sum(om)/n
    rms = math.sqrt(sum((o-mean)**2 for o in om)/n)/mean
    print(f"{R*100:>8.2f}cm{om[0]/mean:>11.3f}x{om[-1]/mean:>10.3f}x{rms*100:>7.1f}%")

print("\nNear field -- Rayleigh distance 2D^2/lambda vs the two standoffs")
for name, g, w, h in (("PE9856B/SF-10", 10, 1.6, 1.3),
                      ("PEWAN090-15ELSF", 15, 2.5, 1.8),
                      ("PEWAN090-20ELSF", 20, 4.4, 3.3)):
    d = math.hypot(w*IN, h*IN)
    print(f"  {g:>2} dBi  D={d*100:>5.1f}cm  2D^2/l={2*d*d/LAM*100:>6.0f}cm"
          f"  reactive={0.62*math.sqrt(d**3/LAM)*100:>5.1f}cm")

print("\nEnvelope -- plan footprint (L x W, in) against the L<11 / W<4 limits")
for name, g, l, w, h in (("PE9856B/SF-10", 10, 2.5, 1.6, 1.3),
                         ("PEWAN090-15ELSF", 15, 5.2, 2.5, 1.8),
                         ("PEWAN090-20ELSF", 20, 11.25, 4.4, 3.3)):
    bad = [n for n, v, lim in (("L", l, 11.0), ("W", w, 4.0), ("H", h, 3.5)) if v > lim]
    print(f"  {g:>2} dBi  {l:>5.2f} x {w:>4.2f} x {h:>4.2f}   "
          f"{'PASS' if not bad else 'exceeds ' + '+'.join(bad)}")
print("  (the 10 dBi entry is the standard WR-90 10 dBi mouth: the note gives")
print("   only 'roughly 2-3 in length')")

print("\nError budget as first drafted -- rotation-angle error on a pi pulse (rad)")
for lbl, v in (("Rabi RMS 20.9%", 0.209*math.pi), ("Rabi RMS 12.6%", 0.126*math.pi),
               ("phase noise B", 0.0259), ("phase noise A", 0.0050)):
    print(f"  {lbl:<18}{v:>7.4f}")

# --- figures as of the 2026-12-26 restructure ------------------------------

print("\nWhere the 20.9% comes from -- backs the prose section of that name.")
print("(This was figure 2 until 2026-12-26; it read as confusing twice, so it is")
print(" now four sentences of prose in a collapsible section instead.)")
R = 0.16
n = 200001
xs = [-TRAVEL / 2 + TRAVEL * i / (n - 1) for i in range(n)]
om = [1 / (R + x) for x in xs]
mean = sum(om) / n
rms = math.sqrt(sum((o - mean) ** 2 for o in om) / n) / mean
print(f"  standoff {R*100:.0f} cm: near edge {(R-TRAVEL/2)*100:.1f} cm, "
      f"far edge {(R+TRAVEL/2)*100:.1f} cm, ratio {om[0]/om[-1]:.2f}x")
print(f"  RMS of Omega about its mean: {rms*100:.1f}%   (the notes' 20.9%)")
print(f"  {'atom':>10}{'Omega/mean':>13}{'rotation':>11}{'flips':>9}")
for name, v in (("far end", om[-1] / mean), ("middle", (1 / R) / mean),
                ("near end", om[0] / mean)):
    print(f"  {name:>10}{v:>12.3f}x{v:>10.2f}pi"
          f"{math.sin(v * math.pi / 2) ** 2 * 100:>8.1f}%")
print("  A pulse timed for the mean leaves the ends short and long by these")
print("  factors; the flip probability of a rotation by angle T is sin^2(T/2).")

print("\nFig 2 -- the three options, each as a pi-rotation angle error")
print("  Bars are the error at the WORST atom, not the RMS, so that the three")
print("  are comparable with the composite-pulse rows below.")
print(f"  {'option':>46}{'spread':>9}{'rad':>9}")
for lbl, spread, rad in (
        ("A  1 x 20 dBi down the travel axis (the notes)", 0.209, 0.657),
        ("B  2 x 15 dBi above, fired one at a time", 0.079, 0.593),
        ("C  the same two, SCROFULOUS composite pulse", 0.079, 0.150)):
    print(f"  {lbl:>46}{spread*100:>8.1f}%{rad:>9.3f}")
print(f"  {'phase noise, Method A (all three options)':>46}{'':>9}{0.0050:>9.4f}")
print(f"  {'phase noise, Method B, for comparison':>46}{'':>9}{0.0259:>9.4f}")
print(f"  {'B_0 detuning, 100 mG of coil drift at 5 G':>46}{'':>9}{0.1309:>9.4f}")
print("  A and B are eps*pi at the worst atom (eps = -0.209 and -0.189); C is")
print("  2*arcsin(sqrt(gate infidelity)) from the simulation, which returns")
print("  exactly eps*pi for a bare pulse, so the three are on one scale.")
print("  Polarization is NOT a bar: every horn and every atom lies in the")
print("  side-view plane and B_0 is perpendicular to it, so rolling each horn")
print("  puts B_mw exactly along B_0 at every atom -- projection 1.0000, no")
print("  position dependence, no budget term.  It is a mounting instruction.")
print("  Spreads: horn-array/outputs/side-view.txt, section 3.")
print("  Composite-pulse rows: outputs/composite-pulse.txt, sections 3 and 4.")
print("  Phase noise: error_budget.py in this project.")

print("\nFig 3 -- the side view: two horns above the travel, (12, 8) cm")
print(f"  {'configuration':>44}{'mean':>10}{'RMS':>8}{'pi time':>10}")
for name, mean_khz, r in (
        ("A  1 x 20 dBi down the axis, 16 cm", 11.80, 0.209),
        ("   1 x 15 dBi, one upper corner only", 6.54, 0.143),
        ("B  2 x 15 dBi, both corners, SEQUENTIAL", 6.54, 0.079),
        ("   the same pair driven COHERENTLY", 8.24, 0.483),
        ("   2 x 20 dBi, both corners, sequential", 9.71, 0.251)):
    print(f"  {name:>44}{mean_khz:>9.2f}k{r*100:>7.1f}%"
          f"{1e3/(2*mean_khz):>9.0f}us")
print("  The coherent row is why the pair cannot share a source: two horns")
print("  separated ALONG the travel are never equidistant from an atom, so the")
print("  path difference sweeps 4.6 wavelengths across it and the sum fringes.")
print("  Sequential firing has no cross term and the rotation angles add, so")
print("  the rate is the arithmetic mean of the two single-horn rates -- which")
print("  is flat to first order where a quadrature sum is not.  Note the mean")
print("  field is unchanged by pairing: sequencing buys uniformity, not field,")
print("  and costs no extra power because only one horn is on at a time.")
print("  Geometry and the height scan: horn-array/outputs/side-view.txt.")
print("  Power per horn: horn-array/outputs/power-budget.txt.")
