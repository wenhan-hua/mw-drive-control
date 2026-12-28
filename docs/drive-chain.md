# The drive chain — review

Reviews the "Microwave horn + drive for the transverse qubit gate" section and
appendix 3 of [source-notes/2026-06-09-op-plan-and-drive.md](source-notes/2026-06-09-op-plan-and-drive.md).
The two OP items on the same page (AOM, EOM) are reviewed at the end.

## What the drive has to do, and why

The horn study says the field varies by ~21% RMS across the 11 cm travel and
that gain cannot fix it ([horn-geometry.md](horn-geometry.md)). A fractional
Rabi error ε is a rotation-angle error of επ on a π pulse, so 20.9% RMS is
**0.66 rad** of rotation error — a gate that simply does not close. The best
geometry available ([horn-array/](../horn-array/)) gets the spread down to 7.9%
RMS, which is still **0.59 rad at the worst atom**: better, and nowhere near
enough.

There are only three ways out, and the notes name all three: flatten the B field
(shim coils), flatten the microwave field (geometry), or **correct the residual
in the pulse**. The third is what sets the requirement on the electronics.
Composite rotations — SCROFULOUS (Cummins, Llewellyn & Jones, *Phys. Rev. A*
**67**, 042308 (2003)) and its relatives — suppress exactly this class of
systematic amplitude error, and they need arbitrary **A(t)** and **φ(t)** within
a pulse. With an I/Q mixer fed from two AWG channels,

$$V_\mathrm{RF}(t) = I\cos\omega_\mathrm{LO}t - Q\sin\omega_\mathrm{LO}t,\qquad
I = A\cos\phi,\;\; Q = A\sin\phi$$

gives amplitude, phase, detuning (as dφ/dt) and pulse shape from the same two
channels. **So "I/Q modulation (?)" in the notes resolves to: yes, required** —
not as a convenience, but because it is the only part of the chain that can
absorb what the geometry cannot remove. This is the single most
important link between the two notes and it is worth stating plainly: *the horn
study is what makes I/Q non-optional.*

### What the composite pulse is actually worth — simulated, not cited

Simulated with explicit SU(2) propagators
([`scripts/composite_pulse.py`](../scripts/composite_pulse.py)). A segment of
nominal angle θ at drive phase φ, with fractional amplitude error ε and reduced
detuning d = Δ/Ω, rotates by θ·N about ((1+ε)cos φ, (1+ε)sin φ, d)/N with
N = √((1+ε)² + d²); a sequence is the ordered product. **SCROFULOUS is three π
pulses at phases 60° / 300° / 60°** — three π pulses at a shared phase would be
one π pulse (3π ≡ π), and tipping the middle one keeps the net rotation a π while
making the three segments' first-order sensitivities cancel. That it really is a
π is checked, not assumed: at ε = 0, all three sequences flip |0⟩ → |1⟩ with
P = 1.000000000.

Fed with the real field profile from the recommended geometry — 201 atoms over
11 cm, ε from −0.189 to +0.081, RMS 0.0795:

| sequence | length | worst atom, state | worst atom, gate | as an angle |
|---|---:|---:|---:|---:|
| bare π | 77 µs | 8.55e−2 | 8.55e−2 | 0.5933 rad |
| **SCROFULOUS** | 230 µs | 6.24e−4 | 5.63e−3 | 0.1503 rad |
| BB1 | 383 µs | 2.69e−4 | 4.03e−4 | 0.0402 rad |

Measured scaling of **gate** infidelity (1 − F² on the propagator), fitted rather
than quoted: **ε²·⁰⁰ → ε⁴·⁰⁰ → ε⁶·⁰⁰**. On the **population** measure
(1 − P(flip), what atom counting shows) SCROFULOUS reads ε⁶·⁰⁰ instead, two
orders better, because a π pulse driven from a pole is blind to part of the
residual — which is the point a citation alone would have hidden. Use the state
column for a single π pulse measured by counting; use the gate column when the
pulse sits inside a Ramsey sequence or a longer gate.

**The price is length**, and it has to fit under two ceilings neither note
states: the transport time and the coherence time. **Time-optimal modulation is
how that length is paid down** while the suppression is kept — and it is the one
thing here that cannot yet be computed, because it needs the required π time and
a measured coherence time first.

## Method A vs Method B

| | **Method A** — LMX2594 direct | **Method B** — SG386 + doubler |
|---|---|---|
| Generation | PLL synth directly at 9.0–9.2 GHz | SG386 at ~4.596 GHz, then ×2 |
| I/Q | external mixer (Marki MMIQ-0218HXPC $2.1k / 12 wk, **or HASCO HMQ3531 $1.5k, in stock**) | SG386 built-in I/Q option + AWG |
| Reference | needs an external clean 10/100 MHz — on-board ref is **not** good enough (Z-Comm REF100ECA-O, DS Instruments FRXO100) | 10 MHz reference |
| Phase noise near 9.2 GHz | ~−109 dBc/Hz @ 10–100 kHz | ~−94.7 dBc/Hz @ 20 kHz |
| Synth cost | LMX2594 eval board, ~$0.3k class | SG386 **$9k** + doubler |
| Main risk | clean reference and correct LO drive level into the mixer | doubler adds phase noise and spurs |
| Lab precedent | **yes** — the MOT repump EOM drive is this chain (LMX2592EVM + QPA2610 + ZJL-153+) | none |

### The phase-noise arithmetic checks out, but it decides nothing

The scaling in appendix 3 is right: −114 dBc/Hz at 1 GHz, +20log₁₀(4.596) =
+13.2 dB to carrier, +6.0 dB for the doubler → **−94.7 dBc/Hz** at 20 kHz near
9.2 GHz. Method A is ~14 dB better. Two refinements:

- The comparison is slightly off-offset — the SG386 number is at 20 kHz, the LMX2594 numbers at 10 kHz and 100 kHz. Since the LMX2594 plot is nearly flat across that decade (−108.9 → −111.4), ~−109 dBc/Hz is the fair 20 kHz figure, so the 14 dB gap stands.
- **20 kHz is the right offset to be looking at**, which the notes do not say but should: with π times of 77 µs bare and 230 µs under a composite sequence, the gate bandwidth is 1/T ≈ **4–13 kHz**, so noise at a few tens of kHz is what lands inside the gate.

Converting both to an RMS phase error over 1 kHz – 1 MHz
([outputs/error-budget.txt](../outputs/error-budget.txt), flat-L(f) fill, which
overestimates):

| Error source | rotation-angle error | relative |
|---|---|---|
| **Rabi RMS 20.9%** (the notes: 20 dBi at 16 cm) | **0.657 rad** | **131×** |
| **Rabi spread 7.9%, worst atom** (two 15 dBi, sequential) | **0.593 rad** | **119×** |
| the same, after a SCROFULOUS π | 0.150 rad | 30× |
| phase noise, Method A | 0.0050 rad (0.29°) | 1× |
| phase noise, Method B | 0.0259 rad (1.49°) | 5.2× |
| B₀ detuning, 100 mG of coil drift at 5 G | 0.131 rad | 26× |

**Both options' phase noise is two orders of magnitude below the field
non-uniformity.** Method B's 14 dB penalty is real and still irrelevant next to
the dominant term. The notes frame the choice as a phase-noise contest and then
pick on phase noise; on this budget phase noise does not separate them. Note
also that a **static** phase offset costs nothing at all on a bare π pulse — a π
rotation about any equatorial axis still flips the qubit — so phase error only
becomes a population error inside a composite sequence, where it grows as
√(segments): 0.0050 → 0.0087 → 0.0112 rad for bare → SCROFULOUS → BB1. It goes
*up* as the intensity term comes down, and is still 17× below it.

> ⚠️ **Assumed throughout, and doing more work than any other assumption here:
> the drive is exactly on resonance.** The detuning row is coil *drift* only. A
> static calibration error, a missing second-order Zeeman correction (+10.69 kHz
> at 5 G — **1.6× the Rabi frequency**), a synthesizer frequency error or an AC
> Stark shift from the trap would each add directly, and none is in the model.
> **No composite pulse absorbs a static detuning**: against one, SCROFULOUS is
> about 4× *worse* than a bare pulse, because it spends three times as long being
> off resonance. See [composite_pulse.py](../scripts/composite_pulse.py) and
> [outputs/composite-pulse.txt](../outputs/composite-pulse.txt).

### What does separate them

1. **Frequency coverage.** The SG386 tops out at 6.1 GHz bare, 8.1 GHz with the SRS doubler — *neither reaches 9.1926 GHz*. Method B is therefore not "SG386", it is "SG386 **plus** an external doubler, plus a filter to kill the fundamental and the ×3", and the doubler is an unpriced item in the notes. Method A reaches the frequency with no extra stage.
2. **Cost.** ~$9k + doubler + filter versus ~$1.8k (HASCO mixer + eval board) + reference. Roughly 4–5×, for the worse phase noise.
3. **Precedent.** The lab's repump EOM drive is already Method A's topology with the same vendor parts. Method A reuses a known-good chain and adds one block (the I/Q mixer); Method B is new in every block.

**Recommendation: Method A, with the HASCO HMQ3531.** It is cheaper, cleaner,
reaches the frequency directly, has in-stock lead time, and matches a chain the
lab has already built. The one thing it genuinely requires is the external
reference, and that is a ~$0.5k item with two candidates already identified.
Method B's only real advantage is that the I/Q is integrated, which the 12-week
Marki lead time would have made attractive — but the HASCO part removes that
argument.

### The amplifier is the open item

Caltech used 10 W (Qubig "QDA"). That part number is not on Qubig's site; QDB or
QDX are the likely series, and a quote request has gone out. QPA1013D is
unavailable (DigiKey die only). A 12 W alternative exists.

The power budget now exists (`horn-array/scripts/power_budget.py`), and it
narrows the choice without closing it. At the recommended geometry — two 15 dBi
horns above the travel, fired one at a time, so the amplifier only ever sees one
horn's load:

| accepted / horn | amp output, +3.7 dB | with 3 dB headroom | Ω/2π | π time |
|---:|---:|---:|---:|---:|
| **1.09 W** | **2.56 W** | **5.10 W** | **6.54 kHz** | **77 µs** |
| 4.36 W | 10.22 W | 20.39 W | 13.07 kHz | 38 µs |

**The 10 W part covers 77 µs twice over and does not cover 40 µs at all.** Ω goes
as √P, so every halving of the π time costs 4× the power. Note the gap in the
notes' own numbers that this resolves: the repump drive uses a **2 W** QPA2610
while the gate plan assumes **10 W**, and 5× in power is 2.2× in Rabi — 2 W is
not enough for either row above.

What is still missing is not the budget but its **input**: no *required* π time
has been stated anywhere, so 5.1 W is what this geometry at 1.1 W implies rather
than what the experiment demands. And the target has to be met *after* a
composite sequence has tripled the pulse length — 77 µs bare becomes 230 µs under
SCROFULOUS.

### Chain items not yet in the notes

The block diagram lists filter, switch, attenuator, amplifier. Missing and worth
adding before ordering:

- **An SMA→WR-90 transition** (mentioned in the horn options, not in the chain) and its loss.
- **Isolator or circulator** between PA and horn — a horn pointed into a metal-and-glass chamber at 25 cm reflects, and a 10 W PA does not want that back.
- **A directional coupler + power monitor** after the PA, so delivered power is a measured quantity rather than an assumed one. Given that $P_\mathrm{acc}$ is the unstated parameter in the whole field calculation, this is how it stops being unstated.
- **An SPDT switch** that alternates the two horns. Sequential firing is what makes the two-horn arrangement worth building, and it needs the switch to settle fast against a 77 µs pulse and both arms calibrated to the same delivered power — an imbalance re-introduces exactly the first-order error the arrangement cancels.
- **Where the AWG, the synth and the experiment sequencer share a clock.** "Sharing the same clock" is in option 1's title but no distribution scheme is given; I/Q phase coherence across a composite pulse depends on it.

## The two OP items on the same page

These are separate from the gate drive and are in better shape.

**OP AOM (AA / Quanta-Tech MT250), 250 MHz** — closed. The question was whether a
mixer was needed to reach 250 MHz from the 50/200 MHz plan; the spare Timebase
channel turns out to cover **10–400 MHz**, so no mixer and no new RF drive. Two
things remain, both already identified: the AOM must sit **before the TA** (fine,
but it fixes the layout), and the non-standard base plate needs a **custom
adapter plate**, tracked as a separate project. The channel budget is tight — the
OP AOM takes the fifth and last Timebase channel, so the next RF-driven device
needs a new source.

**OP EOM (Qubig), 9.2 GHz** — planned as a copy of the repump EOM drive
(LMX2592EVM + QPA2610 2 W + ZJL-153+). Reasonable, and the parts are known.

⚠️ **One thing to check before building it.** The repump EOM sideband at
"9.2 GHz" is the Cs ground-state hyperfine splitting — it is **the same frequency
as the qubit transition**, 9.192631770 GHz. A multi-watt amplifier and a
transmission line at exactly the qubit frequency, in the same chamber as a gate
that will be characterised at the kHz level, is a coherent-crosstalk path:
leakage from the EOM drive can drive the clock transition directly. This is
probably manageable — the EOM drive may be off during the gate, and shielding a
fibre-coupled EOM is easier than shielding a horn — but it is not addressed
anywhere in the notes, and it is cheaper to plan shielding and sequencing now
than to debug an unexplained background Rabi later.
