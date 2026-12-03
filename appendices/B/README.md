# Appendix B — Notation, Bases, and Units

The Korean manuscript is [appendixB.ko.md](appendixB.ko.md). Run [verify_appendixB.py](verify_appendixB.py) with NumPy installed to reproduce the unit, basis, and partial-trace checks.

## Build

With Pandoc, XeLaTeX, Noto Sans CJK KR, and Latin Modern Math installed, build this appendix from its directory.

~~~sh
pandoc appendixB.ko.md --from=markdown-smart --standalone --no-highlight --template=chapter.tex --pdf-engine=xelatex -o appendixB.ko.pdf
~~~

Run the collected edition build from the repository root using [scripts/build-book.py](../../scripts/build-book.py).
