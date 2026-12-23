# 06.26.26 | EM intensity simulation on various MW horn config

*Condensed transcript. Tag on the page: `RF-miso`.*

## Background

The motivation is the requirement for a **transverse MW gate on a dynamic
array**: intensity variation across the array and overall intensity error across
travel both demand a careful choice of MW-horn placement. This note targets the
**horn and its placement**; the electronics side is covered in the OP-plan note.

## Orientation: the two basic choices

**Strategy 1 — propagation along the length of the glass cell.** Involves the
spatial constraint from the dynamic breadboard and the loss of that optical
axis. To keep the energy consistent / less spread out along this axis, a higher
dBi horn is obviously more helpful.

Hard size constraints from nearby optics:

- L < 11 in (total, including SMA)
- W < 4 in
- H < 3.5 in (the height difference from objective to dynamic table is ~1.8 in, so H < 2 × height difference)
- the horn has to be close to the glass cell: its output ~16 cm from the centre of the 11 cm travel

| Option | Gain | Frequency | Size | Comment |
|---|---|---|---|---|
| [PE1WAN090-20SF](https://www.pasternack.com/wr-90-standard-gain-horn-with-20-dbi-gain-sma-female-connector-integrated-cage-style-mount-pe1wan090-20sf-p.aspx) | 20 dBi | 8.2–12.4 GHz | L 12.74, W 4.724, H 4.724 | L & H exceed limit slightly; might not work but close |
| [Pasternack / Fairview PE9856B-20 / FM9856B-20](https://www.pasternack.com/images/ProductPDF/PE9856B-20.pdf) | 20 dBi | 8.2–12.4 GHz | ~10.06 L, 4.94 W, 3.74 H | L & H exceed limit slightly, plus no SMA attached |
| [PEWAN090-15ELSF](https://www.mouser.lt/datasheet/3/6148/1/FMWAN090_15ELSF.pdf) | 15 dBi | 8.2–12.4 GHz | L 5.2, W 2.5, H 1.8 | this should work |
| PE9856B/SF-10 | 10 dBi | 8.2–12.4 GHz | small, roughly 2–3 in length | much wider beam, weaker field, but the size should work |
| [PEWAN090-20ELSF](https://www.pasternack.com/images/ProductPDF/PEWAN090-20ELSF.pdf) | 20 dBi | 8.2–12.4 GHz | L 11.25, W 4.4, H 3.3 | this should work — **most promising** |

**Strategy 2 — propagation along the radial direction of the glass cell.** The
horn sits to the side and a low-dBi horn is chosen so the field is relatively
uniform across the 11 cm of travel.

- *Advantages:* the incident axis is very flexible; a small horn does not block a useful optical axis.
- *Disadvantages:* hard to balance EM efficiency against uniformity. Further horn → better uniformity but more wasted power; closer horn → very good efficiency but bad field. A spread-out field also tightens the requirement on the quantization axis: for the Cs clock/qubit transition $|F=3,m_F=0\rangle \leftrightarrow |F=4,m_F=0\rangle$ we need a $\pi$-polarized microwave magnetic field, i.e. $\mathbf{B}_\mathrm{mw} \parallel \mathbf{B}_0$, because the transition has $\Delta m_F = 0$. If $\mathbf{k}$ is not consistent along the travel, that is hard to guarantee.

Candidates for this configuration are the smaller-dBi horns above
(PEWAN090-15ELSF, PE9856B/SF-10).

**Strategy 3 — tilt along the glass-cell axis** (brought up June 29). A balance
between keeping optical access and getting better field. Assuming the distance
from the centre of travel (middle of the 11 cm) to the horn is 16 cm, 0° tilt
reproduces strategy 1 and 90° reproduces strategy 2, so the simulation should
show the results converge at the endpoints. Since we need optical access *and*
decent uniformity, a small — but not too small — dBi horn would benefit.

## Metrics

The microwave Rabi frequency scales with the microwave magnetic-field amplitude:

$$\Omega \propto B_\mathrm{mw} \propto \sqrt{I}$$

and RMS Rabi is used to check intensity uniformity. The ROI is **11 cm travel
length × 1 mm transverse array width**.

## Result: along-glass-cell method

The non-uniformity is **constant at ~21% RMS regardless of gain**, while the
mean Rabi frequency scales with horn gain.

| Horn | Constraint status | Mean Ω/2π | Relative to 15 dBi | RMS Rabi variation over 11 cm |
|---|---|---|---|---|
| 10 dBi | PASS | 3.72 kHz | 0.562× | 20.9% |
| 15 dBi | PASS | 6.62 kHz | 1.00× | 20.9% |
| 20 dBi | NEAR-MISS | 11.8 kHz | 1.78× | 20.9% |

*(plot in the Notion page)*

## Result: radial side incidence

*(two plots in the Notion page; the note's text here is only "there is more")*

## Result: tilting along the glass cell

With the distance fixed at 16 cm, **0° tilt is not the most uniform option** —
which the note calls surprising. Exploring how the optimal angle varies with
distance to the travel centre:

| Horn | 10.1 in | 12 in | 14 in | 16 in | 18 in | 20 in |
|---|---|---|---|---|---|---|
| 10 dBi | 90° | 90° | 90° | 90° | 90° | 90° |
| 15 dBi | 72° | 90° | 90° | 90° | 90° | 90° |
| 20 dBi | 30° | 34° | 38° | 42° | 46° | 51° |

The optimal tilt depends strongly on distance, which also explains why at 16 cm
the 0° tilt was not the most uniform option. At finite distance two effects
compete:

1. **range effect** — along-cell geometry gives strong 1/r-type variation from the near edge of the travel to the far edge;
2. **beam-angle effect** — radial geometry spreads the 11 cm travel across the horn beam profile.

A moderate tilt partially balances the two, which is why the RMS minimum can
occur at a nonzero angle.

## Statement of the calculation

Power flux from an antenna pattern:

$$S(\mathbf r) \approx \frac{P_\mathrm{acc}\, G\, P_\mathrm{ang}(\theta)}{4\pi r^2}$$

where $S$ is microwave power flux, $P_\mathrm{acc}$ the accepted power at the
horn, $G$ the antenna gain and $P_\mathrm{ang}$ the angular beam pattern.
Converting flux to microwave magnetic field:

$$B_\mathrm{rms}=\sqrt{\frac{\mu_0 S}{c}}, \qquad B_\mathrm{peak}=\sqrt{2}\,B_\mathrm{rms}$$

so $B \propto \sqrt{P_\mathrm{acc}}$ and the magnetic-dipole Rabi frequency
scales as $\Omega \propto B \propto \sqrt{P_\mathrm{acc}}$. For the Cs clock
transition the approximate conversion is

$$\frac{\Omega}{2\pi} = \tfrac{1}{2}\times 6.998\ \mathrm{kHz/\mu T}\times B_\mathrm{peak}$$

The factor of 1/2 comes from the rotating-wave approximation for a linearly
oscillating microwave field. **This is an idealized $\pi$-polarized coupling
estimate; real measured Rabi can be lower due to polarization mismatch,
reflections, cable loss, horn mismatch, and near-field structure.**

## Visual intuition (07/02/26)

*(renders in the Notion page: the 10, 15 and 20 dBi horns drawn against the
chamber components, top to bottom.)*

- The intuition is: the further the horn, the closer the optimal angle is to 90°.
- From the centre of the glass cell to the centre of the shim coil is **~10.1 in**, assumed to be the distance constraint on the horn.
- Landing point: **choice of 20 dBi horn, at ~30°.**
