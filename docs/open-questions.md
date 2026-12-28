# Open questions and next actions

Ordered by how much they block. Items 1–6 have to be answered before anything can
be ordered; the rest change numbers but not decisions.

## Blocking

**1. State the required π time.**
This is the one number the whole chain hangs on, and it chooses between two
different builds: **77 µs at 1.09 W accepted per horn** (2.56 W at the amplifier,
5.10 W with headroom — the 10 W Qubig covers it twice over) and **40 µs at 4.36 W**
(10.22 W out, **20.39 W with headroom, which no quoted amplifier covers**).
$\Omega \propto \sqrt{P}$, so every halving of the π time costs 4× the power. The
target also has to be met *after* a composite sequence has tripled the pulse
length. `horn-array/scripts/power_budget.py` turns any target into watts, so this
is parameterised rather than blocked — but which row to buy is a decision nobody
has recorded.
→ [drive-chain.md](drive-chain.md#the-amplifier-is-the-open-item)

**2. Give the minimum horn height above the travel.**
The height scan is **monotonic — lower is strictly better** (9.86 kHz at 4 cm
against 4.30 kHz at 20 cm, both at a 10% spread ceiling), so there is no optimum
for the model to find. The mount height is set by mechanical clearance alone, and
the station along the travel and the aim point follow from it. This is a CAD
question, not a modelling one.
→ [horn-array/docs/findings.md](../horn-array/docs/findings.md#6-where-to-put-them-given-a-minimum-height)

**3. Put 9.192642456 GHz in the drive spec**, not 9.192631770 GHz.
The second-order Zeeman shift at 5 G is 427.45 Hz/G² × 25 G² = **+10.69 kHz**,
which is **1.6× the Rabi frequency** in this geometry. No composite pulse absorbs
a static detuning — SCROFULOUS is about 4× *worse* than a bare pulse against one —
so this belongs in the synthesizer setting from the start.

**4. Specify the bias-coil supply at ~1 part in 10³.**
At 5 G the slope is dν/dB = **4.274 kHz/G**, five times the slope at 1 G. 1 mG of
drift is negligible (0.0013 rad), but **10 mG is already 2.6× the phase-noise
term** and **100 mG is 0.1309 rad — the whole gain a composite pulse buys**. No
note states a stability requirement for the coil supply.

**5. Measure the coherence time across the transport, and state the transport
time.** These are the two ceilings on pulse length, and the only things that can
say whether SCROFULOUS at 230 µs or BB1 at 383 µs is affordable. Related, and
unanswered: **does the gate happen while the array is parked or while it is
moving?** The entire composite-pulse argument assumes the amplitude error is
static across the pulse, which is true of an atom's position only when parked.

**6. Confirm the mounting geometry and the roll of each horn.**
Both horns above the travel, at the upper-left and upper-right corners of the
side view, station ±12 cm and height 8 cm; B₀ out of that plane at 5 G; each horn
rolled so its microwave B field also points out of the plane — for WR-90, the
**broad wall standing vertical**. Then the polarization projection is exactly
1.0000 at every atom, with no position dependence, and it drops out of the error
budget entirely. **Get the roll wrong by 90° and the projection is exactly 0.**

## Changes the numbers

**7. Re-do the field model in the near field, or bound the error.**
Every candidate is inside its own Rayleigh distance at these standoffs, the
20 dBi horn by 7× (far field starts at ~120 cm; its reactive near field alone
reaches 17.9 cm, past the 16 cm standoff). The 20.9% and the optimal-tilt table
are far-field extrapolations. Either run an aperture-field / Fresnel calculation,
or state a bound on how far off the far-field pattern is at 0.2 of the Rayleigh
distance.
→ [horn-geometry.md](horn-geometry.md#the-array-sits-in-the-near-field-where-the-model-does-not-hold)

**8. Fix the standoff the two pages disagree on: 16 cm or 10.1 in?**
The simulation tables assume 16 cm from the centre of travel; the 07/02/26
visual-intuition section assumes ~10.1 in (25.65 cm) from the shim-coil
constraint, and reads its final answer off that column. All absolute Rabi numbers
belong to the 16 cm case, and this review's calibration is anchored to it.
→ [horn-geometry.md](horn-geometry.md#the-two-pages-assume-different-standoffs)

**9. Measure the delivered power at each horn.**
Sequential driving assumes both horns are calibrated to the same accepted power
and that the switch settles fast against the pulse. An imbalance between them
re-introduces exactly the first-order term the arithmetic mean was cancelling —
which is the whole reason the pair is worth building. A directional coupler and
power monitor per chain is how this stops being an assumption (item 11).

**10. Check the EOM-drive / qubit-drive frequency coincidence.**
The repump EOM sideband at "9.2 GHz" *is* 9.192631770 GHz — the qubit frequency.
Plan shielding and sequencing (is the EOM drive on during the gate?) before
building it.
→ [drive-chain.md](drive-chain.md#the-two-op-items-on-the-same-page)

**11. Add the missing chain blocks before ordering:** SMA→WR-90 transition,
isolator between PA and horn, directional coupler + power monitor (this is how
$P_\mathrm{acc}$ stops being an assumption), the **SPDT switch** that alternates
the two horns, and a stated clock-distribution scheme for AWG + synth +
sequencer — I/Q phase coherence across a composite pulse depends on it.

**12. Put the glass cell and chamber in the model.** A dielectric wall and
surrounding metal at 9.2 GHz reflect and form standing waves; this is the part of
the "real Rabi can be lower" caveat that a free-space pattern cannot capture, and
an isolator protects the amplifier without protecting the field uniformity.

## Housekeeping

**13. Reconcile the L/W/H labelling for PE1WAN090-20SF** — the EM note reads
L 12.74 / W 4.724 / H 4.724, the OP note reads length 4.724 / width 4.724 /
height 12.72. Same part, transposed labels; fix before anyone sizes a mount.

**14. 25 dBi is in the beamwidth table and the appendix-2 waveguide study but
not in the candidate list or the simulation.** Probably moot — a narrower beam is
*worse* in this geometry, not better — but the omission looks accidental.

**15. Export the ~20 figures from the Notion pages into this repo.** They are
Notion attachments behind signed URLs and are the one part of the source notes
that could not be transcribed; several of the arguments (radial incidence, the
tilt plots, the visual-intuition renders) live entirely in them.
→ [source-notes/README.md](source-notes/README.md)

## Closed since the first pass

- **Does it have to be one horn?** No. Two 15 dBi horns above the travel, fired
  one at a time, give the same mean field as one of them at **7.9% spread instead
  of 14.3%**, for the same power — only one radiates at a time.
  → [horn-array/](../horn-array/)
- **Can the two horns share a source?** No. Separated along the travel they are
  never equidistant, so a coherent pair fringes at **48.3% RMS**; staying inside
  half a fringe needs both within 4.25° of vertical. A frequency offset large
  enough to average the fringes away is twice the Rabi frequency, so it detunes
  the drive. **Sequential firing is the only buildable scheme.**
- **Does the mechanical envelope or the 20 dBi horn give way?** Neither has to.
  No 20 dBi horn in the candidate list fits L < 11 / W < 4 / H < 3.5 in, and a
  20 dBi *pair* at the recommended mount is worse than a single 15 dBi horn
  (25.1% against 14.3%) because a 16.5° beam cannot cover an 11 cm travel. Two
  15 dBi horns fit with room to spare.
- **Which way does B₀ point, and does polarization belong in the budget?**
  Out of the side-view plane, 5 G. Every **k** lies in that plane, so rolling each
  horn puts B_mw exactly along B₀ at every atom: projection **1.0000**, no
  position dependence, **not a budget term** — a mounting instruction instead
  (item 6).
- **How much can composite pulses absorb?** Simulated rather than estimated
  (`scripts/composite_pulse.py`). At this geometry's own ε profile the worst atom
  goes from 8.55e−2 to **5.63e−3 on the gate measure** (15×) and 6.24e−4 on the
  population measure (137×), for 3× the pulse length. Measured gate scaling
  ε² → ε⁴ → ε⁶ for bare → SCROFULOUS → BB1, fitted. **It does not help against
  detuning** (item 3).
