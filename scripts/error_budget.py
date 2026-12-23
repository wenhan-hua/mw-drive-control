#!/usr/bin/env python3
"""Put the two drive options' phase noise on the same scale as the field
non-uniformity, so the error budget can be ranked.

The notes compare Method A (LMX2594 direct at 9.2 GHz) and Method B (SG386 at
4.6 GHz + external doubler) on phase noise alone. This asks whether phase noise
is the binding constraint at all, by converting both to an RMS phase error and
comparing with the rotation-angle error implied by the 20.9% / 12.6% RMS Rabi
variation across the 11 cm travel.

The phase-noise integral assumes L(f) flat at its quoted value from 1 kHz to
1 MHz. That is deliberately crude and conservative: a real PLL L(f) rises below
the loop bandwidth and falls above it, so a flat fill of the band overestimates
the variance. If the conclusion survives the overestimate it survives.
"""

import math

F_LO = 9.192631770e9
F_LOW, F_HIGH = 1e3, 1e6          # integration band, Hz

# Method A: LMX2594 closed loop at 9.0 GHz (TI datasheet p.14)
#   -108.9 dBc/Hz @ 10 kHz, -111.4 @ 100 kHz, -123.1 @ 1 MHz
# Nearly flat across 10-100 kHz, so ~-109 dBc/Hz is the right 20 kHz figure.
# Method B: SG386, -114 dBc/Hz @ 20 kHz at 1 GHz, 6 dB/octave to other carriers.
METHOD_B_AT_1GHZ = -114.0

print("Method B phase noise scaled to 9.2 GHz (SG386 + external doubler)")
pen_carrier = 20 * math.log10(4.596 / 1.0)
pen_doubler = 20 * math.log10(2.0)
mb = METHOD_B_AT_1GHZ + pen_carrier + pen_doubler
print(f"  SG386 at 1 GHz, 20 kHz offset        {METHOD_B_AT_1GHZ:>8.1f} dBc/Hz")
print(f"  scale 1 -> 4.596 GHz  (6 dB/octave)  {pen_carrier:>+8.1f} dB")
print(f"  external doubler 4.596 -> 9.192 GHz  {pen_doubler:>+8.1f} dB")
print(f"  estimate near 9.2 GHz                {mb:>8.1f} dBc/Hz")
print()

OPTIONS = [("Method A  LMX2594 direct", -109.0), ("Method B  SG386 + doubler", mb)]

print(f"RMS phase error, L(f) filled flat from {F_LOW/1e3:.0f} kHz to {F_HIGH/1e6:.0f} MHz")
print(f"{'option':<28}{'L(f)':>12}{'phi_rms':>12}{'phi_rms':>11}")
print("-" * 63)
phis = {}
for name, l_dbc in OPTIONS:
    var = 2 * 10 ** (l_dbc / 10) * (F_HIGH - F_LOW)     # rad^2, both sidebands
    phi = math.sqrt(var)
    phis[name] = phi
    print(f"{name:<28}{l_dbc:>8.1f} dBc{phi:>11.4f} rad{math.degrees(phi):>9.2f} deg")
print("-" * 63)
print(f"ratio B/A in phase error: {phis[OPTIONS[1][0]]/phis[OPTIONS[0][0]]:.1f}x")
print()

print("The same error budget, as a pi-rotation angle error")
print("A fractional Rabi error eps gives a rotation error eps * pi on a pi pulse.")
print(f"{'source':<40}{'angle error':>13}{'vs Method A':>13}")
print("-" * 66)
rows = [("Rabi RMS 20.9% (20 dBi, 16 cm standoff)", 0.209 * math.pi),
        ("Rabi RMS 12.6% (0 deg tilt at 10.1 in)", 0.126 * math.pi)]
for name, phi in OPTIONS:
    rows.append((f"phase noise, {name.split()[1]}", phis[name]))
base = phis[OPTIONS[0][0]]
for name, v in rows:
    print(f"{name:<40}{v:>9.4f} rad{v/base:>12.1f}x")
print("-" * 66)
print()
print("Reading: the field non-uniformity is the dominant term by 1-2 orders of")
print("magnitude in either option, and Method B's 14 dB phase-noise penalty")
print("stays far below it. Phase noise does not separate the two options;")
print("frequency coverage, cost and lead time do.")
print()

print("Frequency coincidence check")
print(f"  Cs clock / qubit transition      {F_LO/1e9:.9f} GHz")
print(f"  Qubig repump EOM drive (note)    ~9.2 GHz  -- the repump sideband IS")
print( "                                   the ground-state splitting, i.e. the")
print( "                                   same frequency as the qubit drive.")
