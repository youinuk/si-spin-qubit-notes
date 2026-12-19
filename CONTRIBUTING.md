# Editing and Releasing Chapters

Use the chapter number as the stable directory name. For example, Chapter 9 belongs in `chapters/09/`. Use `chapter09.ko.md` for the Korean manuscript and `chapter09.en.md` when an English manuscript is available. Figures shared by the two manuscripts go in `figures/` inside that chapter directory.

Revise the same Markdown file and record the chapter number and purpose in the commit message. For example, use “Chapter 9: clarify the rotating-frame term.” Use a branch for work in progress and merge when the chapter is ready for readers.

Inside Markdown tables, write ket and absolute-value bars as `\lvert`, `\rvert`, and `\mid` rather than raw `|` characters so both GitHub Markdown and Pandoc parse the column structure cleanly.

Before merging, build the affected chapter PDFs (`bash scripts/build-pdf.sh <NN>`) and inspect equations, tables, figure labels, and captions. For a collected edition, run `python3 scripts/build-book.py` and check its linked table of contents, cross-references, and continuous page numbers. Recheck numerical examples and cross-references when the underlying content changes.

For a PDF release, tag the corresponding commit and attach the reviewed PDF to the GitHub release. Include the chapter versions in the release notes and keep the README link pointing to the latest release. Use the file history to compare manuscript revisions.
