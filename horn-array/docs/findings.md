# Findings, in the order they were reached

Every table here is reproduced by `scripts/sweep.py`; section numbers match the
sections it prints into `outputs/sweep.txt`.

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

## 2. The ring rule

Place a horn by its station along the cell axis and its offset from it:

```
s = R cos θ        p = R sin θ        r(x) = √((x − s)² + p²)
```

`r(x)` depends on the horn through `(s, p)` only. Two horns on the same
x-station therefore see the same `r(x)` at every atom, and one synthesizer
driving both adds constructively everywhere along the travel.

| arrangement | x-stations | one source? |
|---|---|---|
| 1 horn | 12.26 cm | yes |
| 2, above + below the cell | 12.26 cm | yes |
| 3 or 4, spaced around the axis | 12.26 cm | yes |
| 2 + 2 at opposite ends | −12.26, +12.26 cm | **no** |
| 2 at different angles | 10.28, 13.86 cm | **no** |

## 3. Breaking the ring rule is not a small penalty

2 + 2 at opposite ends, 15 dBi, 16 cm, one synthesizer:

| θ | coherent RMS | interior extrema | incoherent RMS |
|---|---|---|---|
| 15° | 41.5% | 13 | 2.6% |
| 30° | 45.4% | 11 | 3.9% |
| 45° | 43.7% | 9 | 10.3% |
| 60° | 56.1% | 7 | 15.0% |

At 30° the path difference between the two ends sweeps ±9.4 cm across the
travel — 5.7 wavelengths — so the two groups run through full constructive and
destructive cycles along the way.

**The incoherent column is not available.** Decorrelating two groups needs a
frequency offset much larger than the Rabi frequency; at 9.1926 GHz driving a
transition with Ω/2π ~ 10 kHz, that means driving it off resonance. Read the
coherent column.

## 4. On |B| alone, the angle optimum depends on gain

RMS of |B|, one x-station, boresight on the centre of travel, 16 cm:

| θ | 10 dBi | 15 dBi | 20 dBi |
|---|---|---|---|
| 15° | 19.4% | 18.2% | 15.7% |
| 30° | 15.8% | 13.8% | 18.6% |
| 45° | 12.0% | 13.2% | 30.6% |
| 60° | 9.2% | 15.7% | 40.4% |
| 90° | 7.3% | 18.8% | 48.7% |

The 10 dBi horn improves monotonically towards broadside — its 51° beam covers
11 cm of travel from the side comfortably, and turning it sideways removes the
`1/r` spread. The 20 dBi horn gets rapidly worse past ~20°: a 16° beam cannot
cover an 11 cm travel from anywhere but nearly end-on. **The horn that is big
enough to be a problem mechanically is also the one that cannot be angled.**

## 5. The projection is the term the notes left out

`B_mw` is transverse to the propagation direction, so the component along `B₀`
that drives Δm_F = 0 is fixed by geometry before any field simulation runs. At
the centre of travel, the best a horn can reach:

| θ | B₀ along transport (any position) | B₀ vertical, horn above | B₀ vertical, horn beside |
|---|---|---|---|
| 0° | **0.000** | 1.000 | 1.000 |
| 15° | 0.259 | 0.966 | 1.000 |
| 30° | 0.500 | 0.866 | 1.000 |
| 45° | 0.707 | 0.707 | 1.000 |
| 60° | 0.866 | 0.500 | 1.000 |
| 90° | 1.000 | 0.000 | 1.000 |

Two things follow.

**It can be zero.** A horn looking down the cell axis with B₀ along that axis
does not drive the transition at all. Both notes place the horn on or near the
axis, so either B₀ is not along the transport, or the configuration as drawn
does not work. The notes do not say which.

**It varies along the travel**, because the roll can be set only once. Scoring
the coupled field instead of |B|, 15 dBi at 16 cm:

| θ | field magnitude only | B₀ axial | B₀ vertical, beside |
|---|---|---|---|
| 15° | 18.2% | 38.0% | 18.2% |
| 30° | 13.8% | 29.1% | 13.8% |
| 45° | 13.2% | 22.2% | 13.2% |
| 60° | 15.7% | 19.8% | 15.7% |
| 90° | 18.8% | 20.2% | 18.8% |

With B₀ axial the projection roughly **doubles** the non-uniformity — it is the
dominant term, and it is not in the notes' metric. With B₀ vertical and the
horns beside the cell, `k` stays perpendicular to `B₀` everywhere along the
travel, the projection is exactly 1 at every atom, and the notes' `|B|` metric
turns out to be the right one after all.

## 6. Ask the question the other way round

Minimising RMS on its own has a degenerate answer: aim the beam far enough off
the atoms and they all sit in the same weak tail, which is perfectly uniform and
useless. (The first version of this scan did exactly that, and reported
"optimal" configurations at a sixth of the field.)

The real trade is **the most field reachable subject to an uniformity ceiling**.
One horn, 16 cm, B₀ vertical, scanned over θ ∈ 15–60° and aim ∈ ±15 cm:

| ceiling | horn | θ | aim | RMS | mean | π time |
|---|---|---|---|---|---|---|
| 20% | 20 dBi | 15.0° | +1 cm | 18.7% | 11.10 kHz | 45 µs |
| 15% | 15 dBi | 18.0° | −2 cm | 14.8% | 6.31 kHz | 79 µs |
| 15% | 20 dBi | 15.0° | −1 cm | 13.1% | 10.88 kHz | 46 µs |
| 10% | 15 dBi | 24.0° | −3 cm | 10.0% | 6.00 kHz | 83 µs |
| 5% | 15 dBi | 21.5° | −14 cm | 5.0% | 5.13 kHz | 98 µs |
| 5% | 20 dBi | — | — | not reachable in the window | | |

Aiming the boresight a few cm short of centre is worth real uniformity for
little field — the pattern rolloff on the near side partly cancels the `1/r`
rise. Past about −5 cm it starts costing field fast.

## 7. The answer

Each horn at the same power as the note's baseline, held to a 15% RMS ceiling,
B₀ vertical, 16 cm:

Only two mountings exist — left and right of the travel, in the horizontal
plane — so the array stops at two horns.

| configuration | θ | mean | RMS | π time | vs 11.8 kHz | fits |
|---|---|---|---|---|---|---|
| 1 × 15 dBi, one side | 18° | 6.31 kHz | 14.8% | 79 µs | 0.53× | ✅ |
| **2 × 15 dBi, left + right** | **18°** | **12.61 kHz** | **14.8%** | **40 µs** | **1.07×** | ✅ |
| 1 × 10 dBi, one side | 29.5° | 3.57 kHz | 14.9% | 140 µs | 0.30× | ✅ |
| 2 × 10 dBi, left + right | 29.5° | 7.15 kHz | 14.9% | 70 µs | 0.61× | ✅ |
| 1 × 20 dBi, one side | 15° | 10.88 kHz | 13.1% | 46 µs | 0.92× | ❌ L+W |

What the constraint costs: were above and below available too, a four-horn ring
would reach 24.50 kHz at 13.7% — 1.94× the field. It is not available, so it is
recorded here and not designed around.

Two 15 dBi horns, one either side of the cell, reach more field than the single
20 dBi horn with a third less spread, out of parts 5.2 × 2.5 × 1.8 in against
limits of 11 × 4 × 3.5. The envelope problem dissolves rather than being argued
with.

Both available positions lie in the plane perpendicular to a vertical B₀, so
both couple fully and uniformly, and the second horn is worth a clean factor of
two in field — a quarter of the power each for the same result.

## 8. What this does not settle

1. **The required π time.** No note states it, so the target field (12.61 kHz,
   40 µs) is assumed rather than required — it is matched to what the notes'
   own 20 dBi configuration would have given, to keep the comparison honest.
   `power_budget.py` turns any target into watts, so this is parameterised
   rather than blocked; but which row of it to buy is still a decision nobody
   has recorded.
2. **Which way B₀ points.** Section 5. A bench measurement, not a model.
3. **The near field.** Every candidate sits inside its own Rayleigh distance at
   16 cm — the 20 dBi horn by 7× — so the `1/r` amplitude law is an
   extrapolation. It is kept because the source note makes the same one, so the
   comparison is like-for-like; it is not kept because it is right. Two horns
   at 10 dBi are much closer to valid here than one at 20 dBi, which is an
   argument for the array that this model cannot itself quantify.
4. **Mechanical access.** "Beside the cell" and "above the cell" are positions
   on a drawing here. Whether the ports exist, and what they cost in optical
   access, is not in either note.
5. **Mutual coupling and reflections.** Horns 20–25 cm apart pointed at a common
   volume will see each other, and a glass cell between them reflects. Not
   modelled.
