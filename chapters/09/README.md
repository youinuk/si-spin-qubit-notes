# Chapter 9 sources

Read the [Korean manuscript](chapter09.ko.md). The planned English edition will use the filename `chapter09.en.md`. Both editions can share figure paths, notation, and section identifiers.

Build the PDF from the repository root with `bash scripts/build-pdf.sh 09`. See the [repository README](../../README.md#build-pdfs) for dependencies. The `chapter.tex` template controls the PDF layout.

To regenerate the [figures](figures/), run `python draw_figures.py` from this directory with NumPy, SciPy, and Matplotlib installed.
