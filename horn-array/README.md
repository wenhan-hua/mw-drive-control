# horn-array — where the horns go, and what power they need

**Sub-project of [mw-drive-control](../README.md).** Status: 🟡 open — a model
with an answer, waiting on one bench measurement.

The horn study in `06.26.26 | EM intensity simulation on various MW horn config`
ends on a 20 dBi horn that does not fit the stated envelope. This asks the
question that note didn't: **does it have to be one horn?**

Short answer: no, and it shouldn't be.

**Mechanical constraint**, which sets everything below: the horns mount to the
**left and to the right of the travel**, in the horizontal plane. Above and below
are not available, so **the array is at most two horns**.

| | field at the atoms | spread across the travel | π time | power / horn | fits |
|---|---|---|---|---|---|
| 1 × 20 dBi, θ = 0 (the notes) | 11.80 kHz | 20.9% | 42 µs | ~1.1 W | ❌ over on L and W |
| 1 × 15 dBi, one side only | 6.31 kHz | 14.8% | 79 µs | 3.94 W | ✅ yes |
| **2 × 15 dBi, left + right at 18°** | **12.61 kHz** | **14.8%** | **40 µs** | **0.99 W** | ✅ yes |
| 2 × 10 dBi, left + right at 30° | 7.15 kHz | 14.9% | 70 µs | 3.11 W | ✅ yes |

Two 15 dBi horns, one either side of the travel, beat the single 20 dBi horn on
field **and** on uniformity at the same time, out of parts that fit with room to
spare, on a quarter of the power each. Every number above is printed by
[`scripts/sweep.py`](scripts/sweep.py) into [`outputs/sweep.txt`](outputs/sweep.txt)
and [`scripts/power_budget.py`](scripts/power_budget.py) into
[`outputs/power-budget.txt`](outputs/power-budget.txt), next to the configuration
that produced it.

## Start here

| If you want | Read |
|---|---|
| the reasoning, in order | [`docs/findings.md`](docs/findings.md) |
| every number, with its configuration | [`outputs/sweep.txt`](outputs/sweep.txt) |
| what power it needs, and why more is better | [`outputs/power-budget.txt`](outputs/power-budget.txt) |
| how the 18° was chosen | [`outputs/sweep.txt`](outputs/sweep.txt), section 7 |
| the physics and what is approximated | [`scripts/array_model.py`](scripts/array_model.py) docstring |
| the one thing blocking all of it | [the open question](#the-one-measurement-that-decides-this) |

## The three results worth knowing

### 1. Horns in one transverse plane add in phase; horns at opposite ends don't

A horn's distance to an atom at `(x, 0, 0)` is

```
r(x) = √( (x − s)² + p² )        s = R cos θ   (position along the cell axis)
                                 p = R sin θ   (offset from the axis)
```

which depends on the horn through `(s, p)` and nothing else — not its gain, not
where it sits around the axis. So **any number of horns sharing one x-station
share `r(x)` exactly**, and one synthesizer feeding all of them adds
constructively at every atom. Call it a ring.

Break that rule and it is not a small penalty. Two horns at each end of the
travel, 15 dBi, 16 cm, one source, θ = 30°: the path difference sweeps ±9.4 cm
across the travel — 5.7 wavelengths — and the RMS goes to **45%** with 11
interior extrema. You cannot decorrelate them either: that needs a frequency
offset much larger than the Rabi frequency, which means driving the qubit off
resonance.

> **Put both horns in the same transverse plane**, one to the left of the travel
> and one to the right.

### 2. The array is worth 10·log₁₀(n) dB of amplifier

Horns on a common x-station add in **amplitude**, not in power:

| n horns at P each | field | one horn at n·P | array gain |
|---|---|---|---|
| 1 | 1.00× | 1.00× | 0 dB |
| **2** | **2.00×** | 1.41× | **3.0 dB** |

Two horns fed 1 W each put twice the field on the atoms that one of them would;
a single horn fed 2 W puts only 1.41×. At 9.2 GHz amplifier watts are the
expensive axis, so this is the cheapest 3 dB on the table — and in watts it is
the difference between 3.94 W and 0.99 W per horn.

### 3. The notes' uniformity metric is missing the polarization projection

The clock transition `|3,0⟩ ↔ |4,0⟩` is driven by the component of `B_mw` along
`B₀` (Δm_F = 0). `B_mw` is transverse to the propagation direction, so what
couples is fixed by geometry before any simulation runs:

| θ | B₀ along transport (any position) | B₀ vertical, horn above | B₀ vertical, horn beside |
|---|---|---|---|
| 0° | **0.000** | 1.000 | 1.000 |
| 30° | 0.500 | 0.866 | 1.000 |
| 60° | 0.866 | 0.500 | 1.000 |
| 90° | 1.000 | 0.000 | 1.000 |

That top-left `0.000` is not a small number — it is zero. And the projection
varies *across* the travel as well, because the horn's roll can only be set
once. With B₀ axial that variation is roughly **twice** the 1/r variation the
notes were optimising, and it is absent from their metric entirely.

## The one measurement that decides this

**Which way does B₀ point?** Neither source note says, and the answer changes
where the horns go:

- **B₀ vertical** → the two available positions, left and right of the travel in
  the horizontal plane, are exactly the good ones. The projection is then 1 at
  every atom, contributing no non-uniformity at all, and the notes' `|B|` metric
  is the right one after all. This is the lucky case, and the one assumed
  throughout.
- **B₀ along the transport** → position around the axis makes no difference, but
  every horn starts from sin θ, so the arrangement has to work at the largest
  angle the cell allows and still ends up weaker.

Both notes place the horn on or near the cell axis, which only works if B₀ is
*not* along the transport — so vertical is the likely case. That is an inference
from their own figures, not something either note states, and it is a
five-minute question at the bench rather than a modelling one.

## What is assumed

| | |
|---|---|
| Pattern | main lobe only, Gaussian, 3 dB width from `G ≈ 26000/w²` → 51° / 29° / 16° for 10 / 15 / 20 dBi. No sidelobes, no E/H asymmetry. Don't trust it past ~1.5 w. |
| Range | `1/r` far-field amplitude. Every candidate is inside its own Rayleigh distance at these standoffs, so this is an extrapolation — it is the same one the source note makes, kept so the comparison is like-for-like. |
| Power | **not stated in either note.** Absolute kHz here is anchored to the note's own 20 dBi / 16 cm mean of 11.80 kHz, so it inherits whatever power that assumed. Ratios between configurations do not depend on it. |
| Angle window | 15°–60° off the cell axis, as the cell geometry allows. |
| Mountings | two only: left and right of the travel, in the horizontal plane. |
| Power | computed from the field in `power_budget.py`, under the losses listed there. |
| Atoms | a line from −5.5 to +5.5 cm; the 1 mm ROI height is ignored. |

The 20.9% RMS is **not** fitted. The model is calibrated on the mean field only,
and the spread comes out at 20.9% for all three gains independently — which is
also the reason it is gain-independent in the note: at θ = 0 every atom is within
a few degrees of boresight and the only variation left is 1/r. It is a property
of the standoff, not of the horn.

## Layout

```
scripts/array_model.py    geometry, pattern, phase, polarization, calibration
scripts/sweep.py          the ten questions asked of it
scripts/power_budget.py   field -> watts -> which amplifier
outputs/sweep.txt         every number, with its configuration
outputs/power-budget.txt  the power chain, with its assumptions
docs/findings.md          the reasoning in order
```

Run it:

```bash
cd scripts && python sweep.py > ../outputs/sweep.txt
cd scripts && python power_budget.py > ../outputs/power-budget.txt
```

Needs numpy and nothing else.

## Scope

This covers **where the horns go and what power they need**. The synthesizer,
I/Q and amplifier chain, and the gate error budget, are in the parent project
[mw-drive-control](../README.md). Both still turn on one unresolved input: no
note states the π time the gate needs, so the target field is assumed rather
than required.
