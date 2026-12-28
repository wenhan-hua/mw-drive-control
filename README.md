# Microwave drive & control — review

A review of the **transverse microwave gate** for the dynamically transported Cs
array: the choice and placement of the MW horn, and the synthesizer / I/Q /
amplifier chain that drives it. Built from two lab-notebook pages
(2026-06-09…23 and 2026-06-26, with additions through 07/02) — condensed,
cross-checked, and with the open items pulled to the front.

**Transition:** Cs clock `|F=3,m_F=0⟩ ↔ |F=4,m_F=0⟩` at **9.192631770 GHz**
(λ = 3.26 cm) · **Travel:** 11 cm · **ROI:** 11 cm × 1 mm
**Status:** 🟡 design open — no required π time, so the power budget is assumed rather than
required, and no *single* horn fits the stated envelope. Two smaller horns do; see
[horn-array/](horn-array/).

📊 **[visual-summary.html](visual-summary.html)** — the argument as **three figures**: where it
stands, how the three options compare, and the horn arrangement this review recommends. Start here.
📄 **[index.html](index.html)** — the same review as prose, on a single standalone web page.
📋 **[notion-summary.md](notion-summary.md)** — paste-into-Notion version. Detail lives in
collapsible sections, so the visible body is about half the length. See
[pasting it into Notion](#pasting-it-into-notion).
📐 **[horn-array/](horn-array/)** — sub-project: where the horns go, what angle, and what power.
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
There are seven: *Where the "20.9%" comes from*, *How the 18° was chosen*, *How much power
each horn needs*, *Parts list*, *What time-optimal I/Q modulation is for*, *The coil
configuration*, and *Generating the source — the drive chain*. Collapsed, the body is about
7 kB of the 16 kB file.

---

## Start here

| | |
|---|---|
| 📊 **[visual-summary.html](visual-summary.html)** | **The argument in five figures** — where it stands, the three options drawn, the two-horn arrangement, the error budget, and what I/Q control costs |
| 📐 **[horn-array/](horn-array/)** | **Sub-project**: two horns left and right, how the 18° was chosen, and the power budget |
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

**And it need not be one horn at all.** Horns sharing one transverse plane sit at
the same distance from every atom, so a single synthesizer drives them in phase
and their fields add in amplitude. **Two 15 dBi horns, one either side of the
travel at 18°, give 12.61 kHz at 14.8% RMS** against the single 20 dBi horn's
11.80 kHz at 20.9% — more field and less spread, out of parts that fit with room
to spare, on **0.99 W each instead of 3.94 W**. Only two mountings exist, left
and right of the travel, so the array stops at two. Worked out in
[horn-array/](horn-array/).

**One error term is missing from the notes entirely.** The clock transition
couples to the component of `B_mw` along `B₀`, and `B_mw` is transverse to the
propagation direction. If `B₀` lies along the transport, a horn on the cell axis
drives the transition **not at all**, and at any workable angle the projection
varies across the travel by more than the 1/r term the notes were optimising. The
notes' metric is the RMS of `|B|`, which does not contain it. Which way `B₀`
points is a bench measurement nobody has recorded.

**The drive follows from the error budget, not from phase noise.** 20.9% RMS is
0.66 rad of rotation error on a π pulse — which is why I/Q modulation is not
optional: composite rotations (SCROFULOUS) are the only block in the chain that
can absorb it, and they need arbitrary A(t) and φ(t). Comparing the two proposed
chains on the same scale, phase noise is **1–2 orders of magnitude below** the
field non-uniformity in both, so it does not separate them. Frequency coverage,
cost and precedent do: **Method A (LMX2594 + HASCO HMQ3531)** reaches 9.2 GHz
directly, costs ~1/5 of the SG386 path, is in stock, and reuses the topology of
the lab's existing repump EOM drive.

### Error budget — phase error against Rabi intensity error

Every channel as the rotation-angle error it leaves on a π pulse, before and after
I/Q modulation is used to correct it. 0.0633 rad is 99.9% fidelity.

| Channel | bare π pulse | under I/Q control |
|---|---|---|
| **Rabi intensity** — field spread, 2 × 15 dBi at 18° | **0.4650 rad** | **0.0688 rad** |
| Rabi intensity — the notes' 1 × 20 dBi on the axis | 0.6566 rad | 0.1372 rad |
| **Drive phase** — Method A, LMX2594 direct | 0.0050 rad | 0.0087 rad |
| Drive phase — Method B, SG386 + doubler | 0.0259 rad | 0.0449 rad |
| **B₀ detuning** — 1 mG drift at 1 G, 2nd-order Zeeman | 0.00014 rad | cancelled by any echo |
| *Polarization projection — only if `B₀` is axial* | *0.9142 rad* | *0.9142 rad* |

**The gate is amplitude-limited in every regime** — intensity error is 93× the phase
error on a bare pulse and still 8× it after correction, so phase noise never becomes
the discriminator. A static phase offset costs *nothing* on a bare π pulse (a π rotation
about any equatorial axis still flips the qubit); it only bites where relative phases
matter, inside a composite sequence, which is why the phase row goes *up* as the
intensity row comes down. And **dynamical decoupling buys nothing on the magnetic
channel**: the clock transition is first-order field insensitive, putting B₀ drift 3400×
below the intensity term before any correction at all. Script: `scripts/gate_errors.py`.

### Horn candidates against every constraint at once

| | 10 dBi `PE9856B/SF-10` | 15 dBi `PEWAN090-15ELSF` | 20 dBi `PEWAN090-20ELSF` |
|---|---|---|---|
| Size L × W × H (in) | ~2–3 overall | 5.2 × 2.5 × 1.8 | 11.25 × 4.4 × 3.3 |
| Fits L<11, W<4, H<3.5 | yes | **yes** | **no — L and W** |
| 3 dB beamwidth | 47° × 48.5° | 29.3° × 29° | 16.5° × 16.5° |
| Far field begins | 17 cm | 38 cm | **120 cm** |
| Ω/2π at 16 cm (note) | 3.72 kHz | 6.62 kHz | 11.8 kHz |
| Ω/2π at 10.1 in (rescaled) | 2.32 kHz | 4.13 kHz | 7.36 kHz |
| Optimal tilt at 10.1 in | 90° | 72° | 30° |
| Optical-access cost | low | low | high |

## Repository layout

```
README.md              this review
visual-summary.html   the argument in three figures + appendix (standalone)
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
  scripts/sweep.py          angle scan, the ring rule, the comparison
  scripts/power_budget.py   field -> watts -> which amplifier
  outputs/                  every number, with its configuration
  docs/findings.md          the reasoning in order
scripts/
  geometry_check.py     far-field onset, 1/r rescaling, envelope check
  error_budget.py       phase noise vs field non-uniformity, on one scale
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
