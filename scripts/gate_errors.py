#!/usr/bin/env python3
"""Put every gate-error channel on one scale, before and after I/Q control.

The notes rank the drive options on phase noise. This script asks the question
that ranking presupposes: how big is the phase error compared with the Rabi
intensity error, and does that ordering survive once I/Q modulation is used to
correct the intensity error?

Three channels reach the gate:

  intensity   the microwave field is not the same at every atom along the
              11 cm travel, so the rotation angle is not the same.  This is a
              *systematic* error, fixed per atom, which is why composite
              pulses can cancel it.
  phase       the synthesizer's own phase noise, integrated over the band the
              gate is sensitive to.
  detuning    the drive is off resonance because B_0 drifts.  On the Cs clock
              transition this enters only at second order in B.

Each is converted to the same unit: the equivalent rotation-angle error on a
pi pulse, defined so that all three can be read off one axis.  For an
amplitude error eps that definition returns exactly eps*pi, which is the
number the rest of this project already uses.

Convention
----------
For a pi pulse the flip probability is P, so the infidelity is 1 - P.  The
equivalent angle is the rotation error that would produce the same infidelity:

    theta_eq = 2 * arcsin(sqrt(1 - P))

  amplitude eps:  1 - P = sin^2(eps*pi/2)  ->  theta_eq = eps*pi   (exact)
  detuning x = delta/Omega: 1 - P ~ x^2    ->  theta_eq ~ 2x
"""

import math

# ---------------------------------------------------------------- constants
F_CLOCK = 9.192631770e9     # Hz, Cs |F=3,m=0> <-> |F=4,m=0>
ZEEMAN2 = 427.45            # Hz/G^2, second-order shift of the clock transition

# Option B, the recommended arrangement: two 15 dBi horns, left and right, 18 deg.
RABI_HZ = 12.61e3           # horn-array/outputs/sweep.txt
EPS_B = 0.148               # field spread across the travel, RMS
EPS_A = 0.209               # the notes' single 20 dBi horn on the cell axis
T_PI = 1.0 / (2 * RABI_HZ)  # s

# Synthesizer phase noise, from error_budget.py: L(f) filled flat from 1 kHz to
# 1 MHz, both sidebands.  Deliberately an overestimate.
PHI_A = 0.00502             # rad, Method A, LMX2594 direct, -109 dBc/Hz
PHI_B = 0.02590             # rad, Method B, SG386 + doubler, -94.7 dBc/Hz

# B_0 assumption.  Neither note states the bias field or its stability, so this
# is a placeholder at a value typical of a shim-coil bias with ordinary mains
# pickup.  The scaling is printed below so any other pair can be read off.
B0_G = 1.0                  # G
DB_G = 1e-3                 # G, drift / ripple

# Composite pulses.  SCROFULOUS (Cummins, Llewellyn & Jones, PRA 67, 042308)
# cancels amplitude error to first order, leaving O(eps^2), out of three
# segments.  CORPSE does the same for off-resonance error.
N_SEG = 3
LENGTH_COST = (3, 5)        # x, the range quoted for composite sequences


def infid_from_angle(theta):
    return math.sin(theta / 2) ** 2


def angle_from_infid(infid):
    return 2 * math.asin(math.sqrt(min(infid, 1.0)))


def rule(n=74):
    print("-" * n)


# ------------------------------------------------------------------ channels
print("Gate error channels on one scale")
print(f"Option B: Omega/2pi = {RABI_HZ/1e3:.2f} kHz, pi time = {T_PI*1e6:.1f} us,")
print(f"field spread across the 11 cm travel = {EPS_B*100:.1f}% RMS")
print()

# --- 1. intensity ---------------------------------------------------------
print("1. Rabi intensity error -- the field is not the same at every atom")
print(f"{'':<34}{'eps':>8}{'angle err':>13}{'infidelity':>13}")
rule()
for tag, eps in (("A  1 x 20 dBi, on the cell axis", EPS_A),
                 ("B  2 x 15 dBi, left + right", EPS_B)):
    th = eps * math.pi
    print(f"{tag:<34}{eps:>8.3f}{th:>9.4f} rad{infid_from_angle(th):>13.2e}")
rule()
# first order cancelled -> residual scales as eps^2
res_a, res_b = EPS_A ** 2 * math.pi, EPS_B ** 2 * math.pi
print("after SCROFULOUS (first order in eps cancelled, residual ~ eps^2 * pi)")
print(f"{'A, corrected':<34}{'':>8}{res_a:>9.4f} rad{infid_from_angle(res_a):>13.2e}")
print(f"{'B, corrected':<34}{'':>8}{res_b:>9.4f} rad{infid_from_angle(res_b):>13.2e}")
print(f"  suppression on B: {EPS_B*math.pi/res_b:.1f}x, "
      f"at {LENGTH_COST[0]}-{LENGTH_COST[1]}x the pulse length "
      f"({T_PI*1e6*LENGTH_COST[0]:.0f}-{T_PI*1e6*LENGTH_COST[1]:.0f} us)")
print()

# --- 2. phase -------------------------------------------------------------
print("2. Drive phase error -- synthesizer phase noise")
print("A static phase offset on a pi pulse driven from a pole costs NO")
print("population error: a pi rotation about any equatorial axis still takes")
print("|0> to |1>.  It appears in the phase of the output state, so it only")
print("becomes a population error where relative phases matter -- which is")
print("exactly what a composite sequence relies on.")
print()
print(f"{'':<34}{'phi_rms':>8}{'bare pi':>13}{'in a 3-segment':>16}")
rule()
for tag, phi in (("Method A  LMX2594 direct", PHI_A),
                 ("Method B  SG386 + doubler", PHI_B)):
    seq = math.sqrt(N_SEG) * phi      # independent per segment, added in quadrature
    print(f"{tag:<34}{phi:>8.4f}{'~0 (axis only)':>13}{seq:>12.4f} rad")
rule()
print("  assumes the noise is correlated inside a segment and independent")
print("  between them: the band that dominates the integral is flat out to")
print(f"  1 MHz, period 1 us against a {T_PI*1e6/N_SEG:.0f} us segment.")
print()

# --- 3. detuning ----------------------------------------------------------
print("3. Detuning error -- B_0 drift, through the second-order Zeeman shift")
dnu = 2 * ZEEMAN2 * B0_G * DB_G
x = dnu / RABI_HZ
th = 2 * x
print(f"  clock shift                      {ZEEMAN2:.2f} Hz/G^2 (second order)")
print(f"  d(nu)/dB at B_0 = {B0_G:.1f} G          {2*ZEEMAN2*B0_G:.1f} Hz/G")
print(f"  drift {DB_G*1e3:.0f} mG                        {dnu:.3f} Hz detuning")
print(f"  delta / Omega                    {x:.2e}")
print(f"  equivalent angle error           {th:.2e} rad")
print(f"  infidelity                       {x**2:.2e}")
print()
print("  This is the finding, not a rounding error: the clock transition is")
print("  first-order field insensitive, so B_0 stability does not enter the")
print("  gate budget at any plausible drift.  Scaling is linear in B_0 and in")
print("  the drift, so even 10 mG at 3 G is")
dnu2 = 2 * ZEEMAN2 * 3.0 * 10e-3
print(f"  {dnu2:.1f} Hz -> {2*dnu2/RABI_HZ:.2e} rad, still far below the intensity term.")
print()

# --- 4. the conditional term ---------------------------------------------
print("4. Polarization projection -- a coil question, not a control one")
print("  The clock transition is driven by the component of B_mw along B_0.")
print("  With B_0 vertical and the horns beside the cell, k stays perpendicular")
print("  to B_0 and the projection is exactly 1 at every atom: it contributes")
print("  nothing.  With B_0 along the transport it is sin(theta), and across")
print("  the travel it varies by 29.1% RMS:")
proj = 0.291 * math.pi
print(f"  equivalent angle error           {proj:.4f} rad   <- larger than every")
print("                                              other term combined")
print("  No composite sequence removes this; it is set by where the coils put")
print("  B_0.  That is why the coil configuration is a gate question.")
print()

# ------------------------------------------------------------------ summary
print("=" * 74)
print("The budget, before and after amplitude-correcting composite pulses")
print(f"{'channel':<32}{'bare pi pulse':>18}{'with composite':>18}")
rule()
ROWS = [
    ("Rabi intensity (option B)", EPS_B * math.pi, res_b),
    ("Rabi intensity (option A)", EPS_A * math.pi, res_a),
    ("Drive phase, Method A", PHI_A, math.sqrt(N_SEG) * PHI_A),
    ("Drive phase, Method B", PHI_B, math.sqrt(N_SEG) * PHI_B),
    ("B_0 detuning, 1 mG at 1 G", th, th ** 2),
]
for tag, bare, corr in ROWS:
    print(f"{tag:<32}{bare:>14.5f} rad{corr:>14.5f} rad")
rule()
print(f"{'Polarization, if B_0 is axial':<32}{proj:>14.5f} rad{proj:>14.5f} rad")
rule()

thr = angle_from_infid(1e-3)
print()
print(f"A rotation error of {thr:.4f} rad costs 1e-3 in fidelity, so that is the")
print("line worth drawing.  Against it:")
for tag, bare, corr in ROWS[:1] + ROWS[2:3]:
    print(f"  {tag:<30} bare {bare/thr:>7.1f}x the line   "
          f"corrected {corr/thr:>7.2f}x")
print()
print("Reading")
print("  * The intensity error is 93x the phase error on a bare pulse and 8x")
print("    it even after correction.  The gate is amplitude-limited in every")
print("    regime, so phase noise never becomes the discriminator -- which")
print("    means the notes rank the two drive options on the one axis that")
print("    does not decide between them.")
print("  * Dynamical decoupling targets the detuning channel, and that channel")
print("    is already 3000x below the intensity term because the clock")
print("    transition is field insensitive.  DD on the magnetic term buys")
print("    nothing here.  What I/Q buys is amplitude correction, which is a")
print("    different family of sequence, and it is paid for in pulse length.")
print("  * The one dephasing term that could justify DD is not magnetic: it is")
print("    whatever the transport itself does to the qubit -- trap light shift")
print("    along the travel, motional heating, the ramp.  No note quantifies")
print("    it, and nothing here can: it has to be measured.")
print("  * Time-optimal modulation matters for exactly one reason: the")
print(f"    correction costs {LENGTH_COST[0]}-{LENGTH_COST[1]}x in pulse length "
      f"({T_PI*1e6*LENGTH_COST[0]:.0f}-{T_PI*1e6*LENGTH_COST[1]:.0f} us against a "
      f"{T_PI*1e6:.0f} us")
print("    bare pulse), and that length has to fit inside the transport and")
print("    the coherence time.  Shaping the pulse is how the suppression is")
print("    kept while the length is not.")
