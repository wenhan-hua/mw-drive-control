# Microwave drive & control — review summary

Transverse MW gate on the transported Cs array, reviewed from `06.09-23.26 | OP plan recap + drive` and `06.26.26 | EM intensity simulation on various MW horn config`.

**Cs clock** |3,0⟩ ↔ |4,0⟩ at 9.192631770 GHz  ·  **λ** 3.26 cm  ·  **travel** 11 cm  ·  **horns** WR-90

---

## 1. Where it stands

![The chain from reference through synthesizer, I/Q mixer and amplifier to a horn radiating onto the Cs array; everything from the amplifier onwards is open](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-01-big-picture.png)

Everything from the amplifier rightwards is open, and all of it waits on one number: **nobody has written down the π time the gate needs**.

---

## 2. The three options, on one scale

![Three options compared on rotation-angle error: the notes' single 20 dBi horn leaves 0.657 rad and does not fit; two 15 dBi horns leave 0.465 rad and fit; composite pulses bring it to about 0.07 rad at 3 to 5 times the pulse length](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-02-three-options.png)

| | error left on a π pulse | π time | power / horn | fits |
|---|---|---|---|---|
| **A** 1 × 20 dBi, on the cell axis — *the notes* | 0.657 rad | 42 µs | ~1.1 W | ❌ no |
| **B** 2 × 15 dBi, left + right at 18° — *this review* | **0.465 rad** | 40 µs | ~1.0 W | ✅ yes |
| **C** B, plus composite pulses | ~0.07 rad *(est.)* | 120–200 µs | ~1.0 W | ✅ yes |

Phase noise is 0.005 rad in all three, so **it does not choose between them** — geometry does. **B beats A on every column at the same cost.** C buys an order of magnitude, paid in pulse length.

**→ Recommend B now. Move to C only if the gate needs better than 0.465 rad — and that is set by the required π time, which is still missing.**

### Where the "20.9%" comes from

The horn sits a fixed distance away, so the nearest atom is 10.5 cm from it and the furthest 21.5 cm. The drive gets weaker with distance, so the near atoms are driven about twice as hard as the far ones. A π pulse has one length, so it can only be correct for one of them — 20.9% is the RMS of that mismatch across the array, and 0.657 rad is the same thing expressed as leftover rotation angle.

It depends on the **standoff**, not on the horn: 10, 15 and 20 dBi all give 20.9% at 16 cm, and moving out to 10.1 in would give 12.6% on its own.

### How each number was arrived at

- **Error terms** — a fractional Rabi error ε leaves ε·π radians on a π pulse. Field spread is the RMS of Ω across the 11 cm; phase noise is L(f) integrated 1 kHz – 1 MHz held flat at its quoted value, which overestimates it. Scripts: `scripts/error_budget.py`, `scripts/figure_data.py`.
- **Option C's 0.07 rad is an estimate, not a result.** A SCROFULOUS-type sequence cancels amplitude error to first order, leaving O(ε²)·π ≈ 0.07 rad at ε = 0.148. It needs simulating before it is trusted, and the 3–5× pulse length has to come out of the transport and coherence budget.
- **One term is still uncosted:** if B₀ lies along the transport, the polarization projection adds ~0.9 rad and a horn on the cell axis couples to the clock transition *not at all*. Both notes put the horn on or near the axis, so B₀ is presumably vertical — an inference from their figures, not something either note states. **Five minutes at the bench settles it.**

---

## 3. The horn: two, left and right

![Plan view: the notes' single horn down the cell axis, against two horns mounted left and right of the travel at 18 degrees, which fit the envelope and give more field](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-03-two-horns.png)

The notes pick one 20 dBi horn that is over the envelope on two axes at once (11.25 in long against L < 11, 4.40 in wide against W < 4) and is marked both "most promising" and "NEAR-MISS" in the same note. No 20 dBi horn in that list fits.

Two horns at the **same distance from every atom** are driven in phase by one synthesizer, and their fields add in **amplitude**, not power — so two horns give 2× the field, where one horn at twice the power gives only 1.41×. That is 3 dB of amplifier, free.

| | 1 × 20 dBi, on axis | 2 × 15 dBi, left + right at 18° |
|---|---|---|
| Field at the atoms | 11.80 kHz | ✅ **12.61 kHz** |
| Spread across the travel | ❌ 20.9% | ✅ **14.8%** |
| π time | 42 µs | 40 µs |
| Size, in | ❌ 11.25 × 4.40 × 3.30 | ✅ **5.2 × 2.5 × 1.8** |
| Part exists and fits | ❌ no | ✅ **yes** |

### How the 18° was chosen

**First attempt, and why it was wrong.** Minimising the spread on its own gives a useless answer: aim the beam far enough off the atoms and they all sit in the same weak tail, which is perfectly uniform and a sixth of the field. The first scan did exactly that and reported "optimal" configurations nobody could use.

**The question posed properly** is *the most field reachable at or under a spread ceiling*, which is the trade the experiment actually faces. Scanning angle 15–60° and aim point ±15 cm, for one 15 dBi horn at 16 cm:

| spread ceiling | angle | aim | field | π time |
|---|---|---|---|---|
| 20% | 15.0° | +1 cm | 6.49 kHz | 77 µs |
| **15%** | **18.0°** | **−2 cm** | **6.31 kHz** | **79 µs** |
| 10% | 24.0° | −3 cm | 6.00 kHz | 83 µs |
| 5% | 21.5° | −14 cm | 5.13 kHz | 98 µs |

So 18° is not an optimum — it is **where a 15% ceiling lands**. Tightening to 10% costs only 5% of the field and is probably worth taking; 5% costs 19% and needs the beam aimed 14 cm off centre, which is where this model stops being trustworthy.

Two other things the scan settles:

- **Both horns must sit in the same transverse plane.** Distance to an atom depends only on position along the cell axis and offset from it, so horns at one station share it exactly. Put them at *opposite ends* instead and the path difference sweeps 5.7 wavelengths across the travel — the spread goes to **45%**, and they cannot be decorrelated without driving the qubit off resonance.
- **The 20 dBi horn cannot be angled at all.** Its 16° beam runs off the ends of an 11 cm travel as soon as it is turned away from the axis — the one horn big enough to be a mechanical problem is also the one that can't be aimed out of it.

Scripts: `horn-array/scripts/sweep.py` → `horn-array/outputs/sweep.txt`, sections 7–8.

### How much power each horn needs, and why more is better

Worked backwards from the field, since neither note states the power. Assumes B₀ vertical with the horns beside the cell, where coupling is full and uniform.

| | accepted at the horn | at the amplifier (+3.7 dB losses) | with 3 dB headroom |
|---|---|---|---|
| 1 × 15 dBi alone | 3.94 W | 9.2 W | 18.5 W |
| **2 × 15 dBi, each** | **0.99 W** | **2.3 W** | **4.6 W** |

**→ ~4.6 W per channel.** That rules out the **2 W QPA2610** and points at the **10 W Qubig QDA/QDB/QDX**, which the lab already runs. Two horns means either two chains or one amplifier and a splitter — the splitter costs 3 dB and the array gives 3 dB back, so it is a wash in power and a saving in parts.

**Why not just buy the minimum.** Ω goes as √P, so every halving of the π time costs 4× the power:

| power / horn | Ω/2π | π time |
|---|---|---|
| 0.25 W | 6.30 kHz | 79 µs |
| 0.99 W | 12.61 kHz | 40 µs |
| 3.94 W | 25.22 kHz | 20 µs |

The gate has to finish inside the transport time *and* the coherence time, and option C multiplies whatever the bare π time is by 3–5. So the amplifier is not sized by "what reaches 12.61 kHz" — it is sized by "what still works once a composite sequence has made the pulse 5× longer". **That is the argument for 10 W over 2 W.**

*Sanity check: the note's own 20 dBi / 16 cm / 11.80 kHz figure implies **1.09 W** accepted, which a 2 W amplifier would just cover. That is almost certainly what the simulation assumed — but it never says so, and nothing downstream of it was written down.* Script: `horn-array/scripts/power_budget.py`.

### Generating the source — the drive chain

![Block diagrams of Method A, LMX2594 direct, and Method B, SG386 plus an external doubler](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-04-appendix.png)

Method A generates at the transition frequency. Method B generates at half and doubles, because the SG386 tops out at 6.1 GHz bare, 8.1 GHz with its own doubler.

**I/Q is not optional** — it is the only block that can absorb the field spread, through composite pulses, and that needs arbitrary A(t) and φ(t).

**Method A wins** on everything that separates them: reaches 9.1926 GHz directly, about 1/5 the cost, in stock, and already proven in the lab as the repump EOM drive. Phase noise does not come into it — −109 vs −94.7 dBc/Hz is 0.005 vs 0.026 rad, both hairlines against 0.465.

### Parts list

| | part | qty | note |
|---|---|---|---|
| Synthesizer | TI **LMX2594** (LMX2592EVM board) | 1 | reaches 9.1926 GHz directly |
| I/Q mixer | HASCO **HMQ3531** | 1 | ~$1.5k, in stock, 8–18 GHz, LO +10…+16 dBm |
| AWG | existing — I and Q, needs arbitrary A(t), φ(t) | — | for composite pulses |
| Amplifier | **Qubig QDA / QDB / QDX**, 10 W | 1–2 | 4.6 W needed per channel; **not** the 2 W QPA2610 |
| Splitter | 2-way, 9.2 GHz | 1 | if driving both horns from one amplifier |
| **Horn** | **Pasternack PEWAN090-15ELSF**, 15 dBi | **2** | 5.2 × 2.5 × 1.8 in |
| Transition | SMA → WR-90 | 2 | **missing from both notes** |
| Isolator | 9.2 GHz, between PA and horn | 2 | **missing from both notes** |
| Coupler + monitor | directional coupler + power head | 1 | **missing from both notes** |
| Filter, switch, attenuator | per the chain diagram | 1 ea | |
| Clock distribution | AWG + synth + sequencer on one reference | — | **scheme never stated** |

Alternatives if 15 dBi is dropped: 10 dBi **PE9856B/SF-10** (2 × gives 7.15 kHz, 70 µs — too slow) or 20 dBi **PEWAN090-20ELSF** (does not fit). **QPA1013D** is unavailable.

---

## What to settle next

1. **Write down the required π time**, then the power budget follows and the amplifier can be bought. Everything above is parameterised on it.
2. **Measure which way B₀ points.** If it lies along the transport, the geometry has to move and a ~0.9 rad error term appears.
3. **Pick the standoff: 16 cm or 10.1 in?** The simulation assumes 16 cm; the 07/02/26 section assumes 10.1 in and reads its answer off that column. At 10.1 in the spread improves to 12.6% and the field drops to 0.62×.
4. **Simulate the composite sequence** before believing option C's 0.07 rad.
5. ⚠️ **Check the EOM / qubit frequency coincidence.** The repump EOM sideband at "9.2 GHz" *is* 9.192631770 GHz, the qubit frequency — a coherent-crosstalk path addressed nowhere in the notes.
6. **Re-do the field model in the near field, or bound the error.** Every candidate sits inside its own Rayleigh distance here — the 20 dBi horn by 7×. Two smaller horns are much closer to valid, which is a further argument for B.

---

*[github.com/wenhan-hua/mw-drive-control](https://github.com/wenhan-hua/mw-drive-control) — figures, the scripts every number comes from, and condensed transcripts of both source notes. Horn geometry and power: `horn-array/`.*
