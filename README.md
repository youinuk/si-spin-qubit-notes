# Silicon Quantum Dot Spin Qubit Notes

Lecture notes on silicon quantum dots, semiconductor spin qubits, and electron shuttling. See the [full table of contents](TOC.md) for the planned sequence.

| Chapter | Korean manuscript | English manuscript | Source baseline |
|---|---|---|---|
| 7. Two Valleys and Interface Coupling | [Chapter 7](chapters/07/chapter07.ko.md) | Planned | v9 |
| 8. A Quantum Dot Moving Through Disorder | [Chapter 8](chapters/08/chapter08.ko.md) | Planned | v6 |
| 9. Valley Dynamics During Shuttling | [Chapter 9](chapters/09/chapter09.ko.md) | Planned | v6 |
| 10. Avoided Crossings and Landau–Zener Dynamics | [Chapter 10](chapters/10/chapter10.ko.md) | Planned | v5 |

Chapter 11 is next in the planned sequence. Repository documentation is in English. Korean and English manuscripts will use separate language suffixes in the same chapter directory.

## Repository layout

- [TOC.md](TOC.md) covers Chapters 1–14 and both appendices.
- Each chapter directory under [chapters/](chapters/) contains the manuscript, its XeLaTeX template, figures, and the figure generation script.
- [scripts/build-pdf.sh](scripts/build-pdf.sh) builds one chapter or every chapter with a Korean manuscript.

An English manuscript will use a name such as chapter07.en.md alongside chapter07.ko.md. Keep figure paths, labels, notation, and references consistent across languages. See [CONTRIBUTING.md](CONTRIBUTING.md) for revision and release conventions.

## Build PDFs

Install Pandoc, XeLaTeX, Noto Sans CJK KR, and Latin Modern Math, then run from the repository root.

~~~sh
bash scripts/build-pdf.sh 09 10
bash scripts/build-pdf.sh
~~~

The PDFs are written to build/. NumPy, SciPy, and Matplotlib are used by the figure scripts.
