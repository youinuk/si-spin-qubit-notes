# Table of Contents

Chapters 1–5 (Korean), Chapters 7–14 (Korean and English), and Appendices A–B (Korean and English) are available. Chapter 6 and the English translations of Chapters 1–5 are in progress. See the [editorial work plan](WORKPLAN.md) for the Part I cases and the review sequence.

## Part I — Silicon Quantum Dots and Spin Control

| Chapter | Title | Topics |
|---|---|---|
| 1 | [Silicon Quantum Dots and Spin Qubits](chapters/01/chapter01.ko.md) · Korean | Confinement in Si/SiGe and Si MOS, physical gate electrodes and the charge-stability diagram, orbital, spin, and valley degrees of freedom, double-dot detuning and tunnel coupling, virtual gates, and readout boundaries |
| 2 | [Spin Initialization, Resonant Control, and Readout](chapters/02/chapter02.ko.md) · Korean | Zeeman splitting, Larmor precession, ESR and EDSR, rotating frames, rotating-wave approximation, Rabi pulses, energy-selective readout, and Pauli spin blockade (singlet, 1:3, and parity). Worked case linking CSD, energy levels, gate pulses, and sensor traces |
| 3 | [Ramsey Interference, Coherence, and Exchange](chapters/03/chapter03.ko.md) · Korean | Four-phase Ramsey interferometry, physical and virtual Z rotations, $T_1$, $T_2^*$, Hahn echo, randomized benchmarking, two-electron Fermi–Hubbard derivation of kinetic exchange $J(\varepsilon_2)$, SWAP vs. CPhase/CZ gates, and preparing and verifying a Bell state |
| 4 | [Electron and Spin Shuttling](chapters/04/chapter04.ko.md) · Korean | Bucket-brigade dot-to-dot vs. four-phase conveyor transport, charge/orbital vs. spin adiabaticity $\eta(t)$, fixed-axis scalar phase integration vs. time-ordered evolution, round-trip dynamic/Berry phases and diabatic rotations, and turnaround $\pi$-pulse echoes |
| 5 | [Spin Gates on a Conveyor](chapters/05/chapter05.ko.md) · Korean | Periodic magnetic fields and effective drive frequency $f_d=v/\Lambda$, resonant conveyor EDSR and $b_\perp$ synthetic-SOC trade-off, diabatic conveyor gates ($R_{45}(\pi)$ and multi-trip interference), transport-assisted two-qubit gates (CPhase, CR, SWAP), and separating Clifford RB from transport fidelities |
| 6 | Reading Shuttling Experiments and Public Data *(planned)* | S13–S14 state preparation and measured dwell-time oscillations, frequency estimation, fits and interpolation, round-trip Ramsey interferometry, Clifford randomized benchmarking, and a short introduction to surface-code parity checks |

## Part II — Valley States and Two-Level Dynamics

| Chapter | Title | Topics |
|---|---|---|
| 7 | [Two Valleys and Interface Coupling](chapters/07/chapter07.ko.md) · [English](chapters/07/chapter07.en.md) | Bulk silicon valleys, confinement, envelopes and Bloch factors, fixed and instantaneous bases, single-layer steps, valley splitting and coupling phase |
| 8 | [A Quantum Dot Moving Through Disorder](chapters/08/chapter08.ko.md) · [English](chapters/08/chapter08.en.md) | Alloy disorder, envelope averaging, spatial correlations, complex coupling trajectories, equal gaps with different phases, and the valley Bloch sphere |
| 9 | [When Does a Valley State Follow the Moving Dot?](chapters/09/chapter09.ko.md) · [English](chapters/09/chapter09.en.md) | The time-dependent Schrödinger equation, the moving-basis term, adiabatic following, and the two paths in Figure 8.4 |
| 10 | [Avoided Crossings and Landau–Zener Dynamics](chapters/10/chapter10.ko.md) · [English](chapters/10/chapter10.en.md) | Diabatic and adiabatic states, minimum gap and sweep rate, limits of the single-passage formula, and valley versus spin–valley crossings |

## Part III — Spin–Valley Mixing and Shuttling

| Chapter | Title | Topics |
|---|---|---|
| 11 | [The Origin of Spin–Valley Coupling](chapters/11/chapter11.ko.md) · [English](chapters/11/chapter11.en.md) | The four product states, projection to a low-energy subspace, interface-induced dipole matrix elements, intrinsic and synthetic spin–orbit coupling, the resonant two-level reduction, and stationary-dot relaxation hot spots |
| 12 | [Spin–Valley Avoided Crossings Along a Shuttle Path](chapters/12/chapter12.ko.md) · [English](chapters/12/chapter12.en.md) | The resonant pair along a shuttle path, spin–valley flip-flops, and interference between two passages |
| 13 | [Observables in Shuttling Experiments](chapters/13/chapter13.ko.md) · [English](chapters/13/chapter13.en.md) | Initialization and readout, valley excitation, spin flips, coherence and relaxation, electrical noise, and interpretation of splitting maps |
| 14 | [A Minimal Four-Level Model and Forward Simulation](chapters/14/chapter14.ko.md) · [English](chapters/14/chapter14.en.md) | Time-dependent Hamiltonians, state propagation, observables, time-step convergence, basis checks, and noise sampling |

## Appendices

- **A. [JAX Automatic Differentiation and Design Sensitivity](appendices/A/appendixA.ko.md) · [English](appendices/A/appendixA.en.md).** Scalar objectives, JVPs and VJPs, differentiating a forward simulation, and checking gradients with finite differences.
- **B. [Notation, Bases, and Units](appendices/B/appendixB.ko.md) · [English](appendices/B/appendixB.en.md).** Laboratory and spin axes, Zeeman sign and logical-qubit mapping, fixed and instantaneous valley bases, tensor-product order, energy notation, and frequency units.
