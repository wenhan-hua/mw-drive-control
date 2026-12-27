#!/usr/bin/env python3
"""How much power each horn needs, worked from the Rabi frequency backwards.

Neither source note states the accepted power, which is the gap the whole review
turns on.  This closes it from first principles, so the amplifier can be chosen.
Every assumption is printed with the number it produces -- none of this comes
from the notes, so treat it as an estimate to be checked, not as a measurement.

The chain, in the direction it is actually used:

    target pi time  ->  required Omega  ->  required B field  ->  required flux
                    ->  accepted power per horn  ->  amplifier, after losses

Coupling
--------
The clock transition |3,0> <-> |4,0> is magnetic dipole.  Driving it with the
field component along B_0 gives

    Omega / 2pi = (1/2) * (mu_B / h) * g * B_peak

with (mu_B/h) * g = 13.996 GHz/T for g_S = 2, i.e. 6.998 kHz/uT once the factor
of two from the matrix element <4,0|S_z|3,0> = 1/2 is taken out separately.
Both factors of a half are kept explicit below.

Far field
---------
    S = P_acc * G * P_ang / (4 pi r^2)        flux at the atoms
    B_rms = sqrt(mu_0 S / c)                  magnetic field of that flux
    B_peak = sqrt(2) B_rms

which inverts to the accepted power.  This is the same far-field relation the
source note's simulation uses, and it is being applied inside the near field for
the same reason: so the comparison is like-for-like.  It is optimistic.

Array
-----
n horns on one x-station add in amplitude, so each one only has to supply
B_peak / n, i.e. a flux of S / n^2 and a power of P_acc / n^2.  Two horns
therefore need a quarter of the power each, which is the whole argument for the
array restated in watts.
"""
import math

MU_B_OVER_H = 13.996e9          # Hz/T, g_S = 2
MU_0 = 4e-7 * math.pi
C = 2.99792458e8

# losses between the amplifier output and the horn aperture, dB
LOSSES = [
    ("coax, 2 m of LMR-240 at 9.2 GHz", 1.6),
    ("connectors and adapters, 4 at 0.15 dB", 0.6),
    ("SMA to WR-90 transition", 0.5),
    ("isolator", 0.5),
    ("directional coupler, through path", 0.3),
    ("mismatch, VSWR 1.5 at the horn", 0.2),
]


def b_peak_for(rabi_hz):
    """Peak B along B_0 needed for a given Omega/2pi, in tesla."""
    return rabi_hz / (0.5 * MU_B_OVER_H)


def power_for(rabi_hz, gain_dbi, r_m, n_horns=1, p_ang=1.0, projection=1.0):
    """Accepted power per horn, in watts."""
    b_pk = b_peak_for(rabi_hz) / projection
    b_rms = b_pk / math.sqrt(2) / n_horns
    s = C * b_rms ** 2 / MU_0
    return s * 4 * math.pi * r_m ** 2 / (10 ** (gain_dbi / 10.0) * p_ang)


RULE = "-" * 72
print("Power budget for the transverse MW gate -- estimated, not from the notes")
print(RULE)
print(f"coupling               {0.5 * MU_B_OVER_H / 1e9:.3f} GHz/T"
      f"  =  {0.5 * MU_B_OVER_H * 1e-6 / 1e3:.3f} kHz/uT")
print(f"so for 10 kHz          B_peak = {b_peak_for(10e3) * 1e6:.2f} uT")

print(f"\n1. What field the gate needs")
print(RULE)
print(f"{'pi time':>10}{'Omega/2pi':>12}{'B_peak':>10}{'flux at atoms':>16}")
for t_us in (20, 40, 68, 100, 200):
    rabi = 1 / (2 * t_us * 1e-6)
    b = b_peak_for(rabi)
    s = C * (b / math.sqrt(2)) ** 2 / MU_0
    print(f"{t_us:>8} us{rabi / 1e3:>10.2f} k{b * 1e6:>9.2f} u{s:>13.2f} W/m2")
print("A 40 us pi pulse is the working target below: it is what the notes' own")
print("20 dBi configuration would give, so it keeps the comparison honest.")

print(f"\n2. Accepted power per horn to reach 12.61 kHz at 16 cm")
print(RULE)
print("12.61 kHz is what two 15 dBi horns give in the array study, and 40 us is")
print("its pi time.  Projection is taken as 1: B_0 vertical, horns beside the")
print("cell, where the coupling is full and uniform along the travel.")
RABI = 12.61e3
print(f"{'horn':>9}{'1 horn':>12}{'2 horns, each':>16}{'2 horns, total':>17}")
for g in (10, 15, 20):
    p1 = power_for(RABI, g, 0.16, n_horns=1)
    p2 = power_for(RABI, g, 0.16, n_horns=2)
    print(f"{g:>6} dBi{p1:>10.2f} W{p2:>14.2f} W{2 * p2:>15.2f} W")
print("\nThe array needs a quarter of the power per horn and half of it in total,")
print("because the fields add in amplitude.  That is the 3 dB, in watts.")
back = power_for(11.80e3, 20, 0.16, n_horns=1)
print(f"\nSanity check on the note: its own 20 dBi / 16 cm / 11.80 kHz figure")
print(f"implies {back:.2f} W accepted, which a 2 W amplifier would just cover.")
print("That is almost certainly the power the simulation assumed, but the note")
print("does not say so, and nothing downstream of it was ever written down.")

print(f"\n3. What the amplifier has to deliver, after losses")
print(RULE)
tot = sum(d for _, d in LOSSES)
for name, d in LOSSES:
    print(f"  {name:<44}{d:>5.1f} dB")
print(f"  {'total, amplifier output to horn aperture':<44}{tot:>5.1f} dB")
p_horn = power_for(RABI, 15, 0.16, n_horns=2)
p_amp = p_horn * 10 ** (tot / 10.0)
print(f"\n  accepted at each 15 dBi horn{'':<16}{p_horn:>5.2f} W")
print(f"  required at each amplifier output{'':<11}{p_amp:>5.2f} W")
print(f"  with 3 dB of headroom{'':<23}{p_amp * 2:>5.2f} W")

print(f"\n4. Which amplifier that picks")
print(RULE)
need = p_amp * 2
for name, w, note in (("QPA2610", 2.0, "2 W GaN MMIC"),
                      ("Qubig QDA / QDB / QDX", 10.0, "10 W, lab has the family"),
                      ("12 W class", 12.0, "the note's upper option")):
    verdict = "enough" if w >= need else "NOT enough"
    print(f"  {name:<26}{w:>5.1f} W   {verdict:<11}{note}")
print(f"\n  Needed per channel, with headroom: {need:.1f} W.")
print("  Two horns means two chains or one amplifier plus a splitter; a splitter")
print("  costs 3 dB and gives the 3 dB back as array gain, so it is a wash in")
print("  power and a saving in parts.")

print(f"\n5. Why more power is still worth having")
print(RULE)
print("Power buys pi time, and pi time is the only term that trades against")
print("everything else in the experiment:")
print(f"{'power per horn':>16}{'Omega/2pi':>12}{'pi time':>10}{'vs 40 us':>10}")
base = power_for(RABI, 15, 0.16, n_horns=2)
for mult in (0.25, 0.5, 1, 2, 4, 8):
    rabi = RABI * math.sqrt(mult)
    print(f"{base * mult:>14.2f} W{rabi / 1e3:>10.2f} k"
          f"{1e6 / (2 * rabi):>8.0f} us{(1e6 / (2 * rabi)) / 40:>9.2f}x")
print("\nOmega goes as the square root of power, so each halving of the pi time")
print("costs four times the power.  Shorter pulses matter because:")
print("  - the gate has to finish inside the transport time and the coherence time")
print("  - composite pulses, which are the only way to absorb the field spread,")
print("    run 3-5x longer than a bare pi pulse, and that multiplier applies to")
print("    whatever the bare pi time is")
print("  - every microsecond of gate is a microsecond of dephasing")
print("So the amplifier is not sized by 'what reaches 12.61 kHz'; it is sized by")
print("'what reaches 12.61 kHz after a composite sequence has multiplied the")
print("time by 3-5'.  That is the argument for 10 W over 2 W.")
