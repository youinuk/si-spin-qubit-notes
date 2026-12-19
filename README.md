# Silicon Quantum Dot Spin Qubit Notes

Lecture notes on silicon quantum dots, semiconductor spin qubits, and electron shuttling. See the [table of contents](TOC.md) and [editorial work plan](WORKPLAN.md). Chapters 1–5 are available in Korean, Chapters 7–14 and Appendices A–B are available in Korean and English, and Chapter 6 is in progress.

| Chapter | Korean manuscript | English manuscript |
|---|---|---|
| 1. Silicon Quantum Dots and Spin Qubits | [Chapter 1](chapters/01/chapter01.ko.md) | Planned |
| 2. Spin Initialization, Resonant Control, and Readout | [Chapter 2](chapters/02/chapter02.ko.md) | Planned |
| 3. Ramsey Interference, Coherence, and Exchange | [Chapter 3](chapters/03/chapter03.ko.md) | Planned |
| 4. Electron and Spin Shuttling | [Chapter 4](chapters/04/chapter04.ko.md) | Planned |
| 5. Spin Gates on a Conveyor | [Chapter 5](chapters/05/chapter05.ko.md) | Planned |
| 6. Reading Shuttling Experiments and Public Data | Planned | Planned |
| 7. Two Valleys and Interface Coupling | [Chapter 7](chapters/07/chapter07.ko.md) | [Chapter 7](chapters/07/chapter07.en.md) |
| 8. A Quantum Dot Moving Through Disorder | [Chapter 8](chapters/08/chapter08.ko.md) | [Chapter 8](chapters/08/chapter08.en.md) |
| 9. When Does a Valley State Follow the Moving Dot? | [Chapter 9](chapters/09/chapter09.ko.md) | [Chapter 9](chapters/09/chapter09.en.md) |
| 10. Avoided Crossings and Landau–Zener Dynamics | [Chapter 10](chapters/10/chapter10.ko.md) | [Chapter 10](chapters/10/chapter10.en.md) |
| 11. The Origin of Spin–Valley Coupling | [Chapter 11](chapters/11/chapter11.ko.md) | [Chapter 11](chapters/11/chapter11.en.md) |
| 12. Spin–Valley Avoided Crossings Along a Shuttle Path | [Chapter 12](chapters/12/chapter12.ko.md) | [Chapter 12](chapters/12/chapter12.en.md) |
| 13. Observables in Shuttling Experiments | [Chapter 13](chapters/13/chapter13.ko.md) | [Chapter 13](chapters/13/chapter13.en.md) |
| 14. A Minimal Four-Level Model and Forward Simulation | [Chapter 14](chapters/14/chapter14.ko.md) | [Chapter 14](chapters/14/chapter14.en.md) |
| Appendix A. JAX Automatic Differentiation and Design Sensitivity | [Appendix A](appendices/A/appendixA.ko.md) | [Appendix A](appendices/A/appendixA.en.md) |
| Appendix B. Notation, Bases, and Units | [Appendix B](appendices/B/appendixB.ko.md) | [Appendix B](appendices/B/appendixB.en.md) |

See [GitHub Releases](https://github.com/youinuk/si-spin-qubit-notes/releases) for published PDFs. Throughout all chapters, silicon electron spins ($g \simeq +2 > 0$) follow $H_Z = +(E_Z/2)\sigma_z$ in the physical eigenbasis order $(\lvert\uparrow\rangle, \lvert\downarrow\rangle)$, with logical circuit labels $\lvert 0\rangle \equiv \lvert\downarrow\rangle$ and $\lvert 1\rangle \equiv \lvert\uparrow\rangle$ in Part I (see [Appendix B.1](appendices/B/appendixB.ko.md#sec-b-bases) / [English](appendices/B/appendixB.en.md#sec-b-bases)).

## Repository layout

- [TOC.md](TOC.md) covers Chapters 1–14 and both appendices.
- Each chapter directory under [chapters/](chapters/) contains its manuscript(s), a Korean chapter XeLaTeX template (`chapter.tex`), figures, and the figure generation script (`draw_figures.py`).
- The [appendices](appendices/) contain the JAX sensitivity examples (Appendix A) and the notation, bases, spin-convention, and units reference (Appendix B).
- [scripts/build-book.py](scripts/build-book.py) builds a collected PDF with a common template, linked contents, and continuous page numbers. It auto-discovers available chapters for the chosen language and supports `--chapters` presets (`all`, `part1`, `part23`, or explicit ranges such as `01-05`).
- [scripts/build-pdf.sh](scripts/build-pdf.sh) builds one chapter, `part1` (all existing chapters in 01–06), an appendix (`A` or `B`), or every chapter with a Korean manuscript.
- [.github/workflows/build-release-pdfs.yml](.github/workflows/build-release-pdfs.yml) builds PDFs on GitHub Actions (`workflow_dispatch`) and optionally attaches them to a GitHub Release without requiring a local TeX installation.

English files such as `chapter07.en.md` sit alongside `chapter07.ko.md` and share figures and example code. Keep figure paths, labels, notation, and references consistent across languages. See [CONTRIBUTING.md](CONTRIBUTING.md) for revision and release conventions.

## Build PDFs

Install Python 3, Pandoc 3.1 or later, XeLaTeX, Noto Sans CJK KR, Latin Modern Roman and Math, and DejaVu Sans Mono, then run from the repository root (or run the **Build and Release PDFs** workflow from the GitHub Actions tab).

~~~sh
# Build collected PDFs with all available chapters + Appendices A–B
python3 scripts/build-book.py --lang ko
python3 scripts/build-book.py --lang en

# Build Part I only (auto-discovers existing chapters in 01–06) or Part II–III
python3 scripts/build-book.py --lang ko --chapters part1 --no-appendices
python3 scripts/build-book.py --lang ko --chapters part23

# Build individual Korean chapters or appendices
bash scripts/build-pdf.sh part1 B
bash scripts/build-pdf.sh 05
bash scripts/build-pdf.sh
~~~

The PDFs are written to `build/`. The figure scripts use NumPy, SciPy, and Matplotlib. Appendix A uses CPU JAX with 64-bit arithmetic. Appendix B checks run with NumPy (`python3 appendices/B/verify_appendixB.py`).
