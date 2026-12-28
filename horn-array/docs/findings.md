# Findings, in the order they were reached

Sections 0–2 are reproduced by `scripts/sweep.py` into `outputs/sweep.txt`;
sections 3–8 by `scripts/side_view.py` into `outputs/side-view.txt`, whose
section numbers they follow.

## 0. Why this project exists

`06.26.26 | EM intensity simulation on various MW horn config` scans one horn
over gain and tilt, finds 20.9% RMS field variation across the 11 cm travel at
every gain, and lands on `PEWAN090-20ELSF` (20 dBi) as "most promising" while
also marking it "NEAR-MISS" on the envelope. It is in fact over the stated
limits on two axes at once — 11.25 in long against L < 11, and 4.40 in wide
against W < 4 — and no 20 dBi horn in the note's own candidate list fits.

The note never asks whether it has to be one horn. That is the question here.

## 1. The model reproduces the note before it argues with it

Calibrating only the **mean** field to the note's 20 dBi / 16 cm figure of
11.80 kHz, the spread comes out at 20.9% — unfitted, and identical for 10, 15
and 20 dBi:

| horn | standoff | mean | RMS | edge/edge | π time |
|---|---|---|---|---|---|
| 10 dBi | 16 cm | 3.73 kHz | 20.9% | 2.05× | 134 µs |
| 15 dBi | 16 cm | 6.64 kHz | 20.9% | 2.05× | 75 µs |
| 20 dBi | 16 cm | 11.80 kHz | 20.9% | 2.05× | 42 µs |
| 20 dBi | 10.1 in | 7.17 kHz | 12.6% | 1.55× | 70 µs |

So the gain-independence in the note is not a finding about horns. At θ = 0
every atom sits within a few degrees of boresight, the angular pattern is flat
over the travel, and the only variation left is `1/r` with `r = R + x`. The
20.9% is a property of the **standoff**, and moving to 10.1 in cuts it to 12.6%
by itself.

## 2. The horn that is big enough to be a problem cannot be angled

RMS of |B|, one horn, boresight on the centre of travel, 16 cm:

| θ from the travel axis | 10 dBi | 15 dBi | 20 dBi |
|---|---|---|---|
| 15° | 19.4% | 18.2% | 15.7% |
| 30° | 15.8% | 13.8% | 18.6% |
| 45° | 12.0% | 13.2% | 30.6% |
| 60° | 9.2% | 15.7% | 40.4% |
| 90° | 7.3% | 18.8% | 48.7% |

The 10 dBi horn improves monotonically towards broadside — its 51° beam covers
11 cm of travel comfortably from the side, and turning it sideways removes the
`1/r` spread. The 20 dBi horn gets rapidly worse past ~20°: a 16.5° beam cannot
cover an 11 cm travel from anywhere but nearly end-on. **The horn that breaks
the envelope is also the one that cannot be moved off the axis**, which is what
removes it from contention for good.

> Sections 3 onward supersede an earlier version of this document that assumed
> the horns flanked the travel **transversely**, left and right in the
> horizontal plane. They do not: they mount **above**. Everything that followed
> from equidistance — the ring rule, amplitude addition, "3 dB of amplifier for
> free" — does not hold in the real geometry, and is replaced below. The
> transverse scan is kept in `outputs/sweep.txt` for its angle and beamwidth
> numbers, which are geometry-independent.

## 3. The real geometry, and why it kills the coherent pair

Look at the apparatus **from the side**: the transport runs left-to-right,
11 cm long, and the horns mount **above** it, at the upper-left and upper-right
corners. B₀ points out of that plane at 5 gauss.

Two horns separated *along* the travel are never equidistant from any atom, so
their path difference sweeps across the array. At 16 cm slant standoff:

| station | height | from vertical | path difference | fringes across | fringe period in x |
|---:|---:|---:|---:|---:|---:|
| 15.0 cm | 5.5 cm | 69.9° | 20.50 cm | 6.28 | 1.74 cm |
| 13.9 cm | 8.0 cm | 60.1° | 18.77 cm | 5.76 | 1.88 cm |
| 11.3 cm | 11.3 cm | 45.0° | 15.09 cm | 4.63 | 2.31 cm |
| 8.0 cm | 13.9 cm | 29.9° | 10.51 cm | 3.22 | 3.27 cm |
| 4.1 cm | 15.5 cm | 14.8° | 5.34 cm | 1.64 | 6.38 cm |
| 0.0 cm | 16.0 cm | 0.0° | 0 | 0 | ∞ |

Staying inside *half* a fringe across all 11 cm needs the horns within
**arcsin(λ / 4 × 11 cm) = 4.25° of vertical**, i.e. both in the same place. **A
coherent pair is not available at any usable separation**, and the
amplitude-addition argument does not apply to this geometry at all.

## 4. Three combination laws; only one is buildable

2 × 15 dBi at station ±11.3 cm, height 11.3 cm:

| how they are driven | mean | RMS | min / max |
|---|---:|---:|---:|
| coherent — one source, split | 7.62 kHz | 43.7% | 0.62 / 12.75 kHz |
| cw-separate — two sources, offset | 8.10 kHz | 10.3% | 6.22 / 9.01 kHz |
| **sequential — one horn at a time** | 5.71 kHz | **10.4%** | 4.39 / 6.37 kHz |

- **Coherent** is unusable: the fringes *are* the spread.
- **CW-separate** needs the two sources offset by much more than 1/T = 25 kHz to
  average the cross term away. 25 kHz is twice the Rabi frequency, so the offset
  that kills the fringes also takes the drive off resonance. Two nominally
  identical sources are worse still: their relative phase drifts between shots,
  so the fringe pattern moves and the error stops being calibratable.
- **Sequential** works and needs nothing new — the switch is already in the
  chain. Only one horn radiates at a time, so there is no cross term, and the
  **rotation angles add**: the effective rate is the arithmetic mean of the two
  single-horn rates.

## 5. Why a mean of two profiles is flat and a quadrature sum is not

The near end of the travel is close to the top-right horn and far from the
top-left one; the far end is the reverse. Write the two rates as `Ω(1 + u)` and
`Ω(1 − u)`: the **mean is `Ω` exactly, for any u**, while the quadrature sum is
`Ω√2·√(1 + u²)` and keeps the second order. Across the travel, 2 × 15 dBi at
(11.3, 11.3) cm:

| x (cm) | top-right | top-left | mean | quad sum |
|---:|---:|---:|---:|---:|
| −5.5 | 4.09 | 4.69 | 4.39 | 6.22 |
| −3.3 | 5.05 | 6.28 | 5.66 | 8.05 |
| −1.1 | 6.00 | 6.59 | 6.30 | 8.91 |
| 0.0 | 6.37 | 6.37 | 6.37 | 9.01 |
| +1.1 | 6.59 | 6.00 | 6.30 | 8.91 |
| +3.3 | 6.28 | 5.05 | 5.66 | 8.05 |
| +5.5 | 4.69 | 4.09 | 4.39 | 6.22 |

| | mean | RMS |
|---|---:|---:|
| one horn alone | 5.71 kHz | 13.3% |
| the sequential pair | 5.71 kHz | **10.4%** |

Note what did **not** change: the mean field. **Sequencing buys uniformity, not
field.** Field comes from power, and the pair costs the same power as one horn
because only one is on at a time.

## 6. Where to put them, given a minimum height

Clearance above the travel is a mechanical question this model cannot answer, so
height is the input. For each height the station is scanned 2–24 cm and the
common aim point ±6 cm, maximising mean field subject to a 10% spread ceiling.
15 dBi, sequential pair:

| height | station | aim | slant R | mean | RMS | π time |
|---:|---:|---:|---:|---:|---:|---:|
| 4 cm | 8.0 | +2.5 | 8.9 cm | 9.86 kHz | 9.2% | 51 µs |
| 6 cm | 9.0 | +2.0 | 10.8 cm | 8.14 kHz | 9.9% | 61 µs |
| 8 cm | 9.5 | +2.0 | 12.4 cm | 7.01 kHz | 9.6% | 71 µs |
| 10 cm | 9.5 | +2.0 | 13.8 cm | 6.24 kHz | 10.0% | 80 µs |
| 12 cm | 9.5 | +2.0 | 15.3 cm | 5.64 kHz | 9.7% | 89 µs |
| 16 cm | 9.0 | +1.5 | 18.4 cm | 4.84 kHz | 9.8% | 103 µs |
| 20 cm | 7.0 | +0.5 | 21.2 cm | 4.30 kHz | 9.9% | 116 µs |

**The scan is monotonic — lower is strictly better** — so there is no optimum to
find: the mount height is whatever the mechanics allow, and station and aim
follow from it. An earlier draft reported "18°" as an optimum; it was not one
then either (it was where a 15% ceiling happened to land), and in this geometry
the angle is not the free parameter at all.

## 7. The answer

| configuration | mean | RMS | π time | fits |
|---|---:|---:|---:|---|
| **A** 1 × 20 dBi, down the travel axis, 16 cm (the notes) | 11.80 kHz | 20.9% | 42 µs | ❌ L+W |
| 1 × 15 dBi, directly above the centre, 16 cm up | 5.17 kHz | 18.8% | 97 µs | ✅ |
| 1 × 15 dBi, one upper corner only, (12, 8) cm | 6.54 kHz | 14.3% | 77 µs | ✅ |
| **B** 2 × 15 dBi, both upper corners, **sequential** | **6.54 kHz** | **7.9%** | **77 µs** | ✅ |
| the same pair driven coherently | 8.24 kHz | 48.3% | 61 µs | ✅ |
| 2 × 20 dBi, both upper corners, sequential | 9.71 kHz | 25.1% | 51 µs | ❌ |

**Two `PEWAN090-15ELSF` at station ±12 cm, height 8 cm, fired one at a time.**
5.2 × 2.5 × 1.8 in each against limits of 11 × 4 × 3.5, so the envelope problem
dissolves rather than being argued with.

It is **not faster** than the notes' configuration — 77 µs against 42 µs. The
honest statement of the trade is: this geometry has parts that exist and 2.6×
less field spread, and it costs a factor of 1.8 in π time. A 20 dBi pair at the
same mount is worse than a *single* 15 dBi horn (25.1% against 14.3%), because a
16.5° beam is too narrow for an 11 cm travel — narrower is not better once the
mount is fixed.

### What B₀ = 5 G decides

**Polarization, which used to be an error term, is now a mounting instruction.**
Every horn and every atom lies in the side-view plane, so every **k** lies in
it; B₀ is perpendicular to it; a linearly polarized horn's B_mw is perpendicular
to its own **k**; so rolling each horn until B_mw points out of the page puts it
exactly along B₀ at every atom, at every angle, with no position dependence.
**Projection = 1.0000 everywhere, by construction** — it contributes nothing to
the spread and is not a budget term. For WR-90: the **broad wall stands
vertical** in the side view. A 90° roll error makes the projection exactly 0.

| consequence | number | why it matters |
|---|---|---|
| second-order Zeeman | +10.69 kHz | drive at **9.192642456 GHz**; the offset is 1.6× Ω |
| dν/dB at 5 G | 4.274 kHz/G | 100 mG of drift = 0.131 rad; supply needs ~1 part in 10³ |
| m_F = ±1 separation | 3.50 MHz = 536 Ω | leakage (Ω/2Δ)² = 8.7e−7; at 0.5 G it would be 8.7e−5 |

The last row is the answer to "why not use a smaller field and reduce the Zeeman
sensitivity": **5 G is doing real work on spectral isolation**, not just naming a
quantization axis.

### Power

| accepted / horn | amp output | with 3 dB | Ω/2π | π time |
|---:|---:|---:|---:|---:|
| 0.27 W | 0.63 W | 1.26 W | 3.25 kHz | 154 µs |
| **1.09 W** | **2.56 W** | **5.10 W** | **6.54 kHz** | **77 µs** |
| 4.36 W | 10.22 W | 20.39 W | 13.07 kHz | 38 µs |
| 9.81 W | 23.00 W | 45.88 W | 19.61 kHz | 26 µs |

Only one horn radiates at a time, so the amplifier sees one horn's load and the
pair costs no more power than a single horn. Getting back to ~40 µs needs about
4.4 W accepted — **20 W with headroom, which the 10 W Qubig does not cover**.
Either the π time target relaxes to ~75 µs at 1.1 W, or the amplifier gets
bigger. **This is the trade that needs a decision, and it needs the required π
time to make it.**

## 8. What this does not settle

1. **The required π time.** No note states it, so the power budget is
   parameterised rather than answered. It is also the input that decides whether
   a 3× longer composite sequence is affordable at all.
2. **The minimum horn height.** The height scan is monotonic, so the model's
   answer is "as low as the mechanics allow" — and how low that is, it cannot
   know.
3. **Resonance.** Every number here assumes the drive is exactly on resonance.
   The detuning table above is coil *drift* alone; a static calibration offset, a
   missing second-order Zeeman correction (10.69 kHz!), a synthesizer frequency
   error or an AC Stark shift from the trap would each add directly. This is the
   single biggest unverified assumption in the whole budget.
4. **The near field.** Every candidate sits inside its own Rayleigh distance —
   the 20 dBi horn by 7× — so the `1/r` amplitude law is an extrapolation. It is
   kept because the source note makes the same one, so the comparison is
   like-for-like; it is not kept because it is right.
5. **Mechanical access.** "Above the travel, at the upper corners" is a position
   on a drawing here. Whether the ports exist, and what they cost in optical
   access, is in neither note.
6. **Reflections and sequencing.** The glass cell, chamber walls and coils are
   not modelled, and sequential driving assumes the switch settles fast against
   the pulse and that both horns deliver the same power. An imbalance between
   them re-introduces exactly the first-order term the arithmetic mean was
   cancelling.
