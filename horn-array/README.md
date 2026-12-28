# horn-array — where the horns go, how they are driven, and what power they need

**Sub-project of [mw-drive-control](../README.md).** Status: 🟡 open — a model
with an answer, waiting on two inputs nobody has written down.

The horn study in `06.26.26 | EM intensity simulation on various MW horn config`
ends on a 20 dBi horn that does not fit the stated envelope. This asks the
question that note didn't: **does it have to be one horn?**

Short answer: no — but the reason two horns help is not the obvious one.

## The geometry, stated once

Everything here is drawn **from the side**. The transport runs left-to-right
across that picture, 11 cm long. The horns can only be mounted **above** it, so
the two available positions are the **upper-left and upper-right corners** —
separated *along* the travel, both standing off it vertically. They do not flank
the travel transversely, and the array is at most two horns.

**B₀ points out of that plane, at 5 gauss.** That single fact settles four things
([section 4](#4-what-b-0--5-g-decides)), including one that used to be an error
term.

```
        upper left                                    upper right
        (−12, 8) cm                                   (+12, 8) cm
            ◣ ╲                                       ╱ ◢
               ╲        B₀ = 5 G ⊙ out of page      ╱
                 ╲                                ╱
                   ╲                            ╱
      ───────────────•──•──•──•──•──•──•──•───────────────
                     ├──────── 11 cm ────────┤
                        transport, x = 0 at centre
```

| | field at the atoms | spread across the travel | π time | power / horn | fits |
|---|---|---|---|---|---|
| **A** 1 × 20 dBi, down the travel axis, 16 cm (the notes) | 11.80 kHz | 20.9% | 42 µs | ~1.1 W | ❌ over on L and W |
| 1 × 15 dBi, directly above the centre, 16 cm up | 5.17 kHz | 18.8% | 97 µs | ~1.1 W | ✅ yes |
| 1 × 15 dBi, one upper corner only, (12, 8) cm | 6.54 kHz | 14.3% | 77 µs | ~1.1 W | ✅ yes |
| **B** 2 × 15 dBi, both corners, **sequential** | **6.54 kHz** | **7.9%** | **77 µs** | **~1.1 W** | ✅ yes |
| the same pair driven **coherently** | 8.24 kHz | ❌ 48.3% | 61 µs | ~1.1 W | ✅ yes |
| 2 × 20 dBi, both corners, sequential | 9.71 kHz | ❌ 25.1% | 51 µs | ~1.1 W | ❌ no part fits |

**The recommendation is B**: two `PEWAN090-15ELSF` at station ±12 cm, height 8 cm,
**fired one at a time**. It is *not* faster than the notes' configuration — 77 µs
against 42 µs — and that is the honest cost of a geometry whose parts exist. What
it buys is **2.6× less field spread**, which is where the gate error lives.

Every number above is printed by [`scripts/side_view.py`](scripts/side_view.py)
into [`outputs/side-view.txt`](outputs/side-view.txt), next to the configuration
that produced it.

## Start here

| If you want | Read |
|---|---|
| the reasoning, in order | [`docs/findings.md`](docs/findings.md) |
| every number, with its configuration | [`outputs/side-view.txt`](outputs/side-view.txt) |
| what power it needs, and why more is better | [`outputs/power-budget.txt`](outputs/power-budget.txt) |
| the superseded transverse-geometry scan | [`outputs/sweep.txt`](outputs/sweep.txt) |
| the physics and what is approximated | [`scripts/array_model.py`](scripts/array_model.py) docstring |
| the two things blocking all of it | [the open inputs](#the-two-inputs-that-decide-this) |

## The four results worth knowing

### 1. A coherent pair does not exist in this geometry

The appealing argument for two horns is that if both are the same distance from
every atom, one synthesizer drives them in phase, their fields add in
**amplitude** rather than power, and two horns beat one horn at twice the power —
3 dB of amplifier for free. **That argument does not survive this geometry.** Two
horns separated *along* the travel are never equidistant from any atom, so the
path difference sweeps across the array:

| station | height | from vertical | path difference | fringes across | fringe period in x |
|---:|---:|---:|---:|---:|---:|
| 15.0 cm | 5.5 cm | 69.9° | 20.50 cm | 6.28 | 1.74 cm |
| 13.9 cm | 8.0 cm | 60.1° | 18.77 cm | 5.76 | 1.88 cm |
| 11.3 cm | 11.3 cm | 45.0° | 15.09 cm | 4.63 | 2.31 cm |
| 8.0 cm | 13.9 cm | 29.9° | 10.51 cm | 3.22 | 3.27 cm |
| 4.1 cm | 15.5 cm | 14.8° | 5.34 cm | 1.64 | 6.38 cm |
| 0.0 cm | 16.0 cm | 0.0° | 0 | 0 | ∞ |

Keeping the whole travel inside *half* a fringe needs both horns within
**arcsin(λ / 4 × 11 cm) = 4.25° of vertical** — which is to say, in the same
place. So the free 3 dB is not available at any usable separation, and the
amplitude-addition argument does not apply here at all.

> An earlier version of this sub-project assumed the horns flanked the travel
> transversely, where a common x-station *does* make them equidistant and the
> ring rule holds. That geometry is not available: the horns must be above. The
> scan built on it is kept in [`outputs/sweep.txt`](outputs/sweep.txt) for the
> angle and beamwidth numbers, but its two-horn conclusion is superseded.

### 2. Of the three ways to drive two horns, one is buildable

2 × 15 dBi at station ±11.3 cm, height 11.3 cm, across the travel:

| how they are driven | mean | spread | min / max |
|---|---:|---:|---:|
| **coherent** — one source, split two ways | 7.62 kHz | ❌ 43.7% | 0.62 / 12.75 kHz |
| **cw-separate** — two sources, frequency-offset | 8.10 kHz | 10.3% | 6.22 / 9.01 kHz |
| **sequential** — one horn at a time | 5.71 kHz | ✅ 10.4% | 4.39 / 6.37 kHz |

- **Coherent is unusable** — the fringes *are* the spread.
- **CW-separate is not available either.** Averaging the cross term away needs
  the two sources offset by much more than 1/T = 25 kHz, and 25 kHz is already
  twice the Rabi frequency, so the offset that kills the fringes also takes the
  drive off resonance. Two nominally *identical* sources are worse still: their
  relative phase drifts between shots, the fringe pattern moves with it, and the
  error stops being calibratable.
- **Sequential works and needs nothing new** — the switch is already in the
  chain. Only one horn radiates at a time, so there is no cross term, and
  because *rotation angles* add, the effective rate is the plain arithmetic
  **mean** of the two single-horn rates.

> **Fire them one at a time.** It is the only scheme that survives the geometry,
> and it is also the one with the lowest spread.

### 3. A mean of two profiles is flat; a quadrature sum is not

The near end of the travel is close to the right-hand horn and far from the
left-hand one; the far end is the reverse. Write the two rates as `Ω(1 + u)` and
`Ω(1 − u)`:

```
mean         = Ω                       exactly, for any u
quadrature   = Ω·√2·√(1 + u²)          keeps the second order
```

The first-order imbalance **cancels identically** in the mean. Two profiles that
lean opposite ways average flat — which is why sequencing, and not either
simultaneous scheme, is what buys uniformity:

| | mean | spread |
|---|---:|---:|
| one horn alone | 5.71 kHz | 13.3% |
| the sequential pair | 5.71 kHz | **10.4%** |

Note what did **not** change: the mean field. **Sequencing buys uniformity, not
field.** Field comes from power, and the pair costs the same power as one horn
because only one is on at a time — the amplifier still sees a single horn's load.

### 4. What B₀ = 5 G decides

**a) Polarization stops being a question.** Every horn and every atom lies in one
plane — the side view — so every propagation vector **k** lies in that plane.
B₀ is perpendicular to it. A linearly polarized horn radiates its microwave
magnetic field perpendicular to its own **k**, and one of the two directions
perpendicular to an in-plane **k** is *out of the plane*. So roll each horn until
its microwave B field points out of the page and it is exactly along B₀ — for
every atom, at every horn angle, with no position dependence whatsoever.
**Projection = 1.0000 everywhere, by construction**, so it contributes nothing to
the spread and is **not a term in the error budget**.

> **Mounting instruction:** the horn's E-plane lies *in* the side view. For WR-90
> that means the **broad wall of the guide stands vertical** in this picture and
> the narrow wall lies horizontal. Get the roll wrong by 90° and the projection
> is exactly 0, not 1.

**b) The drive frequency is not where it is written down.** Second-order Zeeman
shift = 427.45 Hz/G² × 25 G² = **+10.69 kHz**, so the synthesizer sits at
**9.192642456 GHz**, not at the bare 9.192631770 GHz. That offset is **1.6× the
Rabi frequency** — most of a Rabi period, not a detail, and no composite pulse
absorbs it.

**c) The coil supply needs a specification nothing states.** dν/dB = **4.274
kHz/G** at 5 G, five times the slope at 1 G:

| drift | detuning | Δ/Ω | angle error |
|---:|---:|---:|---:|
| 1 mG | 4.27 Hz | 6.55e−4 | 0.0013 rad |
| 10 mG | 42.7 Hz | 6.55e−3 | 0.0131 rad |
| 100 mG | 427 Hz | 6.55e−2 | ❌ 0.1309 rad |
| 1000 mG | 4275 Hz | 6.55e−1 | ❌ 1.31 rad |

1 mG is ordinary mains pickup and negligible. But 10 mG is already **2.6× the
phase-noise term**, and 100 mG is the same size as the residual a composite pulse
leaves — it would undo the entire correction. **The supply has to hold roughly
1 part in 10³**, not 1 part in 10².

**d) Why run a bias this large at all.** The m_F = ±1 lines move at 700 kHz/G, so
at 5 G they sit **3.50 MHz away, 536× the Rabi frequency**, and off-resonant
leakage goes as (Ω/2Δ)² = **8.7e−7**. At 0.5 G it would be 350 kHz away and the
leakage 8.7e−5 — the same order as the composite-pulse residual. 5 G is doing
real work, not just naming a quantization axis.

## Where to put them, given a minimum height

How far the horns must clear the travel is a mechanical question this model
cannot answer, so **height is the input, not the output**. For each height the
station along the travel is scanned 2–24 cm and the common aim point ±6 cm,
maximising the mean field subject to a 10% spread ceiling:

| height | station | aim | slant R | mean | spread | π time |
|---:|---:|---:|---:|---:|---:|---:|
| 4 cm | 8.0 | +2.5 | 8.9 cm | 9.86 kHz | 9.2% | 51 µs |
| 6 cm | 9.0 | +2.0 | 10.8 cm | 8.14 kHz | 9.9% | 61 µs |
| **8 cm** | **9.5** | **+2.0** | **12.4 cm** | **7.01 kHz** | **9.6%** | **71 µs** |
| 10 cm | 9.5 | +2.0 | 13.8 cm | 6.24 kHz | 10.0% | 80 µs |
| 12 cm | 9.5 | +2.0 | 15.3 cm | 5.64 kHz | 9.7% | 89 µs |
| 16 cm | 9.0 | +1.5 | 18.4 cm | 4.84 kHz | 9.8% | 103 µs |
| 20 cm | 7.0 | +0.5 | 21.2 cm | 4.30 kHz | 9.9% | 116 µs |

**The scan is monotonic: lower is strictly better.** So the mount height is set
by mechanical clearance and nothing else, and station and aim follow from it.
The recommendation quotes (12, 8) cm rather than the scan's (9.5, 8) because it
is the configuration the parent project's figures are drawn at; the difference is
6.54 kHz at 7.9% against 7.01 kHz at 9.6%, and either is defensible.

A 20 dBi pair looks better in this table — 9.38 kHz at 8 cm — but only because the
scan is free to push it out to a 15 cm station and 17 cm slant, where no part fits
the envelope. Held at the same (12, 8) cm as the recommendation, its 16.5° beam is
too narrow for an 11 cm travel and the spread goes to **25.1%**, worse than a
single 15 dBi horn. Narrower is not better once the mount is fixed.

## Power, at the recommended geometry

| accepted / horn | amp output, +3.7 dB | with 3 dB headroom | Ω/2π | π time |
|---:|---:|---:|---:|---:|
| 0.27 W | 0.63 W | 1.26 W | 3.25 kHz | 154 µs |
| **1.09 W** | **2.56 W** | **5.10 W** | **6.54 kHz** | **77 µs** |
| 4.36 W | 10.22 W | ❌ 20.39 W | 13.07 kHz | 38 µs |
| 9.81 W | 23.00 W | ❌ 45.88 W | 19.61 kHz | 26 µs |

Ω goes as √P, so every halving of the π time costs 4× the power. At 1.1 W the
10 W Qubig `QDA/QDB/QDX` covers the job twice over; getting back to the notes'
40 µs needs **20 W with headroom, which it does not cover** and the 2 W
`QPA2610` is nowhere near. **Either the π time target relaxes to ~75 µs, or the
amplifier gets bigger.** Deciding needs a required π time — and it has to be met
*after* a composite sequence has tripled it.

## The two inputs that decide this

1. **The required π time.** It chooses between 77 µs at 1.1 W (comfortable) and
   40 µs at 4.4 W (no quoted part covers it). Nothing in either note states one,
   so the power budget is currently inferred from the notes' own field rather
   than required by the experiment.
2. **The minimum horn height above the travel.** The height scan is monotonic,
   so the answer is "as low as the mechanics allow" — but how low that is, this
   model cannot know. Station and aim follow from it.

Both are questions for the bench and the CAD, not for the model.

## What is assumed

| | |
|---|---|
| Pattern | main lobe only, Gaussian, 3 dB width from `G ≈ 26000/w²` → 51° / 29° / 16° for 10 / 15 / 20 dBi. No sidelobes, no E/H asymmetry. Don't trust it past ~1.5 w. |
| Range | `1/r` far-field amplitude. Every candidate is inside its own Rayleigh distance at these standoffs, so this is an extrapolation — the same one the source note makes, kept so the comparison is like-for-like. |
| Power | **not stated in either note.** Absolute kHz is anchored to the note's own 20 dBi / 16 cm mean of 11.80 kHz, so it inherits whatever power that assumed. Ratios between configurations do not depend on it. |
| Resonance | **the drive is assumed exactly on resonance.** The detuning numbers in section 4c are coil *drift* alone; a static calibration offset, a missing Zeeman correction or an AC Stark shift would each add directly. This is the biggest unverified assumption here. |
| Mountings | two only: above the travel, at the upper-left and upper-right corners of the side view. |
| Polarization | each horn rolled so its B_mw points out of the side-view plane, giving projection exactly 1. A 90° roll error makes it exactly 0. |
| Sequencing | the switch settles fast against the pulse, and both horns are calibrated to the same delivered power. An imbalance re-introduces the first-order term the mean was cancelling. |
| Environment | the glass cell, chamber walls and coils are not in the model. A horn pointed into metal and glass has reflections this ignores. |
| Atoms | a line from −5.5 to +5.5 cm; the 1 mm ROI height is ignored. |

The 20.9% RMS of the notes' configuration is **not** fitted. The model is
calibrated on the mean field only, and the spread comes out at 20.9% for all
three gains independently — which is also why it is gain-independent in the note:
at θ = 0 every atom is within a few degrees of boresight and the only variation
left is 1/r. It is a property of the standoff, not of the horn.

## Layout

```
scripts/array_model.py    geometry, pattern, phase, polarization, calibration
scripts/side_view.py      the side-view geometry: how two horns combine, why only
                          sequential is buildable, where to put them, what 5 G
                          decides, and the power at the answer
scripts/sweep.py          the superseded transverse scan, kept for its angle and
                          beamwidth numbers
scripts/power_budget.py   field -> watts -> which amplifier
outputs/side-view.txt     the current answer, with every configuration
outputs/sweep.txt         the superseded scan
outputs/power-budget.txt  the power chain, with its assumptions
docs/findings.md          the reasoning in order
```

Run it:

```bash
cd scripts && python side_view.py > ../outputs/side-view.txt
cd scripts && python power_budget.py > ../outputs/power-budget.txt
```

Needs numpy and nothing else.

## Scope

This covers **where the horns go, how they are driven, and what power they
need**. The synthesizer, I/Q and amplifier chain, the composite-pulse simulation
and the gate error budget are in the parent project
[mw-drive-control](../README.md).
