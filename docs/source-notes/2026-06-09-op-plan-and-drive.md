# 06.09-23.26 | OP plan recap + drive

*Condensed transcript. Three separate subjects: the OP AOM, the OP EOM, and the
microwave horn + drive for the transverse qubit gate.*

---

## AOM (from AA / Quanta-Tech)

Part: `Quanta-Tech_AOM_Q260305-UNIV-ILLINOIS-MT250`
([MT250 datasheet](https://aaoptoelectronic.com/wp-content/uploads/2024/03/MT250-Ax-xx-%E2%80%93-MT250-BxAx-xx-d224.pdf))

- The frequency shift is **250 MHz**, meaning we need to operate it **before the TA** (which is fine).
- The base plate of the AOM is not usual, so a **custom adapter plate** is needed to mount it (*separate project*).
- **The drive:**
  - Initial discussion was to use a mixer plus the spare Timebase channel for OP.
  - Current channel occupancy — 5 channels total: 1 × general power control, 1 × 2D MOT, 1 × 2D PGC for loading, 1 × 3D MOT. The last channel can be reserved for the mixer to get the right frequency for the AOM.
  - The original plan was a mixer combining 50 MHz and 200 MHz.
  - **Resolved:** the Timebase channel actually has an operating bandwidth of **10–400 MHz**. No extra RF drive needs to be purchased, and no mixer is needed.

---

## EOM (Qubig) drive

- The frequency is **9.2 GHz**. Since it is also from Qubig, we need a drive that can be a copy of the previous one for the repump.
- Recap of the previous MOT repump EOM drive:
  - Eval board: **LMX2592EVM**
  - Amp: **QPA2610**, 2 W X-band power amplifier
  - Pre-amp: [Mini-Circuits ZJL-153+](https://www.minicircuits.com/pdfs/ZJL-153+.pdf)

---

## Microwave horn + drive for the transverse qubit gate

We definitely have **B-field variation** (across travel) and **non-uniformity**
(across the array) → Cs clock-frequency variation; and **microwave intensity
variation / non-uniformity** during transport. The remaining question is how to
minimize both, from three directions:

- **B-field side** — shim-coil design
- **microwave side** — better choice of waveguide / alignment
- **dynamic correction / modulation** — Caltech mentioned **SCROFULOUS**: Cummins, H. K., Llewellyn, G. & Jones, J. A. *Tackling systematic errors in quantum logic gates with composite rotations.* Phys. Rev. A **67**, 042308 (2003)

…and what functions the device must have to enable these techniques — I/Q
modulation (?). The IQ mixer output is approximately

$$V_\mathrm{RF}(t) = I(t)\cos(\omega_\mathrm{LO}t) - Q(t)\sin(\omega_\mathrm{LO}t)$$

so by programming the AWG channels as

$$I(t)=A(t)\cos\phi(t), \qquad Q(t)=A(t)\sin\phi(t)$$

you get control of amplitude $A(t)$, phase $\phi(t)$, frequency detuning (through
changing $\phi(t)$ versus time), and pulse shape (through $A(t)$).

### Option 1: normal RF source + AWG (by I/Q mixer), sharing the same clock

```
10 MHz reference
  → microwave synthesizer LO near 9.0–9.2 GHz
  → IQ mixer / IQ modulator      I ← AWG Ch1,  Q ← AWG Ch2
  → bandpass / cleanup filter
  → switch / attenuator
  → power amplifier
  → horn / waveguide
```

- Same MW synthesizer.
- **I/Q mixer** candidates:
  - [Marki MMIQ-0218HXPC](https://www.mouser.com/ProductDetail/Marki-Microwave/MMIQ-0218HXPC) — ~12 weeks lead time, $2.1k
  - [HASCO HMQ3531](https://www.hasco-inc.com/mixers/iq-mixer-iq-modulator-sma-female-8-ghz-to-18-ghz-with-if-range-of-dc-to-1-ghz-lo-power-10dbm-to-16dbm/) — 8–18 GHz, IF DC–1 GHz, LO +10 to +16 dBm. No lead time, $1.5k
- **Horn:** if the horn is aligned along the length of the glass cell, the hard spatial constraints are L < 11 in (total, including SMA), W < 4 in, H < 3.5 in (height difference objective → dynamic table ≈ 1.8 in, so H < 2 × that).

Same candidate table as the EM-simulation note (PE1WAN090-20SF, PE9856B-20 /
FM9856B-20, PEWAN090-15ELSF, PE9856B/SF-10, PEWAN090-20ELSF) — see
[the EM note](2026-06-26-em-horn-simulation.md#orientation-the-two-basic-choices).
Mechanical specifications quoted for PE1WAN090-20SF: length 4.724 in
[119.99 mm], width 4.724 in [119.99 mm], height 12.72 in [323.09 mm], weight
1.18355 lbs [536.85 g].

### Option 2: copy of Caltech

- **Stanford Research Systems SG386** (modulated by AWG) — $9k
- External I/Q modulation is needed.
- With the optional frequency doubler the highest frequency is **8.1 GHz** — still not ideal.
- Without the SRS doubler the frequency goes to **6.1 GHz**, which is enough if we plan on an external doubler.
- **Amplifier:** Caltech used **10 W** of microwave power (Qubig "QDA").
  - 'QDA' is not on the Qubig website — probably another series, QDB or QDX.
  - `QPA1013D` is not available; DigiKey also only sells die.
  - A quote request was sent to Qubig.
  - An alternative option is a lower-power version (**12 W**).
- Caltech's geometry: *"a 10-dBi-gain pyramidal horn emits the microwave field on the atom array at a distance of 15 cm"* — the choice of horn is not mentioned.
- Needed accessories: an SMA-to-WR90 convertor (a cheaper option was also found); 20 dBi, 10 dBi and 25 dBi horn options.
- **The Fairview 20 dBi horn gives 10 dB more gain than the Pasternack 10 dBi horn** — for the same input power and distance, about **10× higher microwave intensity** in the main beam, or about **3.16× higher field amplitude**.
- Larger dBi → better intensity but smaller beam size, needing perfect pointing accuracy for good field uniformity. Smaller dBi → larger spread, more tolerant to pointing. *Distance here means from the mouth of the horn.*

| Gain | Typical 3 dB beamwidth | Meaning |
|---|---|---|
| 10 dBi | ~47° H × 48.5° V | very wide beam, best transverse coverage |
| 15 dBi | ~29.3° H × 29° V | medium-wide |
| 20 dBi | ~16.5° H × 16.5° V | narrower, stronger directionality |
| 25 dBi | ~8° H × 8° V | very narrow beam, high field near beam centre |

### Appendix 1: other resources

`XiaoLi_Thesis.pdf` and `file-bea20.pdf`, with figures *(in the Notion page)*.

### Appendix 2: a straight hollow rectangular waveguide vs a flared horn

Four simulated cases *(figures in the Notion page)*. The trend is very clear:

- 10 dBi-sized mouth → strongest diffraction / fastest spreading
- 20 dBi-sized mouth → much tighter propagation
- 25 dBi-sized mouth → even tighter, least spreading
- A PE1WAN090-20-like horn sits very close to the 20 dBi-sized rectangular guide outside the mouth, because in this idealized model they share essentially the same aperture width and aperture-field class.

### Appendix 3: phase-noise consideration

**Method A**

```
10 MHz / 100 MHz clean reference
  → LMX2594 near 9.0–9.2 GHz
  → Marki MMIQ-0218HXPC IQ mixer     I ← AWG Ch1,  Q ← AWG Ch2
  → filter / switch / attenuator / amplifier
  → horn
```

TI's closed-loop phase-noise plot for the LMX2594 at 9.0 GHz lists approximately
**−108.9 dBc/Hz at 10 kHz**, **−111.4 dBc/Hz at 100 kHz**, and **−123.1 dBc/Hz
at 1 MHz** offset ([datasheet](https://www.ti.com/lit/ds/symlink/lmx2594.pdf), p. 14).

But this requires a good clock — the on-board reference is not good enough.
Potential options: **Z-Communications REF100ECA-O**, **DS Instruments FRXO100**.

**Method B**

```
10 MHz reference
  → SG386 around 4.596 GHz
  → SG386 external I/Q modulation from AWG
  → external doubler
  → filter → amplifier → horn
```

The SG380 manual gives SG386 phase noise at 1 GHz as **−114 dBc/Hz at 20 kHz**
offset, and says phase noise scales by 6 dB/octave to other carrier frequencies.
"6 dB/octave" means

$$\text{phase noise penalty} = 20\log_{10}\left(\frac{f_2}{f_1}\right)$$

because $20\log_{10}(2) = 6.02\ \mathrm{dB}$. Going from 1 GHz to 4.6 GHz costs
about $20\log_{10}(4.6) \approx 13.3\ \mathrm{dB}$, and doubling from 4.6 to
9.2 GHz costs another 6 dB, so a rough estimate for the SG386 + doubler path is

$$-114 + 13.3 + 6 \approx -94.7\ \mathrm{dBc/Hz}$$

at 20 kHz offset near 9.2 GHz.

| Item | LMX2594 + Marki IQ mixer | SG386 + I/Q + doubler |
|---|---|---|
| Microwave generation | direct near 9.2 GHz | generate ~4.6 GHz, then double |
| Doubler penalty | none | ~+6 dB phase-noise penalty |
| Manual/datasheet phase-noise evidence | LMX2594: ~−109 dBc/Hz at 10 kHz, ~−111 dBc/Hz at 100 kHz, 9 GHz output | SG386: −114 dBc/Hz at 20 kHz at 1 GHz; scales 6 dB/octave |
| Estimated near 9.2 GHz, ~20 kHz offset | around −109 to −111 dBc/Hz scale | roughly −95 dBc/Hz |
| I/Q control | external Marki IQ mixer + AWG | built-in SG386 I/Q option + AWG |
| Flexibility | very flexible; easy to change IF dynamically | also flexible, but tied to the SG386 I/Q implementation |
| Main risk | needs a very clean reference and proper LO drive to the mixer | doubler adds phase noise and spurs; more expensive |
