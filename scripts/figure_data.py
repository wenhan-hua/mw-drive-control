#!/usr/bin/env python3
"""Numbers the visual summary's figures are drawn from, printed so each figure
can be checked against a source rather than trusted.

Nothing here is new physics; it restates geometry_check.py / error_budget.py in
the exact form the figures consume (normalised field curves, Rayleigh bars,
footprint rectangles). Run it if a figure looks wrong.
"""
import math

C, F = 2.99792458e8, 9.192631770e9
LAM = C / F
IN = 0.0254
TRAVEL = 0.11

print(f"lambda = {LAM*100:.3f} cm   travel = {TRAVEL*100:.0f} cm\n")

print("Fig D -- normalised field along the travel, Omega ~ 1/(R + x)")
print(f"{'standoff':>10}{'near edge':>12}{'far edge':>11}{'RMS':>8}")
for R in (0.16, 10.1 * IN):
    n = 20001
    xs = [-TRAVEL/2 + TRAVEL*i/(n-1) for i in range(n)]
    om = [1/(R+x) for x in xs]
    mean = sum(om)/n
    rms = math.sqrt(sum((o-mean)**2 for o in om)/n)/mean
    print(f"{R*100:>8.2f}cm{om[0]/mean:>11.3f}x{om[-1]/mean:>10.3f}x{rms*100:>7.1f}%")

print("\nFig C -- Rayleigh distance 2D^2/lambda (bars) vs the two standoffs")
for name, g, w, h in (("PE9856B/SF-10", 10, 1.6, 1.3),
                      ("PEWAN090-15ELSF", 15, 2.5, 1.8),
                      ("PEWAN090-20ELSF", 20, 4.4, 3.3)):
    d = math.hypot(w*IN, h*IN)
    print(f"  {g:>2} dBi  D={d*100:>5.1f}cm  2D^2/l={2*d*d/LAM*100:>6.0f}cm"
          f"  reactive={0.62*math.sqrt(d**3/LAM)*100:>5.1f}cm")

print("\nFig B -- plan footprint (L x W, in) against the L<11 / W<4 envelope")
for name, g, l, w, h in (("PE9856B/SF-10", 10, 2.5, 1.6, 1.3),
                         ("PEWAN090-15ELSF", 15, 5.2, 2.5, 1.8),
                         ("PEWAN090-20ELSF", 20, 11.25, 4.4, 3.3)):
    bad = [n for n, v, lim in (("L", l, 11.0), ("W", w, 4.0), ("H", h, 3.5)) if v > lim]
    print(f"  {g:>2} dBi  {l:>5.2f} x {w:>4.2f} x {h:>4.2f}   "
          f"{'PASS' if not bad else 'exceeds ' + '+'.join(bad)}")
print("  (the 10 dBi entry is the standard WR-90 10 dBi mouth: the note gives")
print("   only 'roughly 2-3 in length')")

print("\nFig E -- error budget, rotation-angle error on a pi pulse (rad)")
for lbl, v in (("Rabi RMS 20.9%", 0.209*math.pi), ("Rabi RMS 12.6%", 0.126*math.pi),
               ("phase noise B", 0.0259), ("phase noise A", 0.0050)):
    print(f"  {lbl:<18}{v:>7.4f}")
