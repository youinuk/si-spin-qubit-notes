# Silicon Quantum Dot Spin Qubit Notes

Lecture notes on silicon quantum dots, semiconductor spin qubits, and electron shuttling. See the [table of contents](TOC.md) and [editorial work plan](WORKPLAN.md). Chapters 7–14 and Appendices A–B are available in Korean.

| Chapter | Korean manuscript | English manuscript | Source baseline |
|---|---|---|---|
| 7. Two Valleys and Interface Coupling | [Chapter 7](chapters/07/chapter07.ko.md) | Planned | v10, edited for the collected edition |
| 8. A Quantum Dot Moving Through Disorder | [Chapter 8](chapters/08/chapter08.ko.md) | Planned | v7 |
| 9. When Does a Valley State Follow the Moving Dot? | [Chapter 9](chapters/09/chapter09.ko.md) | Planned | v7 |
| 10. Avoided Crossings and Landau–Zener Dynamics | [Chapter 10](chapters/10/chapter10.ko.md) | Planned | v6 |
| 11. The Origin of Spin–Valley Coupling | [Chapter 11](chapters/11/chapter11.ko.md) | Planned | v6 |
| 12. Spin–Valley Avoided Crossings Along a Shuttle Path | [Chapter 12](chapters/12/chapter12.ko.md) | Planned | v5 |
| 13. Observables in Shuttling Experiments | [Chapter 13](chapters/13/chapter13.ko.md) | Planned | v4, edited for the collected edition |
| 14. A Minimal Four-Level Model and Forward Simulation | [Chapter 14](chapters/14/chapter14.ko.md) | Planned | v4, edited for the collected edition |

The Korean PDFs are in [GitHub Releases](https://github.com/youinuk/si-spin-qubit-notes/releases). To generate PDFs from the current manuscripts, use the build command below. Repository documentation is in English. Korean and English manuscripts will use separate language suffixes in the same chapter directory.

## Repository layout

- [TOC.md](TOC.md) covers Chapters 1–14 and both appendices.
- Each chapter directory under [chapters/](chapters/) contains the manuscript, its XeLaTeX template, figures, and the figure generation script.
- The [appendices](appendices/) contain the JAX sensitivity examples and the notation, bases, and units reference.
- [scripts/build-book.py](scripts/build-book.py) builds the collected Korean PDF with a common template, linked contents, and continuous page numbers.
- [scripts/build-pdf.sh](scripts/build-pdf.sh) builds one chapter or every chapter with a Korean manuscript.

An English manuscript will use a name such as chapter07.en.md alongside chapter07.ko.md. Keep figure paths, labels, notation, and references consistent across languages. See [CONTRIBUTING.md](CONTRIBUTING.md) for revision and release conventions.

## Build PDFs

Install Pandoc, XeLaTeX, Noto Sans CJK KR, and Latin Modern Math, then run from the repository root.

~~~sh
python3 scripts/build-book.py
bash scripts/build-pdf.sh 11 12
bash scripts/build-pdf.sh
~~~

The PDFs are written to build/. NumPy, SciPy, and Matplotlib are used by the figure scripts.
