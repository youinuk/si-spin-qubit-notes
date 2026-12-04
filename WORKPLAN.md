# Editorial Work Plan

The Part I cases follow the same measurement chain from device tuning to gates, transport, and repeated parity checks. Chapters 1–6 are in development. Chapters 7–14 and Appendices A–B form the Korean and English collected editions.

## Part I cases

| Location | Worked case | Deliverable and check | State |
|---|---|---|---|
| Chapter 1 | Read a silicon double-dot device layout and its charge-stability diagram. Identify plunger, barrier, reservoir, and sensor gates. Mark the calibrated detuning direction and the interdot transition. | Pair a device schematic with a charge-stability diagram and identify the path reused in Chapter 4. | Planned |
| Chapter 2 | Follow one reservoir-coupled electron through emptying, spin-selective loading, isolation, EDSR, and single-shot energy-selective readout. Compare this readout with Pauli spin blockade. | Match the operating points on the voltage sweep, energy diagrams, pulse waveform, and single-shot sensor traces. Explain how finite sensing bandwidth changes the observed trace. | Planned |
| Chapter 3 | Map the amplitude, duration, and phase of an EDSR burst to a calibrated single-spin gate. Work a stationary Ramsey example. Then use an exchange pulse and single-spin rotations to connect a device-level controlled-phase gate to a Bell-state circuit. | Compare the Bell state and a 50:50 classical mixture using the same readout in the Z and X bases. Include the relevant measurements from a silicon two-qubit experiment. | Planned |
| Chapters 4–5 | Compare a double-dot detuning sweep with conveyor-mode transport. Read the pulse sequences for conveyor EDSR and diabatic gates. | For each sequence identify the charge-transfer outcome, spin-state outcome, or implemented gate being measured. | Planned |
| Chapter 6 | Insert a round trip into a Ramsey sequence. Compare reference and shuttle fringes at the same total evolution time. Separately fit the decay of Clifford randomized benchmarking sequences. | Recover the phase of a round trip from the fringe and explain which gate set the RB result describes. Read the published S13 dwell-time experiment using its own pulse sequence. | Planned |
| Chapter 6 closing application | Use an ancilla to measure the parity of two data qubits. Extend the circuit to X- and Z-type checks on a small surface-code patch. | Trace one representative error to a changed syndrome and identify where gates, transport, idle time, and readout enter one cycle. Decoding and threshold calculations belong to later material. | Planned |

Use published papers and official datasets for experimental examples. Useful starting points are [Watson et al. for silicon two-qubit gates](https://doi.org/10.1038/nature25766), [Noiri et al. for Ramsey-type transport](https://doi.org/10.1038/s41467-021-24371-7), [Magesan et al. for RB](https://doi.org/10.1103/PhysRevLett.106.180504), and [Fowler et al. for surface-code checks](https://doi.org/10.1103/PhysRevA.86.032324).

## Editing and publication

- Draft Part I on a working branch. Review Chapters 1–3 together for device and gate conventions, and Chapters 4–6 together for transport and measurement. Publish them together once their figures, worked solutions, and cross-references are checked.
- In the collected edition, Chapter 7 and Chapters 13–14 link to the notation appendix. Appendix B links back to the Chapter 12 crossing and Chapter 13 Zeeman-gradient discussion. Appendix B references follow first-citation order.
- Use the common book template for the collected edition. Verify title and section links, figure and caption placement, table widths, equation wrapping, and continuous page numbers.
- Keep repository navigation and work planning in English. Use matching chapter and figure numbers for the Korean and English manuscripts.
