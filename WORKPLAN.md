# Editorial Work Plan

The Part I cases follow the same measurement chain from device tuning to gates, transport, and repeated parity checks. Chapters 1–5 are drafted and reviewed in Korean; Chapter 6 and the English translations of Part I are in progress. Chapters 7–14 and Appendices A–B are available in both Korean and English.

## Part I cases

| Location | Worked case | Deliverable and check | State |
|---|---|---|---|
| Chapter 1 | Read a silicon double-dot device layout and its charge-stability diagram. Identify plunger, barrier, reservoir, and sensor gates. Mark the calibrated detuning direction and the interdot transition. | Pair a device schematic with a charge-stability diagram and identify the path reused in Chapter 4. | Korean complete (v4) |
| Chapter 2 | Follow one reservoir-coupled electron through emptying, spin-selective loading, isolation, EDSR, and single-shot energy-selective readout. Compare this readout with Pauli spin blockade. | Match the operating points on the voltage sweep, energy diagrams, pulse waveform, and single-shot sensor traces. Explain how finite sensing bandwidth changes the observed trace. | Korean complete (v4) |
| Chapter 3 | Map the amplitude, duration, and phase of an EDSR burst to a calibrated single-spin gate. Work a stationary Ramsey example. Derive kinetic exchange from the two-electron Fermi–Hubbard model and connect a device-level controlled-phase gate to a Bell-state circuit. | Compare the Bell state and a 50:50 classical mixture using the same readout in the Z and X bases. Include the relevant measurements from a silicon two-qubit experiment. | Korean complete (v3) |
| Chapter 4 | Compare a double-dot detuning sweep (bucket-brigade) with four-phase conveyor transport. Separate charge/orbital adiabaticity from spin adiabaticity $\eta(t)$ and evaluate fixed-axis integration vs. time-ordered evolution and turnaround echoes. | Separate charge arrival, valley preservation, arrival spin state, and logical gate outcomes on the same shuttle sequence. | Korean complete (v2) |
| Chapter 5 | Connect periodic magnetic fields and shuttle speed ($f_d = v/\Lambda$) to resonant conveyor EDSR, diabatic conveyor gates, and transport-assisted two-qubit operations. | Read pulse sequences for conveyor EDSR and diabatic gates and distinguish Clifford RB fidelity from bare charge or phase transport fidelity. | Korean complete (v2) |
| Chapter 6 | Insert a round trip into a Ramsey sequence. Compare reference and shuttle fringes at the same total evolution time. Separately fit the decay of Clifford randomized benchmarking sequences. | Recover the phase of a round trip from the fringe and explain which gate set the RB result describes. Read the published S13 dwell-time experiment using its own pulse sequence. | In progress |
| Chapter 6 closing application | Use an ancilla to measure the parity of two data qubits. Extend the circuit to X- and Z-type checks on a small surface-code patch. | Trace one representative error to a changed syndrome and identify where gates, transport, idle time, and readout enter one cycle. Decoding and threshold calculations belong to later material. | In progress |

Use published papers and official datasets for experimental examples. Useful starting points are [Watson et al. for silicon two-qubit gates](https://doi.org/10.1038/nature25766), [Noiri et al. for Ramsey-type transport](https://doi.org/10.1038/s41467-021-24371-7), [Magesan et al. for RB](https://doi.org/10.1103/PhysRevLett.106.180504), and [Fowler et al. for surface-code checks](https://doi.org/10.1103/PhysRevA.86.032324).

## Editing and publication

- Chapters 1–5 have been reviewed for consistent device calibration, spin-basis convention ($\lvert 0\rangle\equiv\lvert\downarrow\rangle$, $H_Z=+(E_Z/2)\sigma_z$), figures, and worked solutions. Once Chapter 6 is finalized, review Chapters 4–6 together for transport and measurement consistency before publishing the full Part I release.
- In the collected edition, Chapters 1, 4, 5, 7, and 13–14 link to [Appendix B](appendices/B/appendixB.ko.md). Appendix B.1 states the shared spin-basis and logical-qubit convention across Parts I–III, and Appendix B links back to the Chapter 12 crossing and Chapter 13 Zeeman-gradient discussion. Appendix B references follow first-citation order.
- Use the common book template (`templates/book.ko.tex`, `templates/book.en.tex`), `scripts/build-book.py`, or `.github/workflows/build-release-pdfs.yml` for the collected edition. Verify title and section links, figure and caption placement, table widths, equation wrapping, and continuous page numbers.
- Keep repository navigation and work planning in English. Use matching chapter and figure numbers for the Korean and English manuscripts.
