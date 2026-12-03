# Appendix A — JAX Automatic Differentiation and Design Sensitivity

The Korean manuscript is [appendixA.ko.md](appendixA.ko.md). The figures and runnable examples accompany the manuscript.

## Build and reproduce

With Pandoc, XeLaTeX, Noto Sans CJK KR, and Latin Modern Math installed, build this appendix from its directory.

~~~sh
pandoc appendixA.ko.md --from=markdown-smart --standalone --no-highlight --template=chapter.tex --pdf-engine=xelatex -o appendixA.ko.pdf
~~~

Run the collected edition build from the repository root using [scripts/build-book.py](../../scripts/build-book.py).

- [autodiff_shuttle.py](autodiff_shuttle.py) uses CPU JAX with 64-bit arithmetic and SciPy. It checks Chapter 14's propagation, JVPs and VJPs, central differences, and common random numbers.
- [draw_figures.py](draw_figures.py) uses NumPy, SciPy, and Matplotlib to reproduce Figures A.1–A.4.
