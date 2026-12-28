# Microwave drive & control — review summary

Transverse MW gate on the transported Cs array, reviewed from `06.09-23.26 | OP plan recap + drive` and `06.26.26 | EM intensity simulation on various MW horn config`.

**Cs clock** |3,0⟩ ↔ |4,0⟩ at 9.192631770 GHz  ·  **λ** 3.26 cm  ·  **travel** 11 cm  ·  **horns** WR-90

---

## 1. Where it stands

![The chain from reference through synthesizer, I/Q mixer, amplifier and splitter to two 15 dBi horns, one either side of the travel, radiating onto the Cs array](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-01-big-picture.png)

The horn question is **answered**: two 15 dBi horns, one to the left and one to the right of the travel, 18° in, at 16 cm. The drive chain is settled too — LMX2594 direct, HASCO I/Q mixer, 10 W amplifier.

**One number is still missing, and everything still open hangs off it: the required π time.** It sets the amplifier, and it decides whether composite pulses are affordable.

---

## 2. The three options, drawn and on one scale

![Three options with their geometry sketched: one 20 dBi horn facing down the travel leaves 0.657 rad and does not fit; two 15 dBi horns left and right leave 0.465 rad and fit; the same two with a composite pulse leave about 0.069 rad at three to five times the length](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-02-three-options.png)

| | what changes | error left on a π pulse | π time | fits? |
|---|---|---|---|---|
| **A** one 20 dBi, facing down the travel | *the notes' choice* | 0.657 rad | 42 µs | ❌ no |
| **B** two 15 dBi, left + right at 18° | *where the horns go* | **0.465 rad** | 40 µs | ✅ yes |
| **C** the same two, composite pulse | *how the pulse is shaped* | **~0.069 rad** | 119–198 µs | ✅ yes |

A and B differ in **where the horns go**. B and C differ in **how the pulse is shaped** — same hardware, longer pulse. Phase noise is the same hairline in all three, so it does not choose between them.

**→ B now. C only if the gate needs better than 0.465 rad — which the required π time decides.**

### Where the "20.9%" comes from

The horn sits a fixed distance away, so the nearest atom is 10.5 cm from it and the furthest 21.5 cm. The drive gets weaker with distance, so the near atoms are driven about twice as hard as the far ones. A π pulse has one length, so it can only be correct for one of them — 20.9% is the RMS of that mismatch across the array, and 0.657 rad is the same thing expressed as leftover rotation angle.

It depends on the **standoff**, not on the horn: 10, 15 and 20 dBi all give 20.9% at 16 cm. Which is why buying a bigger horn does not change it, and moving the horns does.

---

## 3. The horn — two, one to the *left* and one to the *right*

![The two-horn arrangement from two directions: end-on, where the horns are plainly left and right of the travel with nothing above or below; and in plan, where the 18 degrees is visible and both horns are equidistant from every atom](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-03-two-horns.png)

Two mountings exist — **left and right of the travel, in the horizontal plane**. Nothing above, nothing below, so the array is exactly two horns.

Both stand the **same distance from every atom**, so one synthesizer drives them in phase and their fields add in **amplitude**, not power: two horns give 2× the field where one horn at twice the power gives 1.41×. That is 3 dB of amplifier, free.

| | 1 × 20 dBi, down the axis | 2 × 15 dBi, left + right at 18° |
|---|---|---|
| Field at the atoms | 11.80 kHz | ✅ **12.61 kHz** |
| Spread across the travel | ❌ 20.9% | ✅ **14.8%** |
| π time | 42 µs | 40 µs |
| Size, in | ❌ 11.25 × 4.40 × 3.30 | ✅ **5.2 × 2.5 × 1.8** |
| Can be angled at all | ❌ no — 16° beam runs off an 11 cm travel | ✅ yes — 29° beam |
| Part exists and fits | ❌ no | ✅ **yes** |

### How the 18° was chosen

**First attempt, and why it was wrong.** Minimising the spread on its own gives a useless answer: aim the beam far enough off the atoms and they all sit in the same weak tail, which is perfectly uniform and a sixth of the field. The first scan did exactly that and reported "optimal" configurations nobody could use.

**Posed properly** — *the most field reachable at or under a spread ceiling* — scanning angle 15–60° and aim point ±15 cm, for one 15 dBi horn at 16 cm:

| spread ceiling | angle | aim | field |
|---|---|---|---|
| 20% | 15.0° | +1 cm | 6.49 kHz |
| **15%** | **18.0°** | **−2 cm** | **6.31 kHz** |
| 10% | 24.0° | −3 cm | 6.00 kHz |
| 5% | 21.5° | −14 cm | 5.13 kHz |

So 18° is not an optimum — it is **where a 15% ceiling lands**. Tightening to 10% costs only 5% of the field and is probably worth taking; 5% costs 19% and needs the beam aimed 14 cm off centre, where this model stops being trustworthy. A 20 dBi horn cannot reach 5% anywhere in the window.

**Both horns must sit in the same transverse plane.** Distance to an atom depends only on position along the cell axis and offset from it, so horns at one station share it exactly. Put them at *opposite ends* instead and the path difference sweeps 5.7 wavelengths across the travel — the spread goes to **45%**, and they cannot be decorrelated without driving the qubit off resonance.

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

The gate has to finish inside the transport time *and* the coherence time, and a composite sequence multiplies whatever the bare π time is by 3–5. So the amplifier is not sized by "what reaches 12.61 kHz" — it is sized by "what still works once the pulse is 5× longer". **That is the argument for 10 W over 2 W.**

*Sanity check: the note's own 20 dBi / 16 cm / 11.80 kHz figure implies **1.09 W** accepted, which a 2 W amplifier would just cover. That is almost certainly what the simulation assumed — but it never says so.* Script: `horn-array/scripts/power_budget.py`.

### Parts list

| | part | qty | note |
|---|---|---|---|
| Synthesizer | TI **LMX2594** (LMX2592EVM board) | 1 | reaches 9.1926 GHz directly |
| I/Q mixer | HASCO **HMQ3531** | 1 | ~$1.5k, in stock, 8–18 GHz, LO +10…+16 dBm |
| AWG | existing — I and Q, arbitrary A(t), φ(t) | — | for composite pulses |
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

## 4. Error budget — phase error against Rabi intensity error

![Error channels on a logarithmic scale: Rabi intensity error 0.465 rad falling to 0.069 under composite pulses; drive phase error 0.005 rad rising to 0.009 inside a three-segment sequence; B-zero detuning 0.00014 rad; and 0.914 rad if B-zero lies along the transport](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-04-error-budget.png)

Every channel converted to the same unit — the rotation-angle error it leaves on a π pulse. Hollow marks are a bare pulse, filled marks the same channel under I/Q control. **0.0633 rad is the line where the gate reaches 99.9% fidelity.**

| channel | bare π pulse | under I/Q control |
|---|---|---|
| **Rabi intensity** — field spread across the travel | ❌ **0.4650 rad** | ✅ **0.0688 rad** |
| **Drive phase** — synthesizer phase noise, Method A | 0.0050 rad | 0.0087 rad |
| **B₀ detuning** — 1 mG drift at 1 G, 2nd-order Zeeman | 0.00014 rad | cancelled by any echo |
| *Polarization projection — only if B₀ is axial* | ❌ *0.9142 rad* | ❌ *0.9142 rad* |

**→ The gate is amplitude-limited in every regime.** The intensity error is 93× the phase error on a bare pulse and still 8× it after correction, so phase noise never becomes the discriminator — **the notes rank the two drive options on the one axis that does not decide between them.**

Two things only visible once the channels sit side by side:

- **A static phase offset costs nothing on a bare π pulse.** A π rotation about *any* equatorial axis still takes |0⟩ to |1⟩, so phase error appears only in the output phase. It turns into a population error exactly where relative phases matter — inside a composite sequence — which is why the phase row goes **up**, not down, as the intensity row comes down. It is still 8× below after that.
- **Dynamical decoupling buys nothing on the magnetic channel.** The clock transition is first-order field insensitive, so 1 mG of drift is 0.85 Hz of detuning — **3400× below the intensity term** before any correction at all. Even 10 mG at 3 G stays 100× below it.

Script: `scripts/gate_errors.py` → `outputs/gate-errors.txt`.

### What time-optimal I/Q modulation is for

![The trade: a bare 40 microsecond pulse leaves 0.465 rad; a three-segment composite sequence of 119 to 198 microseconds leaves 0.069 rad; time-optimal shaping aims for the same suppression in less time, not yet computed](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-05-time-optimal-i-q.png)

The correction is not free. A SCROFULOUS-type sequence cancels the amplitude error to first order by splitting the pulse into segments, leaving O(ε²) — 0.465 rad becomes 0.069, which lands on 99.9%. The cost is **3–5× the pulse length: 119–198 µs against a 40 µs bare pulse.**

That length has to fit under two ceilings, **neither of which is written down anywhere**: the transport time and the coherence time. **Time-optimal modulation is how the length is paid down** while the suppression is kept — and it is the one thing here that cannot yet be computed, because it needs the required π time and a measured coherence time first.

The dephasing term that *could* justify decoupling is not magnetic — it is whatever the transport itself does to the qubit: trap light shift along the travel, motional heating, the ramp. No note quantifies it, and nothing here can. It has to be measured.

### The coil configuration, and why it is a gate question

![Two coil configurations: with B-zero vertical and the horns beside the cell the microwave field lies along B-zero at every atom and the projection is exactly 1; with B-zero along the transport and a horn on the axis the field is perpendicular to B-zero and the projection is exactly 0](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-06-coil-configuration.png)

The clock transition is driven only by the component of B<sub>mw</sub> along B₀ (Δm_F = 0), and B<sub>mw</sub> is transverse to the propagation direction. So where the coils put B₀ decides how much of the field the atoms actually see — and **the notes' uniformity metric is the RMS of |B|, which does not contain this at all.**

| B₀ | horn | projection |
|---|---|---|
| **vertical** | **beside the cell** | ✅ **1.000 at every atom, at every angle** |
| vertical | above the cell | cos θ |
| along the transport | on the cell axis | ❌ **0.000 — couples not at all** |
| along the transport | angled at θ | sin θ, varying ❌ **29.1%** across the travel |

**B₀ vertical is the configuration this recommendation assumes, and it is the lucky one:** with the horns beside the cell, k stays perpendicular to B₀ at every atom, so the projection is exactly 1 everywhere and adds no non-uniformity at all. If B₀ instead lies along the transport, the projection becomes the **largest single term in the budget** — bigger than everything else combined — and no pulse sequence removes it.

Both notes place the horn on or near the axis, which implies a vertical B₀, but neither says so. **Five minutes at the bench settles which it is.**

### Generating the source — the drive chain

![Block diagrams of Method A, LMX2594 direct, and Method B, SG386 plus an external doubler](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-07-generating-the-source.png)

Method A generates at the transition frequency. Method B generates at half and doubles, because the SG386 tops out at 6.1 GHz bare, 8.1 GHz with its own doubler.

**I/Q is not optional** — it is the only block that can absorb the 0.465 rad, and that needs arbitrary A(t) and φ(t) within a pulse.

**Method A wins** on everything that separates them: reaches 9.1926 GHz directly, about 1/5 the cost, in stock, and already proven in the lab as the repump EOM drive. Phase noise does not come into it — −109 vs −94.7 dBc/Hz is 0.005 vs 0.026 rad, both hairlines against 0.465.

Blocks still missing from the chain before anything can be ordered: the SMA→WR-90 transition and its loss, an isolator between PA and horn, a directional coupler and power monitor (which is how P<sub>acc</sub> stops being the unstated parameter in the whole field calculation), and a stated clock-distribution scheme for AWG, synth and sequencer.

---

## What to settle next

1. **State the required π time.** The power budget, the amplifier choice and whether option C is affordable all follow from it, and nothing else is blocking.
2. **Confirm B₀ is vertical.** The one assumption the whole recommendation rests on — worth ~0.9 rad if it is wrong.
3. **Measure the coherence time across the transport.** The other ceiling on pulse length, and the only thing that can say whether decoupling is needed at all.
4. **Fix the standoff: 16 cm or 10.1 in?** The simulation assumes 16 cm; the 07/02/26 section assumes ~10.1 in from the shim-coil constraint and reads its answer off that column.
5. **Simulate the composite sequence** before believing option C's 0.069 rad — it is an O(ε²) scaling estimate, not a result.
6. **Re-do the field model in the near field, or bound the error.** Every candidate sits inside its own Rayleigh distance here — the 20 dBi horn by 7×. Two smaller horns are much closer to valid, which is a further argument for B.
7. ⚠️ **Check the EOM / qubit frequency coincidence.** The repump EOM sideband at "9.2 GHz" *is* 9.192631770 GHz, the qubit frequency — a coherent-crosstalk path addressed nowhere in the notes.

---

*[github.com/wenhan-hua/mw-drive-control](https://github.com/wenhan-hua/mw-drive-control) — figures, the scripts every number comes from, and condensed transcripts of both source notes. Horn geometry and power: `horn-array/`; the error budget: `scripts/gate_errors.py`.*
