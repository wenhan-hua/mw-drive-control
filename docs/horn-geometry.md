# Horn choice and placement — review

Reviews [source-notes/2026-06-26-em-horn-simulation.md](source-notes/2026-06-26-em-horn-simulation.md),
with the horn tables from the OP-plan note folded in.

## What the problem actually is

A transverse microwave gate is driven on a Cs array that is **transported 11 cm**.
The gate's Rabi frequency follows the microwave magnetic field, so every
variation in field across the travel is a **systematic amplitude error** on the
gate. The region of interest is 11 cm (travel) × 1 mm (array width) — so the
array width is negligible and the problem is essentially **one-dimensional**: how
flat is the field along an 11 cm line, and how strong is it.

Three placements were considered: propagation **along** the cell (0° tilt),
**radial** side incidence (90°), and a **tilt** between them. The tilt scan
subsumes the other two as its endpoints, so there is really one parameter pair:
**(standoff distance, tilt angle)**, plus the choice of gain.

## What the simulation establishes

**1. In the along-cell geometry, gain buys field strength and nothing else.**
Mean Ω/2π goes 3.72 → 6.62 → 11.8 kHz from 10 to 20 dBi while RMS variation
stays pinned at 20.9%. This is the note's own headline and it is correct.

**2. The optimal tilt is not 0°, and it moves with distance.**

| Horn | 10.1 in | 12 in | 14 in | 16 in | 18 in | 20 in |
|---|---|---|---|---|---|---|
| 10 dBi | 90° | 90° | 90° | 90° | 90° | 90° |
| 15 dBi | 72° | 90° | 90° | 90° | 90° | 90° |
| 20 dBi | 30° | 34° | 38° | 42° | 46° | 51° |

**3. The mechanism for (2) is right.** Two effects compete — a range effect
(1/r from near edge to far edge of the travel, worst along the cell) and a
beam-angle effect (the travel swept across the beam pattern, worst radially) —
and a moderate tilt balances them. The 10 and 15 dBi rows saturating at 90° is
the beam-angle effect vanishing: their beams (47° and 29° at 3 dB) are wide
enough that 11 cm never leaves the flat top, so only the range effect is left
and the geometry that minimizes it wins outright.

## Where the review disagrees with the notes

### The 20.9% is the standoff distance, not the simulation

At 0° tilt every point of the travel sits near the beam axis, so
$P_\mathrm{ang}\approx 1$ throughout and the only variation left is
$\Omega \propto 1/r$ with $r = 16 \pm 5.5$ cm. Evaluating that pure geometric
model ([outputs/geometry-check.txt](../outputs/geometry-check.txt)):

| Standoff | RMS(Ω)/mean at 0° tilt | edge-to-edge |
|---|---|---|
| 16 cm (simulation assumption) | **20.9%** | 0.49× |
| 25.65 cm (= 10.1 in) | **12.6%** | 0.65× |

The first row reproduces the simulated number to the digit. So the gain
independence is not a finding — it is **true by construction** at 0° tilt, and
the figure 20.9% is a property of the 16 cm standoff alone.

The useful consequence is the second row, which the notes do not state: **backing
the horn off to 10.1 in cuts along-cell non-uniformity from 20.9% to 12.6%** —
nearly in half — at the cost of 0.62× in Rabi frequency. That is a real knob and
it is cheaper than changing horns.

### The array sits in the near field, where the model does not hold

The simulation uses the far-field pattern
$S = P_\mathrm{acc} G P_\mathrm{ang}(\theta)/4\pi r^2$. That is valid beyond the
Rayleigh distance $2D^2/\lambda$, with $\lambda = 3.26$ cm at 9.1926 GHz. Using
the apertures from the note's own table:

| Horn | aperture | D (diag) | far field starts | at 16 cm | at 10.1 in |
|---|---|---|---|---|---|
| PE9856B/SF-10 (10 dBi) | 1.6 × 1.3 in \* | 5.2 cm | 17 cm | **near** | far |
| PEWAN090-15ELSF (15 dBi) | 2.5 × 1.8 in | 7.8 cm | 38 cm | **near** | **near** |
| PEWAN090-20ELSF (20 dBi) | 4.4 × 3.3 in | 14.0 cm | 120 cm | **near** | **near** |

\* the note gives only an overall length for the 10 dBi horn; this is the standard
WR-90 10 dBi mouth, assumed.

**Every candidate is inside its own far field at the distances being considered,
and the 20 dBi horn — the one being selected — is worst by a factor of 7.** Its
reactive near field alone reaches 17.9 cm, i.e. past the 16 cm standoff the
simulation assumed.

This does not make the work wrong, and the note does list "near-field structure"
among its caveats. But it does mean the two quantitative outputs — the 20.9% and
the optimal-tilt table — are **far-field extrapolations into a regime where the
aperture has not yet collapsed into a point source**. In the near field the
on-axis field oscillates rather than falling as 1/r, and the effective pattern is
broader than the far-field one. The direction of the error is predictable: the
real non-uniformity of the high-gain horn at short standoff is **not** the smooth
1/r curve the model assumes, so 20 dBi at 30° is the configuration the model is
least able to defend.

### The selected horn does not fit the stated envelope

The constraints are L < 11 in (incl. SMA), W < 4 in, H < 3.5 in. Checked against
the note's own dimensions:

| Horn | L | W | H | verdict |
|---|---|---|---|---|
| PE1WAN090-20SF | 12.74 | 4.724 | 4.724 | exceeds L, W, H |
| PE9856B-20 / FM9856B-20 | 10.06 | 4.94 | 3.74 | exceeds W, H (and has no SMA) |
| **PEWAN090-20ELSF** | **11.25** | **4.4** | 3.3 | **exceeds L and W** |
| PEWAN090-15ELSF | 5.2 | 2.5 | 1.8 | PASS |

PEWAN090-20ELSF is marked *"this should work — most promising"* in the candidate
table but **NEAR-MISS** in the simulation table a few sections later, and it does
in fact violate two of the three limits. Those two cells contradict each other
and the "most promising" one is the wrong reading. **No 20 dBi horn in the list
fits the envelope** — so "20 dBi at ~30°" is currently a conclusion without a
part behind it, unless the envelope itself is revisited.

Note also that the two pages disagree on how PE1WAN090-20SF is oriented: the EM
note reads L 12.74 / W 4.724 / H 4.724, the OP note reads length 4.724 / width
4.724 / **height 12.72**. The 12.7 in figure is the axial length either way, but
the L/W/H labelling should be fixed before anyone sizes a mount from it.

### The two pages assume different standoffs

The simulation tables assume **16 cm** from the centre of travel. The 07/02/26
"visual intuition" section assumes **~10.1 in = 25.65 cm**, from the glass-cell
centre to the shim-coil centre, and reads the final answer (20 dBi, ~30°) off the
10.1 in column. Those are different geometries by a factor of 1.6, and all the
absolute Rabi numbers belong to the first one. Rescaled by the model's own
$\Omega \propto 1/r$:

| Horn | Ω/2π at 16 cm | Ω/2π at 10.1 in | π time at 10.1 in |
|---|---|---|---|
| 10 dBi | 3.72 kHz | 2.32 kHz | 215 µs |
| 15 dBi | 6.62 kHz | 4.13 kHz | 121 µs |
| 20 dBi | 11.8 kHz | **7.36 kHz** | **68 µs** |

So the headline "11.8 kHz" is ~7.4 kHz at the distance actually being planned
for — and that is still the optimistic far-field value.

### The uniformity metric ignores polarization — which turns out not to matter, for a reason worth stating

The Cs clock transition $|3,0\rangle \leftrightarrow |4,0\rangle$ has
$\Delta m_F = 0$ and needs $\mathbf{B}_\mathrm{mw} \parallel \mathbf{B}_0$. The
note raises this for radial incidence, correctly, but the metric driving the tilt
scan is RMS of **intensity**, and the Rabi conversion is explicitly an "idealized
π-polarized coupling estimate". In general, tilt is precisely the knob that
changes the angle between $\mathbf{B}_\mathrm{mw}$ and $\mathbf{B}_0$ across the
travel, so a tilt that minimizes intensity RMS can be worsening the projection at
the same time.

**In the geometry that was eventually confirmed, the projection is exactly 1 and
the note's metric is the right one after all.** Every horn and every atom lies in
the side-view plane, so every propagation vector $\mathbf{k}$ lies in it; $B_0$ is
perpendicular to that plane; a linearly polarized horn's $\mathbf{B}_\mathrm{mw}$
is perpendicular to its own $\mathbf{k}$; so rolling each horn until
$\mathbf{B}_\mathrm{mw}$ points out of the plane puts it exactly along $B_0$ at
every atom, at every angle, with **no position dependence at all**. Projection =
1.0000 everywhere. That makes it a **mounting instruction** — for WR-90, the broad
wall of the guide stands vertical in the side view — and not a term in the error
budget. A 90° roll error makes the projection exactly 0, so it is cheap to specify
and expensive to discover.
→ [horn-array/docs/findings.md](../horn-array/docs/findings.md#what-b-0--5-g-decides)

### Smaller gaps

- **The assumed input power is never stated.** The absolute Rabi frequencies depend on $P_\mathrm{acc}$, and $\Omega \propto \sqrt{P_\mathrm{acc}}$ — so the whole table shifts with one unstated number. It should be quoted together with the power budget (PA output − cable and connector loss − horn mismatch), which also decides whether 10 W or 12 W is the right amplifier.
- **25 dBi appears in the beamwidth table but nowhere else** — not in the candidate list, not in the simulation. Given that the envelope already fails at 20 dBi it is probably moot, but the appendix-2 waveguide study does include a 25 dBi-sized mouth, so the omission looks accidental.
- **The glass cell itself is not in the model.** A dielectric wall at ~9.2 GHz reflects and forms standing waves inside the chamber; so does the metal around it. This is the other half of the "real Rabi can be lower" caveat, and it is the part that a free-space pattern cannot capture at all.
- **Appendix 2's conclusion is sound and worth keeping**: spreading is set by mouth size, so a straight WR-90 guide of the same aperture behaves like the horn just outside the mouth. If the envelope is the binding constraint, an open-ended guide or a short flare is the natural fallback, and it should be costed.

## Where this leaves the horn decision

| | 10 dBi | 15 dBi | 20 dBi |
|---|---|---|---|
| fits the envelope | yes | **yes** | no (L and W) |
| far field at 10.1 in | yes | no (38 cm) | no (120 cm) |
| Ω/2π at 10.1 in, 0° (model) | 2.3 kHz | 4.1 kHz | 7.4 kHz |
| optimal tilt at 10.1 in | 90° | 72° | 30° |
| optical access cost | low | low | high |

The notes' landing point is 20 dBi at ~30°. On this review it is the **least
defensible** of the three: it is the only one that breaks the mechanical
envelope, and it is the one whose simulated numbers rest furthest outside the
model's domain of validity. **PEWAN090-15ELSF is the one candidate that fits
every stated constraint** — which is why the recommendation is **two of it**.

Both mount above the travel, at the upper-left and upper-right corners of the
side view (station ±12 cm, height 8 cm), and are **fired one at a time**. That
gives 6.54 kHz at **7.9% spread** against the notes' 11.80 kHz at 20.9%: slower,
but 2.6× flatter, out of parts that fit, and with the residual then handled by a
composite pulse rather than by geometry. Why a coherent pair is not available
here, and why sequential firing is, is worked out in
[horn-array/](../horn-array/); what the composite pulse is worth is in
[drive-chain.md](drive-chain.md).

That is a recommendation, not a conclusion: it turns on the required π time,
which decides between 77 µs at 1.1 W and 40 µs at 20 W, and on the minimum horn
height, which the model cannot know. See
[open-questions.md](open-questions.md).
