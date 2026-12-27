#!/usr/bin/env python3
"""Field model for N microwave horns driving the transported Cs array.

Geometry, in plan view and in the transverse plane
--------------------------------------------------
The atoms travel along x, from -5.5 cm to +5.5 cm (11 cm, ROI 1 mm tall), so
every atom position is a point (x, 0, 0).

A horn is placed by two numbers:

    x-station  s = R cos(theta)     how far along the cell axis it sits
    radius     p = R sin(theta)     how far off the axis it stands

where R is the slant standoff from the centre of travel and theta is the angle
between the horn's line of sight and the cell axis (theta = 0 looks straight
down the cell, theta = 90 deg looks in from the side).  The distance from a
horn to an atom is then

    r(x) = sqrt( (x - s)^2 + p^2 )

which depends on the horn only through (s, p).  Two horns that share an
x-station share r(x) exactly -- that is the whole reason this file exists, and
`coherent_safe()` below is the test.

Field
-----
Each horn radiates P watts accepted, gain G, with a main lobe approximated as
Gaussian in angle off boresight:

    P_ang(a) = exp(-4 ln2 * a^2 / w^2),    w = 3 dB beamwidth

and the 3 dB beamwidth is taken from the gain by the standard horn estimate
G ~ 26000 / (w_E * w_H) with w_E = w_H = w, i.e. w = sqrt(26000/G) in degrees.
That reproduces the Pasternack WR-90 datasheet beamwidths to a few degrees
(10 dBi ~ 51 deg, 15 dBi ~ 29 deg, 20 dBi ~ 16 deg).  It is a main-lobe model:
it has no sidelobes and no E/H asymmetry, so do not trust it past ~1.5 w.

Field amplitude from one horn, in units where the overall constant is fixed
later by calibration:

    a(x) = sqrt(G * P * P_ang(alpha)) / r(x)

Phase is the free-space propagation phase -2 pi r / lambda, plus any per-horn
phase the drive applies.

Summation
---------
coherent   B = |sum_i a_i exp(i phi_i)|      one synthesizer feeding all horns
incoherent B = sqrt(sum_i a_i^2)             horns mutually decorrelated

The coherent sum is the physical one when every horn is fed from the same
source, which is the default for a qubit drive: you cannot offset a horn in
frequency by much more than the Rabi frequency without driving the transition
off resonance.  The incoherent sum is kept only as the "what if we could
decorrelate them" bound.

Polarization
------------
The clock transition |3,0> <-> |4,0> is driven by the component of B_mw along
the quantization axis B_0 (delta m_F = 0).  B_mw is transverse to the
propagation direction k, so the projection onto B_0 depends on the horn's roll
about its own axis.  `projection()` assumes each horn's roll is set to put
B_mw along B_0 at the centre of travel -- the best case -- and returns how much
of that is left at other x, which is the part the geometry forces on you.

Calibration
-----------
Neither source note states the accepted power, so absolute Rabi frequencies here
are anchored to the note's own simulated result: a single 20 dBi horn at 16 cm
standoff looking down the cell axis gives a mean Omega/2pi of 11.80 kHz across
the travel.  `calibrate()` solves for the constant that reproduces it.  Every
absolute kHz in this project therefore inherits whatever power the note used,
and is only as good as that number -- the ratios between configurations do not
depend on it.
"""
import math

import numpy as np

C = 2.99792458e8
F_CS = 9.192631770e9           # Cs |3,0> <-> |4,0>
LAMBDA = C / F_CS              # 3.2608 cm
INCH = 0.0254
TRAVEL = 0.11                  # 11 cm of transport
HALF = TRAVEL / 2

# standoffs the source notes use
R_SIM = 0.16                   # the EM simulation's 16 cm
R_SHIM = 10.1 * INCH           # 25.65 cm, from the shim-coil constraint

# Quantization axis.  Neither source note states which way B_0 points, and the
# answer depends on it, so both candidates are kept named.
B0_AXIS = np.array([1.0, 0.0, 0.0])      # B_0 along the transport direction
B0_VERT = np.array([0.0, 0.0, 1.0])      # B_0 vertical, across the transport

HORNS = {
    10: dict(part="PE9856B/SF-10",   L=2.50, W=1.60, H=1.30),
    15: dict(part="PEWAN090-15ELSF", L=5.20, W=2.50, H=1.80),
    20: dict(part="PEWAN090-20ELSF", L=11.25, W=4.40, H=3.30),
}


def beamwidth_deg(gain_dbi):
    """3 dB beamwidth from gain, G ~ 26000 / w^2 with equal E/H planes."""
    return math.sqrt(26000.0 / 10 ** (gain_dbi / 10.0))


def grid(n=2001):
    return np.linspace(-HALF, HALF, n)


class Horn:
    """One horn: slant standoff R, angle theta off the cell axis, roll about
    that axis, gain, accepted power, and the drive phase fed to it.

    `aim` is where the boresight points, as a position along the cell axis in
    metres; 0.0 aims at the centre of travel.  `roll_deg` rotates the horn
    around the cell axis: 0 puts it in the plan (horizontal) plane, 90 puts it
    directly above the cell.  Roll changes nothing about r(x) -- only which
    horns are physically buildable.
    """

    def __init__(self, gain_dbi, theta_deg, R=R_SIM, roll_deg=0.0,
                 aim=0.0, power=1.0, phase=0.0, label=None):
        self.gain_dbi = gain_dbi
        self.theta = math.radians(theta_deg)
        self.theta_deg = theta_deg
        self.R = R
        self.roll = math.radians(roll_deg)
        self.roll_deg = roll_deg
        self.aim = aim
        self.power = power
        self.phase = phase
        self.label = label or f"{gain_dbi} dBi @ {theta_deg:g} deg"
        self.w = math.radians(beamwidth_deg(gain_dbi))

    # --- placement -------------------------------------------------------
    @property
    def station(self):
        """Position along the cell axis, metres."""
        return self.R * math.cos(self.theta)

    @property
    def radius(self):
        """Distance off the cell axis, metres."""
        return self.R * math.sin(self.theta)

    @property
    def position(self):
        return np.array([self.station,
                         self.radius * math.cos(self.roll),
                         self.radius * math.sin(self.roll)])

    # --- field -----------------------------------------------------------
    def r(self, x):
        return np.hypot(x - self.station, self.radius)

    def off_axis(self, x):
        """Angle between the boresight and the line to the atom, radians.

        The boresight runs from the horn to its aim point on the cell axis.
        Both that vector and the vector to the atom lie in the plane spanned by
        the cell axis and the horn's own offset direction, so the angle is a
        difference of two plane angles.
        """
        # angle of the line horn -> atom, measured from the cell axis
        to_atom = np.arctan2(self.radius, self.station - x)
        to_aim = math.atan2(self.radius, self.station - self.aim)
        return np.abs(to_atom - to_aim)

    def pattern(self, x):
        a = self.off_axis(x)
        return np.exp(-4 * math.log(2) * (a / self.w) ** 2)

    def amplitude(self, x):
        g = 10 ** (self.gain_dbi / 10.0)
        return np.sqrt(g * self.power * self.pattern(x)) / self.r(x)

    def phase_at(self, x):
        return self.phase - 2 * math.pi * self.r(x) / LAMBDA

    def projection(self, x, b0=None):
        """|B_mw . B_0| / |B_mw|, exactly, with the roll fixed once.

        A linearly polarized horn has a far-field E along a direction e that is
        fixed in the lab for all rays near boresight, so the magnetic field of
        the ray going to the atom lies along k x e.  The roll is chosen to make
        that as parallel to B_0 as possible at the centre of travel, and this
        returns what is left of it at other x.

        Two consequences worth seeing separately.  At the centre the best
        achievable projection is sin of the angle between k and B_0, so a horn
        looking down the cell axis with B_0 along that axis couples to the
        clock transition hardly at all.  Away from the centre k rotates while
        the roll cannot, which adds a variation across the travel on top of it.
        """
        b0 = B0_AXIS if b0 is None else np.asarray(b0, dtype=float)
        b0 = b0 / np.linalg.norm(b0)
        p = self.position

        # boresight ray, and the roll that is best for it
        k0 = np.array([self.aim, 0.0, 0.0]) - p
        k0 = k0 / np.linalg.norm(k0)
        b_best = b0 - np.dot(b0, k0) * k0           # B_0 projected transverse to k0
        n = np.linalg.norm(b_best)
        if n < 1e-12:                               # k0 parallel to B_0: no coupling
            return np.zeros_like(x)
        b_best = b_best / n
        e = np.cross(b_best, k0)                    # the E polarization it implies

        # the ray to each atom
        xs = np.atleast_1d(x)
        k = np.stack([xs - p[0], np.full(xs.shape, -p[1]), np.full(xs.shape, -p[2])], axis=-1)
        k = k / np.linalg.norm(k, axis=-1, keepdims=True)
        b = np.cross(k, e)
        bn = np.linalg.norm(b, axis=-1)
        out = np.abs(np.einsum("ij,j->i", b, b0)) / np.where(bn < 1e-12, 1.0, bn)
        return out.reshape(np.shape(x)) if np.shape(x) else float(out[0])


def coherent_safe(horns, tol=1e-4):
    """True when every horn shares one x-station, so r(x) is common to all.

    That is the only arrangement in which a single synthesizer feeding all the
    horns adds constructively at every point of the travel.  tol is in metres.
    """
    s = [h.station for h in horns]
    return (max(s) - min(s)) < tol


def field(horns, x, mode="coherent", polarization=False, b0=None):
    """Drive amplitude along the travel.  Returns an array in the same
    arbitrary units as Horn.amplitude; use calibrate() for kHz.

    With polarization=True the result is the component that actually drives the
    clock transition, which is the physical one; with polarization=False it is
    |B_mw|, which is what the source notes' uniformity metric used.
    """
    amps = []
    for h in horns:
        a = h.amplitude(x)
        if polarization:
            a = a * h.projection(x, b0=b0)
        amps.append(a)
    if mode == "coherent":
        total = np.zeros_like(x, dtype=complex)
        for h, a in zip(horns, amps):
            total = total + a * np.exp(1j * h.phase_at(x))
        return np.abs(total)
    if mode == "incoherent":
        return np.sqrt(sum(a ** 2 for a in amps))
    raise ValueError(mode)


def calibrate():
    """Scale factor taking Horn.amplitude units to Omega/2pi in kHz.

    Anchored on the source note: one 20 dBi horn, 16 cm standoff, boresight
    down the cell axis, mean Omega/2pi = 11.80 kHz across the travel.
    """
    x = grid()
    ref = [Horn(20, 0.0, R=R_SIM)]
    mean = field(ref, x).mean()
    return 11.80 / mean


KHZ = calibrate()


def rabi(horns, x, **kw):
    """Omega/2pi in kHz along the travel."""
    return KHZ * field(horns, x, **kw)


def metrics(horns, mode="coherent", polarization=False, b0=None, n=2001):
    """Everything used to judge one configuration."""
    x = grid(n)
    om = rabi(horns, x, mode=mode, polarization=polarization, b0=b0)
    mean = float(om.mean())
    # A configuration can couple to the transition not at all -- a horn looking
    # straight down the cell axis with B_0 along that axis is the case that
    # matters -- and then the relative spread is undefined rather than zero.
    if mean <= 0 or not np.isfinite(mean):
        rms = pk = float("nan")
    else:
        rms = float(np.sqrt(((om - mean) ** 2).mean()) / mean)
        pk = float((om.max() - om.min()) / om.max())
    # fringe count: zero crossings of the derivative, i.e. interior extrema
    d = np.diff(om)
    turns = int(np.sum(np.sign(d[1:]) != np.sign(d[:-1])))
    return dict(
        mean_khz=mean,
        min_khz=float(om.min()),
        max_khz=float(om.max()),
        rms=rms,
        peak_to_peak=pk,
        pi_time_us=1e3 / (2 * mean) if mean else float("inf"),
        extrema=turns,
        n_horns=len(horns),
        total_power=sum(h.power for h in horns),
        coherent_safe=coherent_safe(horns),
    )


# --- standard configurations ---------------------------------------------

# Where a horn can physically go, as a roll angle about the cell axis:
# 0 = beside the cell in the horizontal plane, 90 = directly above it.
#
# MECHANICAL CONSTRAINT: only the two horizontal positions exist.  The horns go
# to the left and to the right of the travel, not above and below it, so the
# array is at most two horns.  ROLLS_ABOVE_BELOW is kept only to show what the
# constraint costs; nothing should be designed around it.
ROLLS_AVAILABLE = [0.0, 180.0]          # left, right -- the only two mountings
ROLLS_ABOVE_BELOW = [90.0, 270.0]       # not available
MAX_HORNS = len(ROLLS_AVAILABLE)


def placed_ring(n, gain_dbi, theta_deg, rolls, R=R_SIM, aim=0.0, power=1.0):
    """n horns on one x-station, at the first n rolls of a preference list.

    Every horn in the ring shares r(x), so the ring is coherent-safe whatever
    the rolls are; the rolls only decide how well each horn couples to B_0 and
    whether it blocks anything.
    """
    if n > len(rolls):
        raise ValueError(f"only {len(rolls)} positions listed")
    return [Horn(gain_dbi, theta_deg, R=R, aim=aim, power=power, roll_deg=rolls[k],
                 label=f"{gain_dbi} dBi @ {theta_deg:g} deg, roll {rolls[k]:g}")
            for k in range(n)]


def ring(n, gain_dbi, theta_deg, R=R_SIM, aim=0.0, power=1.0, start_roll=0.0):
    """n horns on one x-station, equally spaced in roll around the cell axis.

    n = 2 with start_roll = 90 is one above and one below the cell, which is
    the arrangement the notes' envelope leaves room for.  Every horn in a ring
    shares r(x), so the ring is coherent-safe by construction.
    """
    return [Horn(gain_dbi, theta_deg, R=R, aim=aim, power=power,
                 roll_deg=start_roll + 360.0 * k / n,
                 label=f"{gain_dbi} dBi ring[{n}] @ {theta_deg:g} deg")
            for k in range(n)]


def opposed_pairs(n_per_side, gain_dbi, theta_deg, R=R_SIM, power=1.0):
    """Two rings, one at +theta and one at 180 - theta: horns at both ends of
    the travel.  Kept so the fringe penalty can be shown, not recommended."""
    return (ring(n_per_side, gain_dbi, theta_deg, R=R, power=power, start_roll=90.0)
            + ring(n_per_side, gain_dbi, 180.0 - theta_deg, R=R, power=power,
                   start_roll=90.0))


if __name__ == "__main__":
    x = grid()
    print(f"lambda {LAMBDA*100:.4f} cm   travel {TRAVEL*100:.0f} cm   "
          f"calibration {KHZ:.4g} kHz/unit")
    for g in (10, 15, 20):
        print(f"  {g:>2} dBi  3 dB beamwidth {beamwidth_deg(g):>5.1f} deg")
    print("\nsanity: the note's own case, 20 dBi / 16 cm / boresight on axis")
    m = metrics([Horn(20, 0.0)])
    print(f"  mean {m['mean_khz']:.2f} kHz   RMS {m['rms']*100:.1f}%  "
          f"(note: 11.80 kHz, 20.9%)")
