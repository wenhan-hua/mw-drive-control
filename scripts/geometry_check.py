#!/usr/bin/env python3
"""Sanity checks on the MW-horn placement numbers in the 06.26.26 EM-simulation note.

Two things the note does not state, both of which bear on its conclusion:

  1. Where the far field starts for each candidate horn. The note's model is
     S = P_acc G P_ang(theta) / (4 pi r^2), i.e. a far-field point-source
     pattern. That model is only valid beyond the Rayleigh distance 2D^2/lambda.
  2. How the headline Rabi frequencies move when the horn-to-array distance
     changes from the 16 cm assumed in the simulation tables to the ~10.1 in
     implied by the 07/02/26 "visual intuition" section.

Everything here is analytic; it reproduces no simulation. Aperture sizes are the
W x H values quoted in the note's own candidate table (see docs/horn-geometry.md),
except the 10 dBi entry, which the note gives only as "roughly 2-3 in length" ---
the aperture there is the standard WR-90 10 dBi gain-horn mouth and is flagged.
"""

import math

C = 2.99792458e8
F_CLOCK = 9.192631770e9          # Cs ground-state hyperfine splitting, Hz
LAMBDA = C / F_CLOCK
IN = 0.0254

# name, gain dBi, aperture W (in), aperture H (in), aperture is an assumption?
HORNS = [
    ("PE9856B/SF-10",   10, 1.6, 1.3, True),
    ("PEWAN090-15ELSF", 15, 2.5, 1.8, False),
    ("PEWAN090-20ELSF", 20, 4.4, 3.3, False),
]

# Mean Rabi from the note's along-cell table, all computed at r = 16 cm.
MEAN_RABI_AT_16CM = {10: 3.72e3, 15: 6.62e3, 20: 11.8e3}

R_SIM = 0.16                      # m, the note's simulation assumption
R_VIS = 10.1 * IN                 # m, the 07/02/26 shim-coil-limited distance

print(f"Cs clock frequency      {F_CLOCK/1e9:.9f} GHz")
print(f"wavelength              {LAMBDA*100:.3f} cm")
print(f"simulation distance     {R_SIM*100:.1f} cm")
print(f"visual-intuition dist.  {R_VIS*100:.2f} cm  ({R_VIS/IN:.1f} in)")
print()

print("Far-field onset per horn (aperture D, Rayleigh distance 2 D^2 / lambda)")
print(f"{'horn':<18}{'G':>4}{'aperture':>14}{'D_diag':>9}"
      f"{'2D^2/l':>10}{'at 16cm':>10}{'at 10.1in':>11}")
print("-" * 76)
for name, g, w_in, h_in, assumed in HORNS:
    w, h = w_in * IN, h_in * IN
    d = math.hypot(w, h)
    r_ff = 2 * d * d / LAMBDA
    f16 = "far" if R_SIM >= r_ff else "NEAR"
    fvi = "far" if R_VIS >= r_ff else "NEAR"
    flag = " *" if assumed else ""
    print(f"{name:<18}{g:>3}{'':>1}{w_in:>5.1f}x{h_in:<4.1f}in"
          f"{d*100:>8.1f}cm{r_ff*100:>9.0f}cm{f16:>10}{fvi:>11}{flag}")
print("-" * 76)
print("* aperture assumed: the note gives only an overall length for the 10 dBi horn.")
print("NEAR = the array sits inside the Rayleigh distance, where the 1/r^2")
print("far-field pattern the simulation uses is not yet valid.")
print()

print("Reactive-near-field boundary 0.62 sqrt(D^3 / lambda) (model fails outright inside)")
for name, g, w_in, h_in, _ in HORNS:
    d = math.hypot(w_in * IN, h_in * IN)
    print(f"  {name:<18}{0.62*math.sqrt(d**3/LAMBDA)*100:>7.1f} cm")
print()

print("Mean Rabi rescaled from 16 cm to 10.1 in, assuming the note's own")
print("far-field scaling Omega ~ B ~ sqrt(S) ~ 1/r (optimistic here: see above)")
print(f"{'horn':<18}{'at 16 cm':>12}{'at 10.1 in':>13}{'ratio':>8}")
print("-" * 51)
scale = R_SIM / R_VIS
for name, g, *_ in HORNS:
    om = MEAN_RABI_AT_16CM[g]
    print(f"{name:<18}{om/1e3:>9.2f} kHz{om*scale/1e3:>10.2f} kHz{scale:>8.3f}")
print("-" * 51)
print(f"Pulse time for a pi rotation, 20 dBi at 10.1 in: "
      f"{1/(2*MEAN_RABI_AT_16CM[20]*scale)*1e6:.1f} us")
print()
print("Envelope check against the note's constraints (L<11, W<4, H<3.5 in)")
for name, g, l_in, w_in, h_in in [
    ("PE1WAN090-20SF",   20, 12.74, 4.724, 4.724),
    ("PE9856B-20",       20, 10.06, 4.94,  3.74),
    ("PEWAN090-20ELSF",  20, 11.25, 4.4,   3.3),
    ("PEWAN090-15ELSF",  15, 5.2,   2.5,   1.8),
]:
    bad = [n for n, v, lim in (("L", l_in, 11.0), ("W", w_in, 4.0), ("H", h_in, 3.5))
           if v > lim]
    verdict = "PASS" if not bad else "exceeds " + ", ".join(bad)
    print(f"  {name:<18}{g:>3} dBi  L{l_in:>6.2f} W{w_in:>6.3f} H{h_in:>6.3f}  {verdict}")

print()
print("Is the gain-independent 20.9% RMS just the 1/r range effect?")
print("At 0 deg tilt every point of the travel is near the beam axis, so")
print("P_ang ~ 1 and the only variation left is geometric: Omega ~ 1/r with")
print("r = R +- 5.5 cm. That has no gain in it at all.")
for r0 in (R_SIM, R_VIS):
    n = 20001
    xs = [(-0.055 + 0.11 * i / (n - 1)) for i in range(n)]
    om = [1.0 / (r0 + x) for x in xs]
    mean = sum(om) / n
    rms = math.sqrt(sum((o - mean) ** 2 for o in om) / n) / mean
    print(f"  R = {r0*100:5.2f} cm  ->  RMS(Omega)/mean = {rms*100:4.1f}%"
          f"   (span {min(om)/max(om):.2f}x edge to edge)")
print("The note's simulated 20.9% at 16 cm is this number, which is why it is")
print("identical for 10, 15 and 20 dBi. It is a property of the standoff")
print("distance, not of the horn.")
