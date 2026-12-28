# Microwave drive & control — review

A review of the **transverse microwave gate** for the dynamically transported Cs
array: the choice and placement of the MW horn, and the synthesizer / I/Q /
amplifier chain that drives it. Built from two lab-notebook pages
(2026-06-09…23 and 2026-06-26, with additions through 07/02) — condensed,
cross-checked, and with the open items pulled to the front.

**Transition:** Cs clock `|F=3,m_F=0⟩ ↔ |F=4,m_F=0⟩`, bare **9.192631770 GHz**
(λ = 3.26 cm) · **Drive at 5 G: 9.192642456 GHz** (+10.69 kHz) · **Travel:** 11 cm ·
**B₀:** 5 G, perpendicular to the side view
**Status:** 🟡 geometry settled — two 15 dBi horns above the travel at the upper corners,
**fired one at a time**; see [horn-array/](horn-array/). One number still blocks
everything: the **required π time**, which decides between 77 µs at 1.1 W per horn and
40 µs at 4.4 W (20 W with headroom, which no quoted amplifier covers).

📊 **[visual-summary.html](visual-summary.html)** — the argument as **five figures**: where it
stands, the three options drawn, the horn arrangement, the error budget, and the composite pulse.
Start here.
📄 **[index.html](index.html)** — the same review as prose, on a single standalone web page.
📋 **[notion-summary.md](notion-summary.md)** — paste-into-Notion version. Detail lives in
collapsible sections, so the visible body is about half the length. See
[pasting it into Notion](#pasting-it-into-notion).
📐 **[horn-array/](horn-array/)** — sub-project: where the horns go, how they are driven, and
what power they need.
🖨️ **Print-ready PDFs** in [pdf/](pdf/). Regenerate with `python scripts/make_pdf.py`
(needs `markdown` + `pymupdf`; the LD protection-circuit project's `.venv` has both).

## Pasting it into Notion

Notion does **not** make toggles from pasted Markdown — a `>` line becomes a quote block and
`<details>` HTML is stripped. So the detail sections are `###` headings, which you convert in one
click each:

```bash
cat notion-summary.md | pbcopy      # plain text only; a copy from GitHub's raw
                                    # view carries HTML and Notion code-blocks the lot
```

Then in Notion: click into an empty page and press **⌘V** (not ⌘⇧V, which skips the Markdown
parser). Afterwards, for each `###` heading you want folded, click its **⠿** handle →
**Turn into** → **Toggle heading 3**. The content below it becomes the toggle's children.
There are twelve: *Where the "20.9%" comes from*, *Why they cannot be driven from one source*,
*Why a mean of two profiles is flat*, *Where to put them given a minimum height*, *How much
power*, *Parts list*, *How it was simulated*, *Fed with the real field profile*, *What it does
NOT fix*, *Polarization stops being a question*, *The three other consequences of 5 G*, and
*What the model does not contain*. Collapsed, the body is about 10 kB of the 22 kB file.

---

## Start here

| | |
|---|---|
| 📊 **[visual-summary.html](visual-summary.html)** | **The argument in five figures** — where it stands, the three options drawn, the two-horn arrangement, the error budget, and what the composite pulse costs |
| 📐 **[horn-array/](horn-array/)** | **Sub-project**: two horns above the travel, why only sequential firing is buildable, and the power budget |
| 🔴 **[docs/open-questions.md](docs/open-questions.md)** | **What to settle next**, ordered by how much it blocks |
| ⭐ **[docs/horn-geometry.md](docs/horn-geometry.md)** | Horn choice and placement: what the simulation establishes, and the five places this review disagrees |
| ⭐ **[docs/drive-chain.md](docs/drive-chain.md)** | Synthesizer / I/Q / amplifier: Method A vs Method B, and why phase noise does not decide it |
| **[docs/source-notes/](docs/source-notes/)** | Condensed transcripts of the two Notion pages, every number carried over |

## The review in one page

**The problem.** The array is transported 11 cm while a microwave gate is driven
on it. Field variation across the travel is a systematic amplitude error on the
gate, so the design question is: how flat is the field along an 11 cm line, and
how strong.

**What the horn study found, and what it actually means.** Gain scales mean Rabi
(3.72 / 6.62 / 11.8 kHz for 10 / 15 / 20 dBi at 16 cm) and leaves uniformity
pinned at 20.9% RMS. That invariance is **true by construction**: at 0° tilt the
whole travel sits on the beam axis, so the only variation left is 1/r over
16 ± 5.5 cm — reproducing 20.9% exactly, with no gain in it. The useful
consequence, which the notes do not state, is that the *standoff* is the knob:
at 10.1 in the same geometry gives **12.6%**, nearly halving the non-uniformity
for 0.62× the Rabi frequency.

**Where the notes land, and where this review lands.** The notes conclude
"20 dBi horn at ~30° tilt". On review that is the least defensible of the three
options: it is the only candidate that **breaks the mechanical envelope** (L 11.25
and W 4.4 against limits of 11 and 4), and at these standoffs it sits deepest
**inside its own near field** — far field begins at ~120 cm, so the model that
produced the tilt table is being extrapolated 7× past its domain. It is also the
one horn that **cannot be angled**: a 16° beam runs off the ends of an 11 cm
travel as soon as it is turned away from the axis.

**The geometry, stated once.** Everything here is drawn **from the side**: the
transport runs left-to-right, 11 cm long; the horns can only be mounted **above**
it, so the two available positions are the **upper-left and upper-right corners**,
separated *along* the travel; and **B₀ points out of that plane at 5 gauss**.

**And it need not be one horn at all — but not for the obvious reason.** The
appealing argument is that two horns equidistant from every atom are driven in
phase from one source, their fields add in *amplitude*, and two horns beat one
horn at twice the power. **That argument does not survive this geometry.** Two
horns separated along the travel are never equidistant from any atom, so the path
difference sweeps 4.6 wavelengths across the array and the coherent sum fringes
at **48.3% RMS** — worse than a single horn. Keeping the travel inside half a
fringe needs both horns within **4.25° of vertical**, i.e. in the same place.

**What two horns are actually for: firing them one at a time.** Only one radiates
at a time, so there is no cross term, and because *rotation angles* add, the
effective rate is the plain arithmetic **mean** of the two single-horn rates. Write
them as Ω(1+u) and Ω(1−u): the mean is exactly Ω for any u, so the first-order
imbalance cancels identically — two profiles that lean opposite ways average flat.
**Two 15 dBi horns at station ±12 cm, height 8 cm, fired sequentially, give
6.54 kHz at 7.9% RMS** against a single one of them at 14.3% and the notes'
20 dBi horn at 20.9%. The mean field does not change, so sequencing buys
**uniformity, not field** — and it buys it for free, because the amplifier still
sees one horn's load. Worked out in [horn-array/](horn-array/).

**What that costs: it is slower, and honestly so.** 77 µs at 1.1 W accepted per
horn, against the notes' 42 µs, because the horns sit off the atoms' line and
there is no coherent array gain. Getting back to 40 µs needs ~4.4 W accepted —
10 W at the amplifier output, **20 W with headroom, which the 10 W Qubig does not
cover**. Either the π time target relaxes to ~75 µs or the amplifier gets bigger,
and deciding needs a required π time that is written down nowhere.

**What B₀ = 5 G decides, which the notes never ask.** Four things:
*(a)* **polarization stops being a question** — every horn and every atom lies in
the side-view plane, so every **k** lies in it, B₀ is perpendicular to it, and
rolling each horn so its microwave B field points out of the page puts B_mw exactly
along B₀ at every atom, projection **1.0000** with no position dependence. That is
a mounting instruction (WR-90 broad wall vertical), not a budget term.
*(b)* the second-order Zeeman shift is **+10.69 kHz**, so the synthesizer sits at
**9.192642456 GHz** — 1.6× the Rabi frequency off the bare transition, and no
composite pulse absorbs it.
*(c)* dν/dB = **4.27 kHz/G**, five times the slope at 1 G, so 100 mG of coil drift
is 0.131 rad — the whole gain a composite pulse buys. **The coil supply needs
~1 part in 10³**, which nothing states.
*(d)* the m_F = ±1 lines sit **3.50 MHz away, 536× the Rabi frequency**, so leakage
is 8.7e−7. At 0.5 G it would be 8.7e−5. The large bias is doing real work.

**The drive follows from the error budget, not from phase noise.** 7.9% RMS is
0.59 rad of rotation error at the worst atom — which is why I/Q modulation is not
optional: composite rotations (SCROFULOUS) are the only block in the chain that
can absorb it, and they need arbitrary A(t) and φ(t). Comparing the two proposed
chains on the same scale, phase noise is **two orders of magnitude below** the
field non-uniformity in both, so it does not separate them. Frequency coverage,
cost and precedent do: **Method A (LMX2594 + HASCO HMQ3531)** reaches 9.2 GHz
directly, costs ~1/5 of the SG386 path, is in stock, and reuses the topology of
the lab's existing repump EOM drive.

### Error budget — phase error against Rabi intensity error

Every channel as the rotation-angle error it leaves on a π pulse, at the **worst
atom** in the array, before and after I/Q modulation is used to correct it. 0.0633 rad
is 99.9% fidelity. Simulated with explicit SU(2) propagators in
`scripts/composite_pulse.py`.

| Channel | bare π, 77 µs | SCROFULOUS, 230 µs | BB1, 383 µs |
|---|---|---|---|
| **Rabi intensity** — 7.9% RMS, −18.9% at the worst atom | **0.5933 rad** | **0.1503 rad** | **0.0402 rad** |
| Rabi intensity — the notes' 1 × 20 dBi, 20.9% | 0.6566 rad | 0.1834 rad | 0.0541 rad |
| **Drive phase** — Method A, LMX2594 direct | 0.0050 rad | 0.0087 rad | 0.0112 rad |
| Drive phase — Method B, SG386 + doubler | 0.0259 rad | 0.0449 rad | 0.0579 rad |
| **B₀ detuning** — 1 mG of coil drift at 5 G | 0.0013 rad | — | — |
| **B₀ detuning** — 100 mG of coil drift at 5 G | 0.1309 rad | — | — |

> ⚠️ **Assumed, and doing more work than any other assumption here: the drive is
> exactly on resonance.** The detuning rows are coil *drift* only. A static
> calibration error, a missing second-order Zeeman correction, a synthesizer
> frequency error or an AC Stark shift from the trap would each add **directly**,
> and none is in the model.

**The gate is intensity-limited, and only intensity is worth correcting** — it is
119× the phase error on a bare pulse and still 17× it after SCROFULOUS. A static
phase offset costs *nothing* on a bare π pulse (a π rotation about any equatorial
axis still flips the qubit); it only bites where relative phases matter, inside a
composite sequence, which is why the phase row goes *up* as the intensity row comes
down, growing as √(segments). The measured scaling of **gate** infidelity is
ε<sup>2.00</sup> → ε<sup>4.00</sup> → ε<sup>6.00</sup>, fitted rather than quoted;
on the **population** measure SCROFULOUS reads ε<sup>6.00</sup>, two orders better,
because a π pulse driven from a pole is blind to part of the residual. And it fixes
only the one channel: against pure detuning SCROFULOUS is about **4× worse than a
bare pulse**, because it spends three times as long being off resonance.

### Horn candidates against every constraint at once

| | 10 dBi `PE9856B/SF-10` | 15 dBi `PEWAN090-15ELSF` | 20 dBi `PEWAN090-20ELSF` |
|---|---|---|---|
| Size L × W × H (in) | ~2–3 overall | 5.2 × 2.5 × 1.8 | 11.25 × 4.4 × 3.3 |
| Fits L<11, W<4, H<3.5 | yes | **yes** | **no — L and W** |
| 3 dB beamwidth | 47° × 48.5° | 29.3° × 29° | 16.5° × 16.5° |
| Far field begins | 17 cm | 38 cm | **120 cm** |
| Ω/2π at 16 cm (note) | 3.72 kHz | 6.62 kHz | 11.8 kHz |
| Ω/2π at 10.1 in (rescaled) | 2.32 kHz | 4.13 kHz | 7.36 kHz |
| Optical-access cost | low | low | high |

`PEWAN090-15ELSF` was the one single horn satisfying every stated constraint —
which is why the recommendation is **two** of it. A 20 dBi pair is no answer
either: held at the same (12, 8) cm mount, its 16.5° beam is too narrow for an
11 cm travel and the spread goes to **25.1%**, worse than one 15 dBi horn.

## Repository layout

```
README.md              this review
visual-summary.html   the argument in five figures + two appendices (standalone)
notion-summary.md     the same, as Markdown + hosted PNGs, for pasting into Notion
figures/              the diagrams as PNGs, regenerated by scripts/export_figures.py
index.html            the same review as prose (standalone)
pdf/                  print-ready PDFs, regenerated by scripts/make_pdf.py
docs/
  open-questions.md     what to settle next, ordered by how much it blocks
  horn-geometry.md      horn choice and placement, reviewed
  drive-chain.md        synthesizer / I/Q / amplifier, reviewed
  source-notes/         condensed transcripts of the two Notion pages
horn-array/             sub-project: where the horns go and what power they need
  scripts/array_model.py    geometry, pattern, phase, polarization
  scripts/side_view.py      the side-view geometry: how two horns combine, where to
                            put them, what 5 G decides, and the power at the answer
  scripts/sweep.py          angle scan, the ring rule, the comparison
  scripts/power_budget.py   field -> watts -> which amplifier
  outputs/                  every number, with its configuration
  docs/findings.md          the reasoning in order
scripts/
  geometry_check.py     far-field onset, 1/r rescaling, envelope check
  error_budget.py       phase noise vs field non-uniformity, on one scale
  composite_pulse.py    SU(2) propagators: SCROFULOUS and BB1, simulated against
                        the real field profile, not quoted from the papers
  figure_data.py        the numbers the figures are drawn from, with derivations
  export_figures.py     visual-summary.html diagrams -> figures/*.png (for Notion)
  make_pdf.py           the two HTML pages and docs/*.md -> pdf/
outputs/                captured script output, cited as evidence from the docs
```

The two calculation scripts are dependency-free: `python3 scripts/geometry_check.py`.

## Scope note

The two source pages also cover the **OP AOM** (AA/Quanta-Tech MT250, 250 MHz —
resolved: the spare Timebase channel covers 10–400 MHz, no mixer needed) and the
**OP EOM** (Qubig, a copy of the repump drive). Those are separate from the gate
and are reviewed briefly at the end of
[drive-chain.md](docs/drive-chain.md#the-two-op-items-on-the-same-page) — with one
flag: the repump EOM sideband at "9.2 GHz" *is* the qubit frequency, which is a
coherent-crosstalk path nobody has addressed.
