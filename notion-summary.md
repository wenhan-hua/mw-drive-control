# Microwave drive & control — review summary

Transverse MW gate on the transported Cs array, reviewed from `06.09-23.26 | OP plan recap + drive` and `06.26.26 | EM intensity simulation on various MW horn config`.

**Cs clock** |3,0⟩ ↔ |4,0⟩ at 9.192631770 GHz  ·  **λ** 3.26 cm  ·  **travel** 11 cm  ·  **B₀** 5 G, perpendicular to the side view  ·  **horns** WR-90

---

## 1. Where it stands

![The chain from reference through synthesizer, I/Q mixer, amplifier and a switch to two 15 dBi horns mounted above the travel at its upper corners, radiating down onto the Cs array, with B-zero out of the page at 5 gauss](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-01-big-picture.png)

**Settled:** two 15 dBi horns at the upper corners of the side view, station ±12 cm, height 8 cm, **fired one at a time**. Chain: LMX2594 direct → HASCO I/Q mixer → amplifier → switch. Synthesizer programmed to **9.192642456 GHz**, not the bare transition.

**Open, and everything else hangs off it: how fast does the gate have to be?** At 1.1 W accepted the π pulse is 77 µs. Getting to 40 µs needs ~20 W at the amplifier. That is the decision this review cannot make.

---

## 2. The three options, drawn and on one scale

![Three options with their geometry drawn in side view: the notes' single 20 dBi horn facing down the travel leaves 0.657 rad and has no part that fits; two 15 dBi horns at the upper corners fired one at a time leave 0.593 rad at 7.9 percent spread; the same two with a SCROFULOUS composite pulse leave 0.150 rad at three times the length](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-02-three-options.png)

| | what changes | error at the worst atom | π time | spread | fits? |
|---|---|---|---|---|---|
| **A** one 20 dBi, facing down the travel | *the notes' choice* | 0.657 rad | 42 µs | 20.9% | ❌ no |
| **B** two 15 dBi above, one at a time | *where the horns go* | 0.593 rad | 77 µs | **7.9%** | ✅ yes |
| **C** the same two, SCROFULOUS pulse | *how the pulse is shaped* | **0.150 rad** | 230 µs | 7.9% | ✅ yes |

A and B differ in **where the horns go**; B and C differ in **how the pulse is shaped** — same hardware.

**B is not faster than A, and on the worst atom it is barely better.** What B fixes is that **A has no part that fits the envelope**, and that B halves the spread which C then has to clean up. The error bars are quoted at the worst atom in the array rather than the RMS, because that is what the gate has to survive.

### Where the "20.9%" comes from, and why B's is 7.9%

The horn sits a fixed distance away, so the nearest atom is closer to it than the furthest. The drive gets weaker with distance, so the near atoms are driven harder. A π pulse has one length, so it can only be correct for one of them — the percentage is the RMS of that mismatch across the array, and the rad figure is the same thing as leftover rotation angle.

20.9% is what **one** horn gives at 16 cm, and it depends on the standoff, not the gain: 10, 15 and 20 dBi all give 20.9% there. 7.9% is what **two** horns give when they are fired one at a time, because each one's profile falls off toward the end of the travel that is far from it, and averaging two opposite slopes flattens the result.

---

## 3. Two horns above the travel — and how they are driven

![Side view of two horns above the travel at station 12 cm and height 8 cm, with the Rabi profile across the travel plotted three ways: one horn alone at 14.3 percent spread, the pair driven coherently at 48.3 percent with interference fringes, and the pair fired one at a time at 7.9 percent](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-03-two-horns-above-the.png)

Both horns are **above** the travel, separated **along** it. That means they are **never the same distance from a given atom**, and that single fact decides more than where they sit.

| | 1 × 20 dBi, down the travel | 2 × 15 dBi above, one at a time |
|---|---|---|
| Mean field at the atoms | 11.80 kHz | 6.53 kHz |
| Spread across the travel | ❌ 20.9% | ✅ **7.9%** |
| π time at 1.1 W accepted | 42 µs | ⚠️ 77 µs |
| Size, in | ❌ 11.25 × 4.40 × 3.30 | ✅ **5.2 × 2.5 × 1.8** |
| Two horns interfere? | n/a | ✅ no — fired separately |
| A part exists and fits | ❌ **no** | ✅ **yes** |

### Why they cannot be driven from one source

Horn distance to an atom is `r(x) = √((x−a)² + h²)` — station along the travel, height above it, nothing else. The two horns have `a = ±12 cm`, so the path difference **sweeps 5.3 wavelengths across the array**. Driven from one source the two fields arrive with a position-dependent relative phase and the sum ripples:

| station | height | from vertical | path difference | fringes across | period in x |
|---|---|---|---|---|---|
| 15.0 cm | 5.5 cm | 69.9° | 20.50 cm | 6.28 | 1.74 cm |
| 13.9 cm | 8.0 cm | 60.1° | 18.77 cm | 5.76 | 1.88 cm |
| 11.3 cm | 11.3 cm | 45.0° | 15.09 cm | 4.63 | 2.31 cm |
| 8.0 cm | 13.9 cm | 29.9° | 10.51 cm | 3.22 | 3.27 cm |
| 0 cm | 16.0 cm | 0° | 0 | 0 | ∞ |

Staying inside half a fringe across all 11 cm needs the horns within **4.25° of vertical** — i.e. both in the same place. **So a coherent pair does not exist at any usable separation.** The "two horns in phase give 2× the field for 1× the power" argument belongs to a different geometry and does not apply here.

Three ways to drive the pair, 2 × 15 dBi at (11.3, 11.3) cm:

| how driven | mean | spread | min / max |
|---|---|---|---|
| **coherent** — one source, split | 7.62 kHz | ❌ 43.7% | 0.62 / 12.75 kHz |
| **CW separate** — two sources, offset | 8.10 kHz | 10.3% | 6.22 / 9.01 kHz |
| **sequential** — one horn at a time | 5.71 kHz | ✅ 10.4% | 4.39 / 6.37 kHz |

- **Coherent** is unusable: the fringes *are* the spread.
- **CW separate** needs the sources offset by much more than 1/T = 25 kHz to average the cross term away — and 25 kHz is twice the Rabi frequency, so the offset that kills the fringes also takes the drive off resonance. Two nominally identical sources are worse: their relative phase drifts between shots, so the fringe pattern moves and the error stops being calibratable.
- **Sequential** works and needs nothing new — the switch is already in the chain. Only one horn radiates at a time, so there is no cross term, and the **rotation angles add**: the effective rate is the arithmetic mean of the two single-horn rates.

### Why a mean of two profiles is flat and a quadrature sum is not

Write the two rates as `Ω₁ = Ω(1+u)` and `Ω₂ = Ω(1−u)`. The arithmetic mean is `Ω` exactly, for any u. The quadrature sum is `Ω√2·√(1+u²)` and keeps the second order. That is the whole reason sequential beats both other schemes on uniformity. Across the travel, 2 × 15 dBi at (11.3, 11.3) cm:

| x (cm) | upper right | upper left | mean | quad sum |
|---|---|---|---|---|
| −5.5 | 4.09 | 4.69 | **4.39** | 6.22 |
| −2.2 | 5.54 | 6.59 | **6.06** | 8.61 |
| 0.0 | 6.37 | 6.37 | **6.37** | 9.01 |
| +2.2 | 6.59 | 5.54 | **6.06** | 8.61 |
| +5.5 | 4.69 | 4.09 | **4.39** | 6.22 |

One horn alone: 5.71 kHz at 13.3%. The pair: 5.71 kHz at 10.4%. **The mean field does not change** — sequencing buys uniformity, not field. Field comes from power.

### Where to put them, given a minimum height

How far the horns must clear the travel is mechanical, so height is the **input**. For each height, the station is scanned 2–24 cm and the aim point ±6 cm, maximising the mean field subject to a 10% spread ceiling. 15 dBi:

| height | station | aim | slant R | mean | spread | π time |
|---|---|---|---|---|---|---|
| 4 cm | 8.0 cm | +2.5 | 8.9 cm | 9.86 kHz | 9.2% | 51 µs |
| 6 cm | 9.0 cm | +2.0 | 10.8 cm | 8.14 kHz | 9.9% | 61 µs |
| **8 cm** | **9.5 cm** | **+2.0** | **12.4 cm** | **7.01 kHz** | **9.6%** | **71 µs** |
| 12 cm | 9.5 cm | +2.0 | 15.3 cm | 5.64 kHz | 9.7% | 89 µs |
| 20 cm | 7.0 cm | +0.5 | 21.2 cm | 4.30 kHz | 9.9% | 116 µs |

**Lower is strictly better** — more field at the same spread — so the design is set by whatever clearance the chamber actually needs, not by an optimum. **Tell me the minimum height and this table gives the answer.** 20 dBi is worse here, not better: its 16° beam is narrow against an 11 cm travel, so 2 × 20 dBi at (12, 8) gives 9.71 kHz at **25.1%** spread.

### How much power, and why more is better

Only one horn radiates at a time, so the amplifier sees one horn's load: **the pair costs no more power than a single horn.** At the recommended (12, 8) cm, Ω ∝ √P:

| accepted / horn | amp output (+3.7 dB) | with 3 dB headroom | Ω/2π | π time |
|---|---|---|---|---|
| 0.27 W | 0.63 W | 1.26 W | 3.25 kHz | 154 µs |
| **1.09 W** | **2.56 W** | **5.10 W** | **6.54 kHz** | **77 µs** |
| 4.36 W | 10.22 W | 20.39 W | 13.07 kHz | 38 µs |
| 9.81 W | 23.00 W | 45.88 W | 19.61 kHz | 26 µs |

This geometry is **slower than the notes' 42 µs** — the horns are further off the atoms' line and there is no coherent array gain. Getting back to ~40 µs needs **20 W with headroom**, which the **10 W Qubig does not cover** and the 2 W QPA2610 is nowhere near. So either the π time target relaxes to ~75 µs at 1.1 W, or the amplifier gets bigger. **This is the trade that needs a decision, and it needs the required π time to make it.**

### Parts list

| | part | qty | note |
|---|---|---|---|
| Synthesizer | TI **LMX2594** (LMX2592EVM board) | 1 | program to **9.192642456 GHz** |
| I/Q mixer | HASCO **HMQ3531** | 1 | ~$1.5k, in stock, 8–18 GHz, LO +10…+16 dBm |
| AWG | existing — I and Q, arbitrary A(t), φ(t) | — | the composite sequence needs phase steps |
| Amplifier | 10 W **Qubig QDA/QDB/QDX**, or larger | 1 | 5 W with headroom at 77 µs; **20 W** at 40 µs |
| **Switch** | SPDT, 9.2 GHz, fast against 77 µs | **1** | **this is what makes the pair work** |
| **Horn** | **Pasternack PEWAN090-15ELSF**, 15 dBi | **2** | 5.2 × 2.5 × 1.8 in |
| Transition | SMA → WR-90 | 2 | **missing from both notes** |
| Isolator | 9.2 GHz, between PA and horn | 2 | **missing from both notes** |
| Coupler + monitor | directional coupler + power head | 1 | **missing from both notes** |
| Coil supply | stable to ~1 part in 10³ at 5 G | — | **never specified** — see appendix B |
| Clock distribution | AWG + synth + sequencer on one reference | — | **scheme never stated** |

**Not** the 2 W QPA2610. **QPA1013D** is unavailable. 10 dBi `PE9856B/SF-10` is an alternative at lower field; 20 dBi `PEWAN090-20ELSF` neither fits nor helps.

---

## 4. Error budget — intensity against phase against detuning

![Error channels on a logarithmic scale: Rabi intensity 0.593 rad falling to 0.150 under SCROFULOUS and 0.040 under BB1; drive phase 0.005 rad rising to 0.011 inside a five-segment sequence; B-zero detuning 0.0013 rad at 1 milligauss rising to 0.13 at 100 milligauss](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-04-error-budget.png)

Every channel as the rotation-angle error left on a π pulse at the worst atom. 0.0633 rad is 99.9% fidelity.

| channel | bare π pulse | SCROFULOUS | BB1 |
|---|---|---|---|
| **Rabi intensity** — worst atom, 7.9% RMS spread | ❌ **0.5933 rad** | **0.1503 rad** | ✅ **0.0402 rad** |
| **Drive phase** — phase noise, Method A | 0.0050 rad | 0.0087 rad | 0.0112 rad |
| **B₀ detuning** — 1 / 10 / 100 mG of coil drift at 5 G | 0.0013 / 0.013 / **0.131 rad** | — | — |
| pulse length | 77 µs | 230 µs | 383 µs |

**The gate is intensity-limited, and only intensity is worth correcting.** Phase noise is 100× below it and stays there — so the notes rank the two drive options on the one axis that does not decide between them. Note the phase row goes **up**, not down: a static phase offset costs *nothing* on a bare π pulse (a π rotation about any equatorial axis still flips the qubit), and only becomes a population error inside a composite sequence, growing as √(number of segments).

> ⚠️ **ASSUMED: the drive is exactly on resonance.** The detuning row above is coil drift **only**. A static calibration error, a missing 10.69 kHz second-order Zeeman correction, a synthesizer frequency error or an AC Stark shift from the trap would each add **directly** to that row, and none of them is modelled. **This is the single biggest unverified assumption in the document.** At 5 G the channel is no longer negligible either — 100 mG of drift is 0.131 rad, the same size as what SCROFULOUS leaves, so it would undo the correction.

---

## 5. The composite pulse — how it works, and what it is worth

![The SCROFULOUS sequence drawn as three pi pulses at drive phases 60, 300 and 60 degrees, with a simulated log-log plot of gate infidelity against fractional amplitude error showing a bare pulse scaling as epsilon squared, SCROFULOUS as epsilon to the fourth, and BB1 as epsilon to the sixth](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-05-composite-pulse.png)

The intensity error is **systematic and static**: each atom's error is set by where it sits and does not change during the pulse. That is exactly the error class composite pulses were built for — and the only reason I/Q modulation is mandatory rather than convenient.

**SCROFULOUS** is three π pulses at drive phases **60° / 300° / 60°**. Three π rotations are one π rotation (3π ≡ π), so tipping the middle one's phase keeps the net gate right while making the three over/under-rotation sensitivities cancel to first order. **BB1** does the same to second order in five segments.

### How it was simulated, and what came out

Propagators built explicitly — a resonant segment of nominal angle θ at drive phase φ, with fractional amplitude error ε and detuning d = Δ/Ω, rotates by `θ·N` about `((1+ε)cos φ, (1+ε)sin φ, d)/N` where `N = √((1+ε)² + d²)`. Each sequence is that formula composed, then checked at ε = 0: all three flip with P = 1.000000000, so they really are π pulses.

Gate infidelity against ε:

| ε | bare π | SCROFULOUS | BB1 |
|---|---|---|---|
| 0.30 | 2.06e−1 | 3.41e−2 | 5.95e−3 |
| 0.20 | 9.55e−2 | 7.06e−3 | 5.65e−4 |
| 0.10 | 2.45e−2 | 4.53e−4 | 9.25e−6 |
| 0.05 | 6.16e−3 | 2.85e−5 | 1.46e−7 |
| 0.02 | 9.87e−4 | 7.30e−7 | 6.01e−10 |
| 0.01 | 2.47e−4 | 4.57e−8 | 9.39e−12 |

Slopes **fitted** between ε = 0.01 and 0.02, not quoted from the papers: **bare ε^2.00, SCROFULOUS ε^4.00, BB1 ε^6.00.**

**One thing the citation alone would have hidden.** On the *population* measure — 1 − P(flip) from |0⟩, which is what atom counting shows — SCROFULOUS reads **ε^6.00**, two orders better than its gate figure. A π pulse driven from a pole is blind to part of what is left, because the residual is mostly an axis/phase error rather than a tipping error. **Which number is right depends on the experiment:** counting atoms after a single π pulse, use the population column; putting the π pulse inside a Ramsey or a longer gate, use the gate column, and the gain is smaller. Everything above is the conservative one.

### Fed with the real field profile

ε is not one number — every atom has its own. Taking the recommended arrangement and calibrating the pulse to the **mean** rate across 201 sampled atoms: mean 6.530 kHz, ε from **−0.189 to +0.081**, RMS 0.0795.

| sequence | length | mean (state) | worst atom (state) | worst atom (gate) | as angle |
|---|---|---|---|---|---|
| bare π | 77 µs | 1.54e−2 | 8.55e−2 | 8.55e−2 | 0.5933 rad |
| SCROFULOUS | 230 µs | 3.21e−5 | 6.24e−4 | 5.63e−3 | 0.1503 rad |
| BB1 | 383 µs | 1.36e−5 | 2.69e−4 | 4.03e−4 | 0.0402 rad |

The worst atom improves **137×** on the state measure and **15×** on the gate measure, for 3× the length.

### What it does NOT fix

Against pure detuning, SCROFULOUS is about **4× worse** than a bare pulse at every d — it spends three times as long being off resonance — and BB1 is no better than bare:

| d = Δ/Ω | bare π | SCROFULOUS | BB1 |
|---|---|---|---|
| 0.10 | 9.96e−3 | 3.84e−2 | 9.54e−3 |
| 0.03 | 9.00e−4 | 3.59e−3 | 8.96e−4 |
| 0.01 | 1.00e−4 | 4.00e−4 | 9.99e−5 |

**Amplitude compensation does not buy detuning robustness — it trades length for it.** Which is why the 10.69 kHz Zeeman shift has to be in the drive frequency from the start. No composite pulse will absorb it.

> **Also assumed:** the amplitude error is static across the pulse. True while the array is parked — but *not* while it is moving, so the gate must happen between transport steps, and **nothing in the source notes says which.** Segment phases are exact (real I/Q mixers have finite sideband suppression), switching is instantaneous, and there is no decoherence during the pulse — a 383 µs BB1 sequence is only better if the coherence time allows it, and that is unmeasured.

---

## Appendix A — generating the source, the two drive chains

![Block diagrams of Method A, LMX2594 direct, and Method B, SG386 plus an external doubler](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-06-generating-the-source.png)

First the source, then the field it makes. Method A generates at the transition frequency; Method B generates at half and doubles, because the SG386 tops out at 6.1 GHz bare, 8.1 GHz with its own doubler.

**I/Q is not optional** — it is the only block that can produce the phase steps section 5 needs.

**Method A wins** on everything that separates them: reaches the frequency directly, ~1/5 the cost, in stock, already proven in the lab as the repump EOM drive. Phase noise does not come into it — −109 vs −94.7 dBc/Hz is 0.005 vs 0.026 rad, both hairlines against 0.59.

Still missing from the chain before anything can be ordered: the SMA→WR-90 transition and its loss, an isolator between PA and horn, a directional coupler and power monitor (which is how P_acc stops being the unstated parameter in the whole field calculation), and a stated clock-distribution scheme.

⚠️ **The repump EOM sideband at "9.2 GHz" *is* the qubit frequency**, 9.192631770 GHz. A multi-watt line at exactly the gate frequency, in the same chamber, is a coherent-crosstalk path addressed nowhere in the notes.

---

## Appendix B — the coil configuration, and what 5 G decides

![B-zero points out of the side-view plane, so every propagation vector lies in that plane and rolling each horn puts its microwave field exactly along B-zero; plus what 5 gauss decides: a 10.69 kHz drive offset, 4.27 kHz per gauss of drift sensitivity, and the m_F equals plus or minus one lines 3.5 MHz away](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-07-coil-configuration.png)

### Polarization stops being a question

The clock transition is driven only by the component of B<sub>mw</sub> along B₀. Here that resolves itself:

1. Every horn and every atom lie in **one plane** — the side view — so every propagation direction **k** lies in that plane.
2. **B₀ is perpendicular to that plane.**
3. A linearly polarized horn radiates its microwave B field **perpendicular to its own k**.
4. So rolling each horn until that field points **out of the page** puts B<sub>mw</sub> **exactly along B₀** — for every atom, at every angle, with no position dependence.

**Projection = 1.0000 everywhere, by construction.** It contributes nothing to the spread and is therefore **not a term in the error budget** — it is a mounting instruction instead: for WR-90, **the broad wall of the guide stands vertical in the side view.**

### The three other consequences of 5 G

**a) Drive frequency.** Second-order Zeeman shift = 427.45 Hz/G² × 25 G² = **+10.69 kHz**. The synthesizer sits at **9.192642456 GHz**, not at the bare transition. That offset is **1.6× the Rabi frequency** — leaving it out is most of a Rabi period, not a detail, and no composite pulse absorbs it.

**b) Drift sensitivity.** dν/dB = **4.27 kHz/G** at 5 G, five times the slope at 1 G.

| drift | detuning | Δ/Ω | angle error |
|---|---|---|---|
| 1 mG | 4.27 Hz | 6.6e−4 | 0.0013 rad |
| 10 mG | 42.7 Hz | 6.6e−3 | 0.0131 rad |
| 100 mG | 427 Hz | 6.6e−2 | **0.1309 rad** |
| 1 G | 4.27 kHz | 0.66 | 1.31 rad |

1 mG is ordinary mains pickup and negligible. But **10 mG is already 2.6× the phase-noise term, and 100 mG is the whole composite-pulse gain.** At 5 G the line is 5× more sensitive than at 1 G and the Rabi rate here is half what the notes assumed, so Δ/Ω is 10× worse than a naive estimate. **The coil supply has to hold roughly 1 part in 10³ — a real specification, stated nowhere.**

**c) Spectral isolation — the reason to run a bias this large.** The m_F = ±1 lines move at 700 kHz/G, so at 5 G they sit **3.50 MHz away**: 536× the Rabi frequency. Off-resonant leakage goes as (Ω/2Δ)² = **8.7e−7**, which is nothing. At 0.5 G it would be 8.7e−4 — the same order as the composite-pulse residual. **5 G is doing real work, not just naming a quantization axis.**

### What the model does not contain

The far-field pattern is a Gaussian main lobe from the quoted gain, and **every candidate sits inside its own Rayleigh distance** — so this is an extrapolation, not a valid field solution. The glass cell, the chamber walls and the coils are not in the model at all; a horn pointed into metal and glass has reflections this ignores. The absolute field scale is calibrated to the source note's own 11.80 kHz for one 20 dBi horn at 16 cm — spreads do not depend on it, fields do.

---

## What to settle next

1. **State the required π time.** 77 µs at 1.1 W or 40 µs at 20 W — this one number decides the amplifier and whether a composite sequence is affordable. Nothing else is blocking.
2. **State the minimum height the horns must clear.** The scan is monotonic in it: lower is strictly better, so this is the only free parameter left in the geometry.
3. **Measure the coherence time across the transport**, and say whether the gate fires while the array is parked or while it is moving. A 230–383 µs composite sequence only makes sense against a known number, and the "static ε" assumption only holds when parked.
4. **Specify the coil supply stability.** ~1 part in 10³ at 5 G, from the table above.
5. **Put 9.192642456 GHz in the drive spec**, not 9.192631770 GHz.
6. **Re-do the field model in the near field, or bound the error.** Every candidate is inside its own Rayleigh distance.
7. ⚠️ **Check the EOM / qubit frequency coincidence** (appendix A).

---

*[github.com/wenhan-hua/mw-drive-control](https://github.com/wenhan-hua/mw-drive-control) — figures, the scripts every number comes from, and condensed transcripts of both source notes. Geometry and drive schemes: `horn-array/scripts/side_view.py`. Composite pulses: `scripts/composite_pulse.py`.*
