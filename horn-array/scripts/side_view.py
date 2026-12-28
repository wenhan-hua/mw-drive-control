#!/usr/bin/env python3
"""The arrangement as it is actually constrained: SIDE VIEW, both horns above.

Looking at the cell from the side, the travel runs left-right and up is up.
The two horns mount at the TOP-LEFT and TOP-RIGHT corners of that view and look
down and inwards at the array.  They are not on opposite sides of the travel;
they are both above it, separated along it.  B_0 points out of this view -- it
is horizontal, perpendicular to the travel -- at 5 G.

Two horns separated ALONG the travel can never be equidistant from every atom:

    r(x) = sqrt((x - a)^2 + h^2)     a = station along the travel
                                     h = height above it

with a = -a0 and a = +a0.  The path difference sweeps across the array, so the
question "how do the two fields combine" has three different answers depending
on how they are driven, and they are not small differences:

    coherent     |O_1 e^{ikr_1} + O_2 e^{ikr_2}|   interference fringes
    CW separate  sqrt(O_1^2 + O_2^2)               needs a frequency offset
    sequential   w*O_1 + (1-w)*O_2                 one horn at a time

Sections 1-3 work out which of those is buildable and where the horns then go.
Geometry is given directly as (station, height); array_model's (R, theta, roll)
is derived from it, with roll = 90 deg putting the horn in the side-view plane.
"""

import math
import numpy as np
import array_model as am

ABOVE = 90.0                      # roll that puts a horn in the side-view plane
B0_GAUSS = 5.0
ZEEMAN2 = 427.45                  # Hz/G^2, second-order shift of the clock line
ZEEMAN1 = 700e3                   # Hz/G, linear shift of the m_F = +-1 lines
RABI_REF = 6.53e3                 # Hz, what the recommended geometry gives at
                                  # 1.09 W accepted per horn -- see section 5


def horn_at(gain, station_cm, height_cm, aim_cm=0.0, power=1.0, label=None):
    """One horn placed by where it physically is, in the side view."""
    a, h = station_cm / 100.0, height_cm / 100.0
    R = math.hypot(a, h)
    theta = math.degrees(math.atan2(h, a))        # from the +x travel axis
    return am.Horn(gain, theta, R=R, roll_deg=ABOVE, aim=aim_cm / 100.0,
                   power=power,
                   label=label or f"{gain} dBi @ ({station_cm:g},{height_cm:g}) cm")


def pair(gain, station_cm, height_cm, aim_cm=0.0, power=1.0):
    """The two upper corners, mirrored about the centre of travel."""
    return [horn_at(gain, +station_cm, height_cm, +aim_cm, power, "top-right"),
            horn_at(gain, -station_cm, height_cm, -aim_cm, power, "top-left")]


def rates(horns, x):
    """Each horn's own Omega/2pi in kHz, as if it were alone."""
    return [am.KHZ * h.amplitude(x) for h in horns]


def combine(horns, x, how, w=0.5):
    o = rates(horns, x)
    if how == "coherent":
        tot = np.zeros_like(x, dtype=complex)
        for h, a in zip(horns, o):
            tot = tot + a * np.exp(1j * h.phase_at(x))
        return np.abs(tot)
    if how == "cw-separate":
        return np.sqrt(sum(a ** 2 for a in o))
    if how == "sequential":
        # each horn drives for its share of the pulse, so the ROTATION ANGLES
        # add: Theta = sum_i w_i * O_i * T.  The effective rate is therefore
        # the weighted arithmetic mean of the individual rates.
        if len(o) == 1:
            return o[0]
        return w * o[0] + (1 - w) * o[1]
    raise ValueError(how)


def stats(horns, how="sequential", w=0.5, n=2001):
    x = am.grid(n)
    om = combine(horns, x, how, w)
    mean = float(om.mean())
    rms = float(np.sqrt(((om - mean) ** 2).mean()) / mean) if mean > 0 else float("nan")
    return dict(mean=mean, rms=rms, lo=float(om.min()), hi=float(om.max()),
                pi_us=1e3 / (2 * mean) if mean > 0 else float("inf"))


def fringe_count(horns):
    x = am.grid()
    dr = horns[0].r(x) - horns[1].r(x)
    return float(np.ptp(dr)) / am.LAMBDA, float(np.ptp(dr)) * 100.0


def rule(n=78):
    print("-" * n)


# ======================================================================= 1
print("=" * 78)
print("1.  HOW THE TWO HORNS COMBINE -- AND WHY ONLY ONE ANSWER IS BUILDABLE")
print("=" * 78)
print("""Both horns sit above the travel, separated along it, so their path
difference sweeps across the array.  At 16 cm slant standoff:""")
print()
print(f"{'station':>10}{'height':>9}{'from vert':>12}{'path diff':>12}"
      f"{'fringes':>10}{'period in x':>13}")
print(f"{'a (cm)':>10}{'h (cm)':>9}{'(deg)':>12}{'(cm)':>12}"
      f"{'across':>10}{'(cm)':>13}")
rule()
for a, h in ((15.0, 5.5), (13.9, 8.0), (11.3, 11.3), (8.0, 13.9), (4.1, 15.5)):
    hs = pair(15, a, h)
    nfr, dr = fringe_count(hs)
    salpha = a / math.hypot(a, h)
    print(f"{a:>10.1f}{h:>9.1f}{math.degrees(math.asin(salpha)):>12.1f}"
          f"{dr:>12.2f}{nfr:>10.2f}{am.LAMBDA/(2*salpha)*100:>13.2f}")
print(f"{0.0:>10.1f}{16.0:>9.1f}{0.0:>12.1f}{0.0:>12.2f}{0.0:>10.2f}{'inf':>13}")
rule()
need = am.LAMBDA / (4 * am.TRAVEL)
print("Staying inside half a fringe across all 11 cm needs the horns within")
print(f"arcsin(lambda / 4 x travel) = {math.degrees(math.asin(need)):.2f} deg of "
      "vertical, i.e. both")
print("in the same place.  A coherent pair is therefore not available at any")
print("usable separation, and the amplitude-addition argument -- two horns in")
print("phase giving 2x the field for 1x the power -- does not apply to this")
print("geometry at all.")
print()

print("The three combination laws, 2 x 15 dBi at (11.3, 11.3) cm")
print(f"{'how driven':<36}{'mean kHz':>11}{'RMS':>9}{'min / max kHz':>19}")
rule()
hs = pair(15, 11.3, 11.3)
for how, note in (("coherent", "one source, split"),
                  ("cw-separate", "two sources, offset"),
                  ("sequential", "one horn at a time")):
    s = stats(hs, how)
    print(f"{how + '  (' + note + ')':<36}{s['mean']:>11.2f}{s['rms']*100:>8.1f}%"
          f"{s['lo']:>11.2f} /{s['hi']:>7.2f}")
rule()
print("""
 * COHERENT is unusable: the fringes are the spread.
 * CW-SEPARATE needs the two sources offset by much more than 1/T = 25 kHz to
   average the cross term away.  25 kHz is twice the Rabi frequency, so the
   offset that kills the fringes also takes the drive off resonance.  Not an
   option either.  Two nominally identical sources are worse still: their
   relative phase drifts between shots, so the fringe pattern moves and the
   error stops being calibratable.
 * SEQUENTIAL works and needs nothing new -- the switch is already in the
   chain.  Only one horn radiates at a time, so there is no cross term, and
   the ROTATION ANGLES add: the effective rate is the arithmetic mean of the
   two single-horn rates.  That is also why its spread is the lowest of the
   three, which is section 2.""")
print()

# ======================================================================= 2
print("=" * 78)
print("2.  WHY A MEAN OF TWO PROFILES IS FLAT AND A QUADRATURE SUM IS NOT")
print("=" * 78)
print("""The near end of the travel is close to the top-right horn and far from
the top-left one.  The far end is the reverse.  Write the two rates as
O_1 = O(1 + u) and O_2 = O(1 - u): the mean is O exactly, for any u, while the
quadrature sum is O*sqrt(2)*sqrt(1 + u^2) and keeps the second order.  Across
the travel, 2 x 15 dBi at (11.3, 11.3) cm:""")
print()
x = am.grid(11)
o = rates(hs, x)
print(f"{'x (cm)':>8}{'top-right':>12}{'top-left':>11}{'mean':>9}{'quad sum':>11}")
rule(51)
for i, xi in enumerate(x):
    print(f"{xi*100:>8.1f}{o[0][i]:>12.2f}{o[1][i]:>11.2f}"
          f"{0.5*(o[0][i]+o[1][i]):>9.2f}{math.hypot(o[0][i], o[1][i]):>11.2f}")
rule(51)
s1 = stats([hs[0]], "sequential")
sp = stats(hs, "sequential")
print(f"one horn alone   mean {s1['mean']:5.2f} kHz   RMS {s1['rms']*100:5.1f}%")
print(f"the pair         mean {sp['mean']:5.2f} kHz   RMS {sp['rms']*100:5.1f}%"
      f"   -- {s1['rms']/sp['rms']:.1f}x better on spread")
print()
print("Note what did NOT change: the mean field is the same.  Sequencing buys")
print("uniformity, not field.  Field comes from power, and the pair costs the")
print("same power as one horn because only one is on at a time.")
print()

# ======================================================================= 3
print("=" * 78)
print("3.  WHERE TO PUT THEM, GIVEN A MINIMUM HEIGHT")
print("=" * 78)
print("""How far the horns must clear the travel is a mechanical question this
model cannot answer, so height is the input, not the output.  For each height
the station along the travel is scanned 2-24 cm and the common aim point
+-6 cm, maximising the mean field subject to a 10% spread ceiling.""")
print()


def scan(gain, height_cm, ceiling=0.10):
    best = None
    for a in np.arange(2.0, 24.01, 0.5):
        for aim in np.arange(-6.0, 6.01, 0.5):
            s = stats(pair(gain, a, height_cm, aim), "sequential")
            if s["rms"] <= ceiling and (best is None or s["mean"] > best["mean"]):
                best = dict(s, a=a, aim=aim)
    return best


for gain in (10, 15, 20):
    print(f"{gain} dBi, sequential pair, 10% spread ceiling")
    print(f"{'height':>9}{'station':>10}{'aim':>8}{'slant R':>10}"
          f"{'mean kHz':>11}{'RMS':>8}{'pi time':>10}")
    rule()
    for h in (4, 6, 8, 10, 12, 16, 20):
        b = scan(gain, h)
        if b is None:
            print(f"{h:>7} cm   -- 10% is not reachable at this height")
        else:
            print(f"{h:>7} cm{b['a']:>10.1f}{b['aim']:>8.1f}"
                  f"{math.hypot(b['a'], h):>10.1f}{b['mean']:>11.2f}"
                  f"{b['rms']*100:>7.1f}%{b['pi_us']:>9.0f} us")
    rule()
    print()

print("Against the references")
print(f"{'configuration':<50}{'mean kHz':>11}{'RMS':>8}{'pi time':>10}")
rule()
REFS = [
    ("A  the notes: 1 x 20 dBi, down the travel axis, 16 cm",
     [am.Horn(20, 0.0, R=am.R_SIM)], "coherent"),
    ("   1 x 15 dBi, directly above the centre, 16 cm up",
     [horn_at(15, 0.0, 16.0)], "sequential"),
    ("   1 x 15 dBi, one upper corner only, (12, 8) cm",
     [horn_at(15, 12.0, 8.0)], "sequential"),
    ("B  2 x 15 dBi, upper corners (12, 8) cm, SEQUENTIAL",
     pair(15, 12.0, 8.0), "sequential"),
    ("   the same pair driven COHERENTLY instead",
     pair(15, 12.0, 8.0), "coherent"),
    ("   2 x 20 dBi, upper corners (12, 8) cm, sequential",
     pair(20, 12.0, 8.0), "sequential"),
]
for name, horns, how in REFS:
    s = stats(horns, how)
    print(f"{name:<50}{s['mean']:>11.2f}{s['rms']*100:>7.1f}%{s['pi_us']:>9.0f} us")
rule()
print()

# ======================================================================= 4
print("=" * 78)
print("4.  WHAT B_0 = 5 G, PERPENDICULAR TO THE SIDE VIEW, DECIDES")
print("=" * 78)
shift = ZEEMAN2 * B0_GAUSS ** 2
slope = 2 * ZEEMAN2 * B0_GAUSS
split = ZEEMAN1 * B0_GAUSS
print("a) Polarization -- it stops being a question.")
print("   Every horn and every atom lie in one plane, the side view, so every")
print("   propagation vector k lies in that plane.  B_0 is perpendicular to it.")
print("   A linearly polarized horn radiates its microwave B field")
print("   perpendicular to k, so rolling each horn until that B field points")
print("   out of the side-view plane puts B_mw exactly along B_0 -- for every")
print("   atom, at every angle, with no position dependence at all.")
print("   Projection = 1.0000 everywhere, by construction.")
print()
print("   MOUNTING INSTRUCTION: the horn's E-plane lies IN the side view.  For")
print("   WR-90 that means the broad wall of the guide stands vertical in this")
print("   picture and the narrow wall lies horizontal.")
print("   Because it is exactly 1 and position independent, polarization")
print("   contributes nothing to the spread and is NOT a term in the budget.")
print()
print("b) Drive frequency -- the clock line is not where it is written down.")
print(f"   Second-order Zeeman shift  {ZEEMAN2:.2f} Hz/G^2 x "
      f"({B0_GAUSS:.0f} G)^2 = {shift/1e3:+.2f} kHz")
print(f"   So the synthesizer sits at  {(am.F_CS + shift)/1e9:.9f} GHz,")
print(f"   not at the bare 9.192631770 GHz.  That offset is "
      f"{shift/RABI_REF:.2f}x the Rabi")
print("   frequency: leaving it out is most of a Rabi period, not a detail.")
print()
print(f"c) Sensitivity to coil drift.  d(nu)/dB = {slope/1e3:.3f} kHz/G at "
      f"{B0_GAUSS:.0f} G,")
print("   five times the slope at 1 G.")
print(f"{'drift':>12}{'detuning':>13}{'delta/Omega':>14}{'angle err':>15}")
rule(54)
for mg in (1, 10, 100, 1000):
    dnu = slope * mg * 1e-3
    xr = dnu / RABI_REF
    print(f"{mg:>9d} mG{dnu:>10.2f} Hz{xr:>14.2e}{2*xr:>13.2e} rad")
rule(54)
print("   1 mG is ordinary mains pickup and is negligible against everything")
print("   else.  But read the table further down than that:")
print(f"     10 mG  -> {2*slope*0.01/RABI_REF:.4f} rad, which is already 2.6x the "
      "phase-noise term")
print(f"     100 mG -> {2*slope*0.1/RABI_REF:.4f} rad, which is the same size as "
      "the residual a")
print("               composite pulse leaves -- so it would undo the correction")
print("   At 5 G the clock line is 5x more sensitive than it would be at 1 G,")
print("   and the Rabi rate here is half what the notes assumed, so the ratio")
print("   delta/Omega is 10x worse than the earlier estimate.  The coil supply")
print("   has to hold roughly 1 part in 10^3, not 1 part in 100.  That is a")
print("   real specification and nothing in the notes states it.")
print()
print("d) Spectral isolation -- the real reason to run a bias this large.")
print(f"   The m_F = +-1 lines move at {ZEEMAN1/1e3:.0f} kHz/G, so at "
      f"{B0_GAUSS:.0f} G they sit")
print(f"   {split/1e6:.2f} MHz away, {split/RABI_REF:.0f}x the Rabi frequency.  "
      "Off-resonant leakage")
print(f"   goes as (Omega / 2 delta)^2 = {(RABI_REF/(2*split))**2:.1e}, "
      "which is nothing.")
print(f"   At 0.5 G it would be {split/10/1e3:.0f} kHz away and the leakage "
      f"{(RABI_REF/(2*split/10))**2:.1e},")
print("   the same order as the composite-pulse residual.  5 G is doing real")
print("   work here, not just naming a quantization axis.")
print()

# ======================================================================= 5
print("=" * 78)
print("5.  POWER, AT THE RECOMMENDED GEOMETRY")
print("=" * 78)
# The model's power=1.0 is anchored, through calibrate(), on the source note's
# own case: one 20 dBi horn at 16 cm giving 11.80 kHz.  power_budget.py shows
# that case needs 1.09 W accepted, so model power 1.0 == 1.09 W accepted.
W_PER_UNIT = 1.09
LOSS_DB = 3.7                     # coax, connectors, transition, isolator, coupler
HEADROOM_DB = 3.0
REC = pair(15, 12.0, 8.0)
base = stats(REC, "sequential")["mean"]
print(f"2 x 15 dBi at (12, 8) cm, sequential.  At 1.09 W accepted per horn the")
print(f"pair gives {base:.2f} kHz.  Omega goes as sqrt(P), so:")
print()
print(f"{'accepted / horn':>17}{'amp output':>13}{'with 3 dB':>12}"
      f"{'Omega/2pi':>12}{'pi time':>11}")
rule(65)
for w in (0.27, 1.09, 4.36, 9.81):
    om = base * math.sqrt(w / W_PER_UNIT)
    amp = w * 10 ** (LOSS_DB / 10)
    print(f"{w:>14.2f} W{amp:>11.2f} W{amp*10**(HEADROOM_DB/10):>10.2f} W"
          f"{om:>11.2f} kHz{1e3/(2*om):>8.0f} us")
rule(65)
print("""
Only one horn radiates at a time, so the amplifier sees one horn's load and
the peak requirement is a single horn's -- the pair costs no more power than
one horn.  What it costs is nothing; what it buys is half the spread.

Reading the table: the geometry is slower than the notes' 42 us because the
horns are further off the atoms' line and there is no coherent array gain.
Getting back to ~40 us needs about 4.4 W accepted, 10 W at the amplifier
output, 20 W with headroom -- which the 10 W Qubig does NOT cover, and the
2 W QPA2610 is nowhere near.  Either the pi time target relaxes to ~75 us at
1.1 W, or the amplifier gets bigger.  THIS IS THE TRADE THAT NEEDS A DECISION,
and it needs the required pi time to make it.""")
print()

# ======================================================================= 6
print("=" * 78)
print("6.  ASSUMPTIONS -- NONE OF THESE ARE MEASURED")
print("=" * 78)
for a in [
    "THE DRIVE IS EXACTLY ON RESONANCE.  Every detuning number in 4c is the",
    "   error from coil drift ALONE.  A static calibration offset, a missing",
    "   second-order Zeeman correction (10.69 kHz!), a synthesizer frequency",
    "   error or an AC Stark shift from the trap would each add directly, and",
    "   none of them is in this model.  This is the single biggest unverified",
    "   assumption in the whole budget.",
    "The far-field pattern is a Gaussian main lobe from the quoted gain.",
    "   Every candidate here sits inside its own Rayleigh distance, so this is",
    "   an extrapolation, not a valid field solution.",
    "The absolute field scale is calibrated to the source note's own 11.80 kHz",
    "   for one 20 dBi horn at 16 cm.  Spreads do not depend on it; fields do.",
    "The glass cell, the chamber walls and the coils are not in the model.  A",
    "   horn pointed into metal and glass has reflections this ignores.",
    "Sequential driving assumes the switch settles fast against the 40 us",
    "   pulse and that both horns are calibrated to the same delivered power.",
]:
    print(" * " + a if not a.startswith("   ") else a)
print()
print(f"grid {len(am.grid())} points over {am.TRAVEL*100:.0f} cm, "
      f"lambda {am.LAMBDA*100:.4f} cm, calibration {am.KHZ:.4g} kHz/unit")
