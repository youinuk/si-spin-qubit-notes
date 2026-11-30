#!/usr/bin/env bash
set -euo pipefail

root="$(cd -- "$(dirname -- "$0")/.." && pwd)"
if (($# == 0)); then
    for chapter_dir in "$root"/chapters/[0-9][0-9]; do
        chapter="$(basename -- "$chapter_dir")"
        if [[ -f "$chapter_dir/chapter$chapter.ko.md" ]]; then
            bash "$0" "$chapter"
        fi
    done
    exit 0
fi

for chapter in "$@"; do
    if [[ ! "$chapter" =~ ^[0-9]{2}$ || ! -f "$root/chapters/$chapter/chapter$chapter.ko.md" ]]; then
        printf 'No Korean manuscript for chapter: %s
' "$chapter" >&2
        exit 1
    fi
    mkdir -p "$root/build/$chapter"
    (
        cd -- "$root/chapters/$chapter"
        pandoc "chapter$chapter.ko.md" --standalone --template=chapter.tex             --pdf-engine=xelatex --output="$root/build/$chapter/chapter$chapter.ko.pdf"
    )
done
