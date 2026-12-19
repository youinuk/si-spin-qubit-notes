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

for target in "$@"; do
    if [[ "$target" == "part1" ]]; then
        for ch in 01 02 03 04 05 06; do
            if [[ -f "$root/chapters/$ch/chapter$ch.ko.md" ]]; then
                bash "$0" "$ch"
            fi
        done
    elif [[ "$target" =~ ^[0-9]{2}$ && -f "$root/chapters/$target/chapter$target.ko.md" ]]; then
        mkdir -p "$root/build/$target"
        (
            cd -- "$root/chapters/$target"
            pandoc "chapter$target.ko.md" --from=markdown-smart --standalone --no-highlight \
                --template=chapter.tex --pdf-engine=xelatex \
                --output="$root/build/$target/chapter$target.ko.pdf"
        )
    elif [[ "$target" =~ ^[AB]$ && -f "$root/appendices/$target/appendix$target.ko.md" ]]; then
        mkdir -p "$root/build/appendix-$target"
        (
            cd -- "$root/appendices/$target"
            pandoc "appendix$target.ko.md" --from=markdown-smart --standalone --no-highlight \
                --template=chapter.tex --pdf-engine=xelatex \
                --output="$root/build/appendix-$target/appendix$target.ko.pdf"
        )
    else
        printf 'No Korean manuscript for target: %s\n' "$target" >&2
        exit 1
    fi
done
