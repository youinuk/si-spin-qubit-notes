# Silicon Quantum Dot Spin Qubit Notes

Lecture notes on silicon quantum dots, semiconductor spin qubits, and electron shuttling. See the [table of contents](TOC.md) and [editorial work plan](WORKPLAN.md). Chapters 7–14 and Appendices A–B are available in Korean and English.

| Chapter | Korean manuscript | English manuscript |
|---|---|---|
| 7. Two Valleys and Interface Coupling | [Chapter 7](chapters/07/chapter07.ko.md) | [Chapter 7](chapters/07/chapter07.en.md) |
| 8. A Quantum Dot Moving Through Disorder | [Chapter 8](chapters/08/chapter08.ko.md) | [Chapter 8](chapters/08/chapter08.en.md) |
| 9. When Does a Valley State Follow the Moving Dot? | [Chapter 9](chapters/09/chapter09.ko.md) | [Chapter 9](chapters/09/chapter09.en.md) |
| 10. Avoided Crossings and Landau–Zener Dynamics | [Chapter 10](chapters/10/chapter10.ko.md) | [Chapter 10](chapters/10/chapter10.en.md) |
| 11. The Origin of Spin–Valley Coupling | [Chapter 11](chapters/11/chapter11.ko.md) | [Chapter 11](chapters/11/chapter11.en.md) |
| 12. Spin–Valley Avoided Crossings Along a Shuttle Path | [Chapter 12](chapters/12/chapter12.ko.md) | [Chapter 12](chapters/12/chapter12.en.md) |
| 13. Observables in Shuttling Experiments | [Chapter 13](chapters/13/chapter13.ko.md) | [Chapter 13](chapters/13/chapter13.en.md) |
| 14. A Minimal Four-Level Model and Forward Simulation | [Chapter 14](chapters/14/chapter14.ko.md) | [Chapter 14](chapters/14/chapter14.en.md) |

The current collected editions are **Korean v5** and **English v3**, covering Chapters 7–14 and Appendices A–B. See [GitHub Releases](https://github.com/youinuk/si-spin-qubit-notes/releases) for published PDFs. The two manuscripts use language suffixes in the same chapter directory and share figures and example code.

## Repository layout

- [TOC.md](TOC.md) covers Chapters 1–14 and both appendices.
- Each chapter directory under [chapters/](chapters/) contains both manuscripts, a Korean chapter XeLaTeX template, figures, and the figure generation script.
- The [appendices](appendices/) contain the JAX sensitivity examples and the notation, bases, and units reference.
- [scripts/build-book.py](scripts/build-book.py) builds either collected PDF with a common template, linked contents, and continuous page numbers.
- [scripts/build-pdf.sh](scripts/build-pdf.sh) builds one chapter or every chapter with a Korean manuscript.

English files such as chapter07.en.md sit alongside chapter07.ko.md. Keep figure paths, labels, notation, and references consistent across languages. See [CONTRIBUTING.md](CONTRIBUTING.md) for revision and release conventions.

## Build PDFs

Install Python 3, Pandoc 3.1 or later, XeLaTeX, Noto Sans CJK KR, Latin Modern Roman and Math, and DejaVu Sans Mono, then run from the repository root.

~~~sh
python3 scripts/build-book.py --lang ko
python3 scripts/build-book.py --lang en
bash scripts/build-pdf.sh 11 12
bash scripts/build-pdf.sh
~~~

The PDFs are written to build/. The figure scripts use NumPy, SciPy, and Matplotlib. Appendix A uses CPU JAX with 64-bit arithmetic. Appendix B checks run with NumPy.
