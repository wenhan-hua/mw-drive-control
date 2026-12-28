#!/usr/bin/env python3
"""How the composite pulse actually works, simulated rather than cited.

The field is not the same at every atom along the travel, so a pi pulse
calibrated for the average over-rotates the near end and under-rotates the far
end.  That is a SYSTEMATIC, STATIC amplitude error: each atom has its own
fractional error eps = (Omega_atom - Omega_mean) / Omega_mean, fixed for the
whole pulse and known in advance from the geometry.  That is exactly the error
class composite pulses were built for.

This script builds the propagators explicitly, checks each sequence really is
a pi pulse, measures numerically what order of eps it cancels, and then feeds
in the real eps distribution from the horn geometry.

Qubit convention
----------------
|0> = |F=3, m=0>, |1> = |F=4, m=0>.  A resonant pulse of duration t with Rabi
rate Omega and drive phase phi rotates the Bloch vector by theta = Omega*t
about the equatorial axis (cos phi, sin phi, 0).  With a detuning Delta the
axis tilts out of the equator and the rate goes up:

    axis  = ((1+eps) cos phi, (1+eps) sin phi, d) / N
    angle = theta * N,        N = sqrt((1+eps)^2 + d^2),   d = Delta / Omega

so eps = 0, d = 0 gives the ideal rotation.  Everything below is that one
formula, composed.
"""

import math
import numpy as np

I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)

KET0 = np.array([1, 0], dtype=complex)
KET1 = np.array([0, 1], dtype=complex)


def prop(theta, phi_deg, eps=0.0, d=0.0):
    """Propagator for one segment: nominal angle theta, drive phase phi."""
    phi = math.radians(phi_deg)
    n = math.sqrt((1 + eps) ** 2 + d ** 2)
    ang = theta * n
    ax = np.array([(1 + eps) * math.cos(phi), (1 + eps) * math.sin(phi), d]) / n
    sig = ax[0] * SX + ax[1] * SY + ax[2] * SZ
    return math.cos(ang / 2) * I2 - 1j * math.sin(ang / 2) * sig


PI = math.pi

# Each sequence is a list of (nominal angle, drive phase in degrees), applied
# left to right.  "Length" is the total nominal angle in units of pi, which is
# the pulse duration in units of a bare pi pulse.
SEQUENCES = {
    "bare pi": [(PI, 0.0)],
    # SCROFULOUS -- Cummins, Llewellyn & Jones, Phys. Rev. A 67, 042308 (2003).
    # Three pi pulses; the outer two share a phase, the middle one is opposite.
    "SCROFULOUS": [(PI, 60.0), (PI, 300.0), (PI, 60.0)],
    # BB1 -- Wimperis 1994, correction inserted at the midpoint of the target.
    # phi1 = arccos(-theta / 4pi); for theta = pi that is arccos(-1/4).
    "BB1": [(PI / 2, 0.0),
            (PI, math.degrees(math.acos(-0.25))),
            (2 * PI, 3 * math.degrees(math.acos(-0.25))),
            (PI, math.degrees(math.acos(-0.25))),
            (PI / 2, 0.0)],
}


def run(seq, eps=0.0, d=0.0):
    u = I2
    for theta, phi in seq:
        u = prop(theta, phi, eps, d) @ u
    return u


def infidelity(seq, eps=0.0, d=0.0):
    """1 - P(flip), starting from |0>.  Zero is a perfect pi pulse."""
    amp = KET1.conj() @ run(seq, eps, d) @ KET0
    return float(1.0 - abs(amp) ** 2)


def gate_infidelity(seq, eps=0.0, d=0.0):
    """1 - F^2 for the WHOLE gate, not just the population transfer.

    A pi pulse starting from a pole is insensitive to some errors that still
    corrupt the propagator -- a residual phase, or a tilted axis -- so the
    state-transfer number above can look better than the gate really is.  This
    is the average-gate-fidelity form F = |Tr(U_ideal^dag U)| / 2.
    """
    ideal = run(seq, 0.0, 0.0)
    f = abs(np.trace(ideal.conj().T @ run(seq, eps, d))) / 2.0
    return float(1.0 - f ** 2)


def length(seq):
    return sum(t for t, _ in seq) / PI


def rule(n=76):
    print("-" * n)


# ======================================================================= 1
print("=" * 76)
print("1.  EACH SEQUENCE IS A PI PULSE -- CHECKED, NOT ASSUMED")
print("=" * 76)
print("At eps = 0 and no detuning, every sequence must flip |0> to |1>.")
print()
print(f"{'sequence':<14}{'segments':>10}{'length':>10}{'P(flip)':>12}{'phase of <1|U|0>':>20}")
rule()
for name, seq in SEQUENCES.items():
    u = run(seq)
    amp = KET1.conj() @ u @ KET0
    print(f"{name:<14}{len(seq):>10}{length(seq):>9.1f}x{abs(amp)**2:>12.9f}"
          f"{math.degrees(np.angle(amp)):>17.1f} deg")
rule()
print("All three flip with unit probability.  They differ only in what happens")
print("when the drive amplitude is wrong, which is the next section.")
print()

# ======================================================================= 2
print("=" * 76)
print("2.  WHAT ORDER OF AMPLITUDE ERROR EACH ONE CANCELS")
print("=" * 76)
print("Infidelity against a fractional amplitude error eps, on resonance.")
print()
EPS = [0.30, 0.20, 0.148, 0.10, 0.05, 0.02, 0.01]
print("Two measures, because they do not agree and the difference matters:")
print("  state  = 1 - P(flip) starting from |0>, which is what a single gate")
print("           characterised by population readout would show")
print("  gate   = 1 - F^2 on the whole propagator, which is what matters when")
print("           the pi pulse sits inside a longer sequence")
print()
print(f"{'':>8}", end="")
for name in SEQUENCES:
    print(f"{name:>25}", end="")
print()
print(f"{'eps':>8}", end="")
for _ in SEQUENCES:
    print(f"{'state':>13}{'gate':>12}", end="")
print()
rule(83)
for e in EPS:
    print(f"{e:>8.3f}", end="")
    for name, seq in SEQUENCES.items():
        print(f"{infidelity(seq, eps=e):>13.3e}"
              f"{gate_infidelity(seq, eps=e):>12.3e}", end="")
    print()
rule(83)
print()
print("Measured power laws, from the slope between eps = 0.01 and 0.02 --")
print("fitted, not quoted from the papers:")
print(f"{'sequence':<14}{'length':>9}{'state infid':>16}{'gate infid':>16}")
rule(56)
ORDERS = {}
for name, seq in SEQUENCES.items():
    def order(fn):
        a, b = fn(seq, eps=0.01), fn(seq, eps=0.02)
        return math.log(b / a) / math.log(2.0) if a > 0 else float('nan')
    ns, ng = order(infidelity), order(gate_infidelity)
    ORDERS[name] = (ns, ng)
    print(f"{name:<14}{length(seq):>8.1f}x{'eps^' + f'{ns:.2f}':>16}"
          f"{'eps^' + f'{ng:.2f}':>16}")
rule(56)
print("""
This is the point the citation alone would have hidden.  Both composite
sequences cancel the first-order amplitude error in the PROPAGATOR, so the
gate infidelity improves by two orders in eps (eps^2 -> eps^4).  But a pi
pulse driven from a pole is blind to part of what is left -- the residual is
mostly an axis/phase error, not a tipping error -- so the POPULATION
infidelity improves by four orders (eps^2 -> eps^6).

Which number to use depends on the experiment.  Measuring a single pi pulse by
counting atoms, the state column is right.  Running the pi pulse inside a
Ramsey sequence or a longer gate, the gate column is right, and the gain is
smaller.  Both are reported from here on.""")
print()

# ======================================================================= 3
print("=" * 76)
print("3.  WHAT SCROFULOUS IS DOING, GEOMETRICALLY")
print("=" * 76)
print("""Three pi pulses in a row would be one pi pulse if they shared a phase
(3 pi = pi, modulo 2 pi).  Tipping the middle one's phase to 300 deg while the
outer two sit at 60 deg keeps the net rotation a pi -- that is the check in
section 1 -- but makes the FIRST-ORDER sensitivities of the three segments
point in directions that cancel.  Over- or under-rotation in segment 1 is
undone by segment 2 and re-undone by segment 3.""")
print()
print("The residual as an equivalent rotation-angle error, so it drops")
print("straight into the error budget:")
print(f"{'eps':>8}{'bare pi':>14}{'SCROFULOUS':>13}{'BB1':>11}"
      f"{'  (gate measure)':>26}")
rule(72)
for e in (0.209, 0.148, 0.10, 0.079):
    st = [2 * math.asin(math.sqrt(min(infidelity(s, eps=e), 1.0)))
          for s in SEQUENCES.values()]
    gt = [2 * math.asin(math.sqrt(min(gate_infidelity(s, eps=e), 1.0)))
          for s in SEQUENCES.values()]
    print(f"{e:>8.3f}{st[0]:>10.4f} rad{st[1]:>13.4f}{st[2]:>11.4f}"
          f"   |{gt[0]:>8.4f}{gt[1]:>8.4f}{gt[2]:>8.4f}")
rule(72)
print("(equivalent angle = 2 arcsin sqrt(infidelity), so a bare pulse returns")
print(" exactly eps*pi and the three columns are directly comparable)")
print()

# ======================================================================= 4
print("=" * 76)
print("4.  FED WITH THE REAL FIELD PROFILE FROM THE HORN GEOMETRY")
print("=" * 76)
print("""eps is not one number -- every atom has its own, set by where it sits
in the travel.  Taking the recommended arrangement (2 x 15 dBi at the upper
corners, station 12 cm, height 8 cm, driven sequentially) and calibrating the
pulse to the MEAN rate across the array:""")
print()
try:
    import sys
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "..", "horn-array", "scripts"))
    import array_model as am
    import contextlib
    import io
    # side_view.py prints its own report at import time; this only wants its
    # geometry helpers, so swallow that output rather than interleave it.
    with contextlib.redirect_stdout(io.StringIO()):
        import side_view as sv
    x = am.grid(201)
    om = sv.combine(sv.pair(15, 12.0, 8.0), x, "sequential")
    eps_atoms = om / om.mean() - 1.0
    have_geometry = True
except Exception as exc:                                    # pragma: no cover
    print(f"   (geometry model unavailable: {exc})")
    have_geometry = False

if have_geometry:
    print(f"   atoms sampled           {len(x)} across {am.TRAVEL*100:.0f} cm")
    print(f"   mean rate               {om.mean():.3f} kHz")
    print(f"   eps range               {eps_atoms.min():+.4f} to "
          f"{eps_atoms.max():+.4f}")
    print(f"   eps RMS                 {float(np.sqrt((eps_atoms**2).mean())):.4f}")
    print()
    print(f"{'sequence':<14}{'length':>8}{'mean state':>13}{'worst state':>13}"
          f"{'worst gate':>13}{'worst as angle':>17}")
    rule()
    WORST = {}
    for name, seq in SEQUENCES.items():
        f = np.array([infidelity(seq, eps=float(e)) for e in eps_atoms])
        g = np.array([gate_infidelity(seq, eps=float(e)) for e in eps_atoms])
        worst, worstg = float(f.max()), float(g.max())
        WORST[name] = (worst, worstg)
        print(f"{name:<14}{length(seq):>7.1f}x{f.mean():>13.3e}{worst:>13.3e}"
              f"{worstg:>13.3e}"
              f"{2*math.asin(math.sqrt(min(worstg,1.0))):>14.4f} rad")
    rule()
    pi_us = 1e3 / (2 * om.mean())
    print(f"   bare pi pulse at this geometry   {pi_us:.0f} us")
    for name, seq in SEQUENCES.items():
        if name != "bare pi":
            print(f"   {name:<28} {length(seq)*pi_us:.0f} us")
    print()
    b, sc = WORST["bare pi"], WORST["SCROFULOUS"]
    print(f"Reading: the worst atom goes from {b[0]:.2e} to {sc[0]:.2e} on the")
    print(f"state measure ({b[0]/sc[0]:.0f}x) and from {b[1]:.2e} to {sc[1]:.2e} "
          f"on the gate")
    print(f"measure ({b[1]/sc[1]:.0f}x), for 3x the pulse length.  Whether that is")
    print("affordable is a question about the transport time and the coherence")
    print("time, and neither is written down anywhere in the source notes.")
print()

# ======================================================================= 5
print("=" * 76)
print("5.  WHAT IT DOES NOT FIX")
print("=" * 76)
print("""An amplitude-compensating sequence is not a general-purpose shield.
Against a DETUNING -- the drive off resonance, d = Delta/Omega -- it helps
very little, and a longer sequence spends longer being wrong:""")
print()
print(f"{'d = Delta/Omega':>17}", end="")
for name in SEQUENCES:
    print(f"{name:>16}", end="")
print()
rule()
for d in (0.30, 0.10, 0.03, 0.01):
    print(f"{d:>17.2f}", end="")
    for name, seq in SEQUENCES.items():
        print(f"{infidelity(seq, d=d):>16.3e}", end="")
    print()
rule()
print("""Read the table: against pure detuning SCROFULOUS is about 4x WORSE
than a bare pulse at every d, because it spends three times as long being off
resonance, and BB1 is no better than bare.  Amplitude compensation does not
buy detuning robustness -- it trades length for it.  Detuning needs either its
own sequence (CORPSE) or simply being on resonance, which is why the 10.69 kHz
second-order Zeeman shift at 5 G belongs in the drive frequency from the
start.  No composite pulse will absorb it.""")
print()
print("Both channels at once, at the geometry's own eps RMS:")
if have_geometry:
    e0 = float(np.sqrt((eps_atoms ** 2).mean()))
    print(f"{'':<14}{'d = 0':>14}{'d = 0.01':>13}{'d = 0.03':>13}{'d = 0.10':>13}")
    rule(67)
    for name, seq in SEQUENCES.items():
        row = "".join(f"{infidelity(seq, eps=e0, d=dd):>13.3e}"
                      for dd in (0.0, 0.01, 0.03, 0.10))
        print(f"{name:<14}{row}")
    rule(67)
print()
print("=" * 76)
print("ASSUMPTIONS")
print("=" * 76)
for a in ["The amplitude error is STATIC across the pulse.  True here: it comes",
          "   from the atom's position, which does not change during a 77 us gate",
          "   -- but it does change during the transport, so the gate must happen",
          "   while the array is parked, not while it is moving.  Nothing in the",
          "   source notes says which.",
          "Segment phases and amplitudes are exact.  In reality the I/Q mixer has",
          "   finite sideband suppression and the AWG finite resolution; both put",
          "   a floor under these numbers that is not modelled.",
          "Switching between segments is instantaneous.",
          "No decoherence during the pulse.  A 5x-longer BB1 sequence is only",
          "   better if the coherence time allows it, which is unmeasured."]:
    print(" * " + a if not a.startswith("   ") else a)
