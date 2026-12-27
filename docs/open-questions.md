# Open questions and next actions

Ordered by how much they block. Items 1–3 have to be answered before anything can
be ordered; the rest change numbers
but not decisions.

## Blocking

**1. State the required Rabi frequency and write the power budget.**
Everything downstream depends on $P_\mathrm{acc}$, which neither note gives, and
$\Omega \propto \sqrt{P_\mathrm{acc}}$. Needed: target π time → required Ω →
required $B_\mathrm{peak}$ → required flux → $P_\mathrm{acc}$, then back out
cable loss, connector loss, SMA→WR-90 transition loss and horn mismatch to get
PA output power. This is what decides 2 W vs 10 W vs 12 W, and it is the single
missing number that makes the simulated Rabi table uncheckable.
→ [drive-chain.md](drive-chain.md#the-amplifier-is-the-open-item)

**2. Fix the standoff distance: 16 cm or 10.1 in?**
The simulation tables assume 16 cm from the centre of travel; the 07/02/26
visual-intuition section assumes ~10.1 in (25.65 cm) from the shim-coil
constraint, and the final answer is read off the 10.1 in column. All absolute
Rabi numbers belong to the 16 cm case. At 10.1 in they are 0.62× — 11.8 kHz
becomes 7.4 kHz — while 0° non-uniformity *improves* from 20.9% to 12.6%.
Pick one, re-run, and restate the table.
→ [horn-geometry.md](horn-geometry.md#the-two-pages-assume-different-standoffs)

**3. Decide whether the mechanical envelope or the 20 dBi horn gives way.**
No 20 dBi horn in the candidate list fits L < 11 in / W < 4 in / H < 3.5 in;
PEWAN090-20ELSF misses on L (11.25) and W (4.4), and is marked both "most
promising" and "NEAR-MISS" in the same note. Either the envelope is softer than
stated, or the answer is 15 dBi, or the fallback is an open-ended WR-90 guide
(appendix 2 shows it behaves like the horn just outside the mouth).
→ [horn-geometry.md](horn-geometry.md#the-selected-horn-does-not-fit-the-stated-envelope)

## Changes the numbers

**4. Re-do the field model in the near field, or bound the error.**
Every candidate is inside its own Rayleigh distance at these standoffs, the
20 dBi horn by 7× (far field starts at ~120 cm; its reactive near field alone
reaches 17.9 cm, past the 16 cm standoff). The 20.9% and the optimal-tilt table
are far-field extrapolations. Either run an aperture-field / Fresnel calculation,
or state a bound on how far off the far-field pattern is at 0.2 of the Rayleigh
distance. Note this hits the selected configuration hardest.
→ [horn-geometry.md](horn-geometry.md#the-array-sits-in-the-near-field-where-the-model-does-not-hold)

**5. Put the polarization projection into the uniformity metric.**
The clock transition needs $\mathbf{B}_\mathrm{mw}\parallel\mathbf{B}_0$
($\Delta m_F = 0$). The tilt scan minimizes RMS of $|B|$, but tilt is exactly
what changes the projection across the travel, so the intensity optimum need not
be the gate optimum. Minimize the RMS of the π-component instead. The note
already raises this for radial incidence — it applies to the whole tilt scan.
→ [horn-geometry.md](horn-geometry.md#the-uniformity-metric-ignores-polarization-which-is-what-tilt-breaks)

**6. Quantify how much composite pulses can absorb.**
The whole geometry argument is sized against an amplitude-error budget nobody has
written down. SCROFULOUS and relatives suppress systematic amplitude error; the
question is by how much at 12.6% vs 20.9%, and at what cost in pulse length
(composite sequences are 3–5× longer, which runs against transport time and
coherence). If 20% is correctable the geometry constraint relaxes a long way; if
it is not, the standoff and the shim coils have to do the work.

**7. Check the EOM-drive / qubit-drive frequency coincidence.**
The repump EOM sideband at "9.2 GHz" *is* 9.192631770 GHz — the qubit frequency.
Plan shielding and sequencing (is the EOM drive on during the gate?) before
building it.
→ [drive-chain.md](drive-chain.md#the-two-op-items-on-the-same-page)

**8. Add the missing chain blocks before ordering:** SMA→WR-90 transition,
isolator between PA and horn, directional coupler + power monitor (this is how
$P_\mathrm{acc}$ stops being an assumption), and a stated clock-distribution
scheme for AWG + synth + sequencer.

## Housekeeping

**9. Reconcile the L/W/H labelling for PE1WAN090-20SF** — the EM note reads
L 12.74 / W 4.724 / H 4.724, the OP note reads length 4.724 / width 4.724 /
height 12.72. Same part, transposed labels; fix before anyone sizes a mount.

**10. 25 dBi is in the beamwidth table and the appendix-2 waveguide study but
not in the candidate list or the simulation.** Probably moot given item 3, but
the omission looks accidental.

**11. Export the ~20 figures from the Notion pages into this repo.** They are
Notion attachments behind signed URLs and are the one part of the source notes
that could not be transcribed; several of the arguments (radial incidence, the
tilt plots, the visual-intuition renders) live entirely in them.
→ [source-notes/README.md](source-notes/README.md)

**12. The glass cell and chamber are not in the model.** A dielectric wall and
surrounding metal at 9.2 GHz reflect and form standing waves; this is the part of
the "real Rabi can be lower" caveat that a free-space pattern cannot capture.
