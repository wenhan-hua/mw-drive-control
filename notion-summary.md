# Microwave drive & control — review summary

Transverse MW gate on the transported Cs array: the choice and placement of the MW horn, and the synthesizer / I/Q / amplifier chain that drives it. Reviewed from the `06.09-23.26 | OP plan recap + drive` and `06.26.26 | EM intensity simulation on various MW horn config` notes.

**Cs clock** |3,0⟩ ↔ |4,0⟩ at 9.192631770 GHz  ·  **λ** 3.26 cm  ·  **travel** 11 cm  ·  **ROI** 11 cm × 1 mm  ·  **horns** WR-90, 8.2–12.4 GHz

---

## 1. Big picture: where the whole thing stands

The end-to-end chain, with each stage marked by how settled it is. Everything downstream of the amplifier is still open, and all of it waits on one missing number.

![Big picture: the chain from reference to atoms, with status per stage](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-01-big-picture.png)

⚠️ **One missing number gates the rest: no required Rabi frequency, so no power budget** — and without it neither the amplifier nor the horn can be chosen.

---

## 2. The geometry: three ways to point the horn

Plan view, each panel to scale. The array travels 11 cm along the cell; the horn stands off 16 cm from the centre of travel. Tilt 0° = down the cell axis, 90° = in from the side.

![Three plan views: horn at 0°, 30° and 90° to the cell axis](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-02-geometry.png)

Tilt is one continuous knob, and 0° / 90° are its endpoints — the notes' 30° belongs to the 20 dBi horn, which the next figure eliminates. What is left to choose is the **standoff**.

---

## 3. What fits: horn footprint vs the stated envelope

Plan footprint (length × width, inches), all drawn from the SMA end at a common origin, against the dashed L < 11 in / W < 4 in limit. Height is separate: 1.8 / 3.3 in pass the 3.5 in limit.

![Horn footprints to scale against the envelope; the 20 dBi horn overflows on both axes](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-03-fits.png)

❌ The 20 dBi horn **does not fit** — 11.25 in long and 4.4 in wide against limits of 11 and 4. It is labelled both "most promising" and "NEAR-MISS" in the same note. **No 20 dBi horn in the list fits.**

---

## 4. The 20.9% is the standoff, not the simulation

Rabi frequency across the 11 cm at 0° tilt, normalised to its own mean. Pure geometry: Ω ∝ 1/r with r = R + x. No gain appears anywhere in it.

![Normalised field across the travel at 16 cm and 25.65 cm standoff](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-04-20-9-is-the-standoff.png)

✅ This model reproduces the simulated 20.9% exactly, so the gain-independence is **true by construction**, not a finding. The knob is the standoff: **10.1 in gives 12.6%** — nearly half — for 0.62× the Rabi frequency.

---

## 5. Where the model stops being valid

The simulation uses a far-field 1/r² pattern, which needs distances beyond the Rayleigh distance 2D²/λ. Bars show each horn's near field; the two dashed lines are the standoffs actually under consideration.

![Near-field extent per horn against the 16 cm and 10.1 in standoffs](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-05-the-model-stops-being-valid.png)

❌ Every candidate sits **inside its own near field** at these distances, and the 20 dBi horn — the one being selected — misses by **7×**. Its reactive near field alone reaches 17.9 cm, past the 16 cm standoff the simulation assumed.

---

## 6. What actually dominates the gate error

Everything converted to the same unit: rotation-angle error on a π pulse. A fractional Rabi error ε costs επ. Phase noise is integrated over 1 kHz – 1 MHz with L(f) held flat at its quoted value, which overestimates it.

![Error budget: field non-uniformity dwarfs phase noise](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-06-actually-dominates-the-gate-er.png)

Field non-uniformity beats phase noise by **1–2 orders of magnitude**. The bars for phase noise are hairlines because that is the result — **it does not pick between the two drive options.**

---

## 7. The two drive chains

Method A generates at the transition frequency. Method B generates at half and doubles, because the SG386 cannot reach 9.19 GHz — 6.1 GHz bare, 8.1 GHz with its own doubler.

![Block diagrams of Method A and Method B](https://raw.githubusercontent.com/wenhan-hua/mw-drive-control/main/figures/fig-07-two-drive-chains.png)

✅ I/Q is **not optional** — it is the only block that can absorb the 0.66 rad from figure 6, via composite pulses. On everything that does separate the two, **Method A wins**: reaches the frequency directly, ~1/5 the cost, in stock, and already proven as the repump EOM drive.

---

## 8. The three candidates, every constraint at once

Rabi values at 10.1 in are the notes' 16 cm figures rescaled by the model's own Ω ∝ 1/r.

|  | 10 dBi PE9856B/SF-10 | 15 dBi PEWAN090-15ELSF | 20 dBi PEWAN090-20ELSF |
| --- | --- | --- | --- |
| Fits L<11 / W<4 / H<3.5 in | ✅ yes | ✅ yes | ❌ no — L and W |
| Far field at 10.1 in | ✅ yes, 17 cm | ❌ no, 38 cm | ❌ no, 120 cm |
| Ω/2π at 10.1 in (model) | ⚠️ 2.32 kHz | ⚠️ 4.13 kHz | ✅ 7.36 kHz |
| π time | ⚠️ 215 µs | ⚠️ 121 µs | ✅ 68 µs |
| Optimal tilt at 10.1 in | 90° | 72° | 30° |
| Keeps the optical axis | ✅ yes | ✅ yes | ❌ no |
| **Verdict** | ⚠️ weakest field | ✅ **only one that passes** | ❌ no part exists |

The notes land on 20 dBi. **15 dBi PEWAN090-15ELSF is the only candidate that passes every stated constraint** — slower, with the error budget then carried by composite pulses rather than by geometry. It turns on the power budget, which does not exist yet.

---

## What to settle next

**Blocking the BOM**

1. **State the required Rabi frequency and write the power budget.** Everything depends on P_acc, which neither note gives, and Ω ∝ √P_acc. Target π time → required Ω → required B_peak → required flux → P_acc, then back out cable, connector, transition and mismatch losses. This decides 2 W vs 10 W vs 12 W.
2. **Fix the standoff: 16 cm or 10.1 in?** The simulation assumes 16 cm; the 07/02/26 section assumes ~10.1 in from the shim-coil constraint and reads the final answer off that column. At 10.1 in the Rabi numbers are 0.62×, while 0° non-uniformity improves from 20.9% to 12.6%.
3. **Decide whether the envelope or the 20 dBi horn gives way.** Either the limits are softer than stated, or the answer is 15 dBi, or the fallback is an open-ended WR-90 guide — appendix 2 shows it behaves like the horn just outside the mouth.

**Changes the numbers**

1. **Re-do the field model in the near field, or bound the error.** Every candidate is inside its own Rayleigh distance at these standoffs.
2. **Put the polarization projection into the uniformity metric.** The clock transition needs B_mw ∥ B₀ (Δm_F = 0). The tilt scan minimises RMS of |B|, but tilt is exactly what changes the projection across the travel, so the intensity optimum need not be the gate optimum.
3. **Quantify how much composite pulses can absorb**, at 12.6% vs 20.9%, and at what cost in pulse length — composite sequences run 3–5× longer, against transport time and coherence.
4. ⚠️ **Check the EOM / qubit frequency coincidence.** The repump EOM sideband at "9.2 GHz" *is* 9.192631770 GHz, the qubit frequency — a coherent-crosstalk path addressed nowhere in the notes.
5. **Add the missing chain blocks** before ordering: SMA→WR-90 transition, isolator between PA and horn, directional coupler + power monitor, and a stated clock-distribution scheme for AWG + synth + sequencer.

---

*Full review: [github.com/wenhan-hua/mw-drive-control](https://github.com/wenhan-hua/mw-drive-control) — figures, the scripts every number comes from, and condensed transcripts of both source notes.*
