# Microwave drive & control — review summary

Transverse MW gate on the transported Cs array: how the microwave gets made, and where the horn goes. Reviewed from the `06.09-23.26 | OP plan recap + drive` and `06.26.26 | EM intensity simulation on various MW horn config` notes.

**Cs clock** |3,0⟩ ↔ |4,0⟩ at 9.192631770 GHz  ·  **λ** 3.26 cm  ·  **travel** 11 cm  ·  **ROI** 11 cm × 1 mm  ·  **horns** WR-90, 8.2–12.4 GHz

---

## 1. Big picture: where the whole thing stands

The chain from reference to atoms, each stage marked by how settled it is.

![The chain from reference through synthesizer, I/Q mixer and amplifier to a horn radiating onto the Cs array; everything from the amplifier onwards is open](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-01-big-picture.png)

⚠️ Everything from the amplifier rightwards is open, and all of it waits on one missing number: **nobody has written down the Rabi frequency the gate needs**. Without it there is no power budget, and without a power budget neither the amplifier nor the horn can be chosen.

---

## 2. What the “20.9%” actually means

This is the number both notes quote, so it is worth being concrete. The horn sits a fixed distance away, so an atom at the near end of the travel is **10.5 cm** from it and one at the far end is **21.5 cm** — twice as far. The drive strength falls as 1/distance, so it spans a factor of 2.05 end to end.

![The near atom is 10.5 cm from the horn and the far one 21.5 cm; a pulse timed for the middle over-rotates one end to 1.46 pi and under-rotates the other to 0.71 pi](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-02-the-20-9-actually-means.png)

So **one pulse cannot flip every atom**. Timed for the middle of the array, it turns the near end 1.46× too far and the far end only 0.71× of the way:

| | rotation | flips |
|---|---|---|
| far end | 0.71π | 81% of the time |
| middle | 0.96π | 99.6% |
| near end | 1.46π | **56%** |

⚠️ **20.9% is the RMS of that spread.** It is a property of the standoff, not of the horn — all three gains give the same number, which is why the note's scan found gain made no difference to it. Moving the standoff out to 10.1 in cuts it to 12.6% on its own.

---

## 3. What actually dominates the gate error

Every term converted into the same unit: the rotation-angle error it puts on a π pulse. A fractional Rabi error ε costs ε·π radians. Phase noise is integrated 1 kHz – 1 MHz with L(f) held flat at its quoted value, which overestimates it.

![Error budget: the geometric terms are 0.4 to 0.9 radians, the phase-noise terms 0.005 and 0.026](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-03-actually-dominates-the-gate-er.png)

| term | what it is | error | vs Method A |
|---|---|---|---|
| Polarization projection | if B₀ lies along the transport — **never costed** | 0.914 rad | 183× |
| Field spread 20.9% | 1 × 20 dBi at 16 cm, the notes' case | 0.657 rad | 131× |
| Field spread 14.8% | 2 × 15 dBi array at 18° | 0.465 rad | 93× |
| Field spread 12.6% | moving the standoff out to 10.1 in | 0.396 rad | 79× |
| Phase noise, Method B | SG386 + external doubler, −94.7 dBc/Hz | 0.0259 rad | 5.2× |
| Phase noise, Method A | LMX2594 direct, −109 dBc/Hz | 0.0050 rad | 1× |

Three things follow.

**Geometry beats the synthesizer by two orders of magnitude.** The phase-noise bars are hairlines because that is the result — so **phase noise does not pick between the two drive options**. Frequency reach, cost and lead time do.

**There is a term nobody has costed, and it is the biggest one.** The clock transition is driven by the component of B_mw along B₀ (Δm_F = 0), and B_mw is transverse to the propagation direction. If B₀ lies along the transport, a horn looking down the cell axis couples to the transition *not at all* — the projection is exactly zero — and at any workable angle the projection varies across the travel by more than the 1/r term the notes were optimising. The notes' uniformity metric is the RMS of |B|, which does not contain this at all.

**The fix is not a better synthesizer.** It is either geometry (section 4) or composite pulses — a SCROFULOUS-type sequence absorbs amplitude errors of this size, at a cost of 3–5× in pulse length, paid out of the transport time and the coherence budget.

---

## 4. The horn question has reopened — it needn't be one horn

The notes pick a single 20 dBi horn (`PEWAN090-20ELSF`) that is over the stated envelope on two axes at once — 11.25 in long against L < 11, and 4.40 in wide against W < 4 — and is marked both "most promising" and "NEAR-MISS" in the same note. No 20 dBi horn in that candidate list fits.

But a horn's distance to an atom depends only on where it sits along the cell axis and how far it stands off it. **Horns sharing one transverse plane are therefore the same distance from every atom**, so one synthesizer drives them all in phase and their fields add in amplitude, not in power.

![Left: the notes' single horn down the cell axis. Right: two horns, one either side of the cell at 18 degrees, which fit the envelope and give more field](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-04-horn-question-has-reopened.png)

| | 1 × 20 dBi, on axis | 2 × 15 dBi, either side at 18° |
|---|---|---|
| Field at the atoms | ⚠️ 11.80 kHz | ✅ 12.61 kHz |
| Spread across the travel | ❌ 20.9% | ✅ 14.8% |
| π time | ✅ 42 µs | ✅ 40 µs |
| Fits L<11 / W<4 / H<3.5 in | ❌ no — 11.25 × 4.40 | ✅ yes — 5.2 × 2.5 × 1.8 |
| Amplifier needed | ⚠️ all of it in one | ✅ 3 dB less, and split |
| **Part exists and fits** | ❌ **no** | ✅ **yes** |

✅ **Two 15 dBi horns, one either side of the cell, beat the single 20 dBi horn on field and on uniformity at the same time**, out of parts that fit with room to spare. The envelope problem dissolves rather than being argued with. An array of n horns is also worth 10·log₁₀(n) dB of amplifier — 3 dB for two, 6 dB for four — which at 9.2 GHz is the cheapest gain available.

Worked out in full, including what *not* to do (horns at opposite ends of the travel interfere, and the spread goes to 45%), in **mw-horn-array**.

---

## Appendix — the two drive chains

Settled, and recorded here rather than argued above. Method A generates at the transition frequency; Method B generates at half and doubles, because the SG386 cannot reach 9.19 GHz — 6.1 GHz bare, 8.1 GHz with its own doubler.

![Block diagrams of Method A, LMX2594 direct, and Method B, SG386 plus an external doubler](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-05-appendix.png)

✅ **I/Q is not optional** — it is the only block that can absorb the 0.66 rad from section 3, through composite pulses. On everything that separates the two, **Method A wins**: reaches the frequency directly, about 1/5 the cost, in stock, and already proven in the lab as the repump EOM drive.

---

## What to settle next

**Before anything can be ordered**

1. **Write down the Rabi frequency the gate needs, and then the power budget.** Everything depends on the accepted power, which neither note gives, and Ω ∝ √P. Target π time → required Ω → required B field → required flux → accepted power, then back out cable, connector, waveguide-transition and mismatch losses. This is what decides 2 W vs 10 W vs 12 W, and how many horns to split it across.
2. **Measure which way B₀ points.** Section 3. If it lies along the transport, a horn on the cell axis drives the qubit not at all, and the geometry has to move. Both notes place the horn on or near the axis, so B₀ is presumably *not* along the transport — but that is an inference from their own figures, not something either note states. Five minutes at the bench.
3. **Pick the standoff: 16 cm or 10.1 in?** The simulation assumes 16 cm; the 07/02/26 section assumes ~10.1 in from the shim-coil constraint and reads its final answer off that column. At 10.1 in the field is 0.62× and the spread improves from 20.9% to 12.6%.

**Changes the numbers**

4. **Re-do the field model in the near field, or bound the error.** Every candidate sits inside its own Rayleigh distance at these standoffs — the 20 dBi horn by 7×, with its reactive near field alone reaching 17.9 cm, past the 16 cm standoff the simulation assumed. Two smaller horns are much closer to valid here than one big one, which is a further argument for the array.
5. **Put the polarization projection into the uniformity metric**, and re-run the angle scan on the coupled field rather than on |B|.
6. **Quantify how much composite pulses can absorb**, at 14.8% vs 20.9%, and what they cost in pulse length against the transport time and the coherence budget.
7. ⚠️ **Check the EOM / qubit frequency coincidence.** The repump EOM sideband at "9.2 GHz" *is* 9.192631770 GHz, the qubit frequency — a coherent-crosstalk path addressed nowhere in the notes.
8. **Add the missing blocks before ordering:** SMA→WR-90 transition, isolator between the amplifier and the horn, directional coupler and power monitor, a splitter or a second amplifier if the array is adopted, and a stated clock-distribution scheme for AWG + synthesizer + sequencer.

---

*Full review: [github.com/wenhan-hua/mw-drive-control](https://github.com/wenhan-hua/mw-drive-control) — figures, the scripts every number comes from, and condensed transcripts of both source notes. Horn geometry: [github.com/wenhan-hua/mw-horn-array](https://github.com/wenhan-hua/mw-horn-array).*
