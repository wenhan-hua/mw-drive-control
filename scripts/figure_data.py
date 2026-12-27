#!/usr/bin/env python3
"""Numbers the visual summary's figures are drawn from, printed so each figure
can be checked against a source rather than trusted.

Nothing here is new physics; it restates geometry_check.py / error_budget.py in
the exact form the figures consume (normalised field curves, Rayleigh bars,
footprint rectangles). Run it if a figure looks wrong.

The first four blocks predate the 2026-12-26 restructure: the near-field and
envelope figures were cut from the summary, but the numbers are still cited from
docs/horn-geometry.md, so they are kept here rather than deleted. The blocks
labelled "Fig 2" onwards match the figures the summary now carries.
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

print("\nFig 2 -- what the 20.9% means: rotation angle and flip probability")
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

print("\nFig 3 -- error budget, every term as a pi-rotation angle error")
print(f"  {'term':>46}{'RMS':>8}{'rad':>9}")
for lbl, eps in (("polarization projection, B_0 axial, 15 dBi at 30 deg", 0.291),
                 ("field spread, 1 x 20 dBi at 16 cm (the notes)", 0.209),
                 ("field spread, 2 x 15 dBi array at 18 deg", 0.148),
                 ("field spread, 1 x 20 dBi at 10.1 in", 0.126)):
    print(f"  {lbl:>46}{eps*100:>7.1f}%{eps*math.pi:>9.3f}")
for lbl, rad in (("phase noise, Method B (SG386 + doubler)", 0.0259),
                 ("phase noise, Method A (LMX2594 direct)", 0.0050)):
    print(f"  {lbl:>46}{'':>8}{rad:>9.4f}")
print("  The polarization and array rows come from the sibling project")
print("  mw-horn-array (scripts/sweep.py, sections 6 and 8); the phase-noise")
print("  rows from error_budget.py in this one.")

print("\nFig 4 -- one 20 dBi horn against a ring of two 15 dBi horns, 16 cm")
print(f"  {'configuration':>34}{'mean':>10}{'RMS':>8}{'pi time':>10}{'fits':>9}")
for name, mean_khz, r, fits in (
        ("1 x 20 dBi, theta = 0", 11.80, 0.209, "no: L+W"),
        ("2 x 15 dBi, either side at 18 deg", 12.61, 0.148, "yes")):
    print(f"  {name:>34}{mean_khz:>9.2f}k{r*100:>7.1f}%"
          f"{1e3/(2*mean_khz):>9.0f}us{fits:>9}")
print("  Ring of n horns on one x-station: field x n, i.e. 10 log10(n) dB of")
print("  amplifier saved -- 3.0 dB for two, 6.0 dB for four.")
