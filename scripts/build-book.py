#!/usr/bin/env python3
"""Build available chapters and Appendices A–B as one collected PDF."""

import argparse
import json
import subprocess
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
ATTRIBUTE_POSITION = {
    "Header": 1, "Div": 0, "Span": 0, "Image": 0, "Link": 0,
    "Code": 0, "CodeBlock": 0, "Table": 0, "Figure": 0,
}


def discover_chapters(lang):
    """Return sorted chapter numbers that have a manuscript for `lang`."""
    chapters = []
    for ch_dir in sorted((ROOT / "chapters").glob("[0-9][0-9]")):
        num = int(ch_dir.name)
        if (ch_dir / f"chapter{num:02}.{lang}.md").is_file():
            chapters.append(num)
    return chapters


def parse_chapter_spec(spec, available):
    """Parse --chapters spec: 'all', 'part1', 'part23', '01-05', '01-06', '07-14', etc."""
    spec = spec.strip().lower()
    if spec == "all":
        return list(available)
    if spec == "part1":
        selected = [c for c in available if 1 <= c <= 6]
        if not selected:
            raise ValueError("No Part I (01–06) chapters found for this language.")
        return selected
    if spec == "part23":
        selected = [c for c in available if 7 <= c <= 14]
        if not selected:
            raise ValueError("No Part II–III (07–14) chapters found for this language.")
        return selected

    selected = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            lo, hi = (int(x) for x in part.split("-", 1))
            selected.extend(range(lo, hi + 1))
        else:
            selected.append(int(part))
    selected = sorted(set(selected))
    missing = [c for c in selected if c not in available]
    if missing:
        raise ValueError(f"Requested chapters unavailable for this language: {missing}")
    return selected


def format_ranges(nums):
    if not nums:
        return ""
    ranges = []
    start = prev = nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n
        else:
            ranges.append((start, prev))
            start = prev = n
    ranges.append((start, prev))
    return ", ".join(f"{a}" if a == b else f"{a}–{b}" for a, b in ranges)


def slug_ranges(nums):
    if not nums:
        return "none"
    ranges = []
    start = prev = nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n
        else:
            ranges.append((start, prev))
            start = prev = n
    ranges.append((start, prev))
    return "-".join(f"{a:02}" if a == b else f"{a:02}-{b:02}" for a, b in ranges)


def build_metadata(lang, chapters, include_appendices):
    ch_label = format_ranges(chapters)
    has_part1 = any(c <= 6 for c in chapters)
    has_part23 = any(c >= 7 for c in chapters)
    missing_p1 = [c for c in range(1, 7) if c not in chapters]

    if lang == "ko":
        locale = "ko-KR"
        title = "실리콘 양자점과 스핀 큐비트 강의 노트"
        if has_part1 and has_part23:
            subtitle = "실리콘 양자점·스핀 제어부터 밸리 동역학과 스핀–밸리 셔틀링까지"
        elif has_part1:
            subtitle = "1부. 실리콘 양자점과 스핀 제어"
        else:
            subtitle = "밸리 동역학과 스핀–밸리 셔틀링"
        suffix = "과 부록" if include_appendices else ""
        footer = f"실리콘 양자점과 스핀 큐비트 / {ch_label}장{suffix}"
        app_text = "과 부록 A–B" if include_appendices else ""
        if missing_p1:
            miss_label = format_ranges(missing_p1)
            editionnote = (
                f"이 한국어 합본은 {ch_label}장{app_text}을 묶었다. "
                f"본문에서 {miss_label}장을 가리키는 참조는 전체 강의 노트의 장 번호다."
            )
        else:
            editionnote = f"이 한국어 합본은 {ch_label}장{app_text}을 묶었다."
    else:
        locale = "en-US"
        title = "Silicon Quantum Dot Spin Qubit Notes"
        if has_part1 and has_part23:
            subtitle = "From silicon quantum dots and spin control to valley dynamics and shuttling"
        elif has_part1:
            subtitle = "Part I. Silicon quantum dots and spin control"
        else:
            subtitle = "Valley dynamics and spin--valley shuttling"
        suffix = " and Appendices" if include_appendices else ""
        footer = f"Silicon Quantum Dot Spin Qubits / Chapters {ch_label}{suffix}"
        app_text = " and Appendices A--B" if include_appendices else ""
        if missing_p1:
            miss_label = format_ranges(missing_p1).replace("–", "--")
            editionnote = (
                f"English collected edition of Chapters {ch_label.replace('–', '--')}{app_text}. "
                f"References to Chapters {miss_label} use the numbering of the full lecture notes."
            )
        else:
            editionnote = f"English collected edition of Chapters {ch_label.replace('–', '--')}{app_text}."

    return locale, title, subtitle, footer, editionnote


def read_manuscript(path, lang):
    reader = "markdown+smart" if lang == "en" else "markdown-smart"
    return json.loads(subprocess.check_output(
        ["pandoc", str(path), f"--from={reader}", "--to=json"], cwd=ROOT
    ))


def move_links_and_assets(node, path, namespace, namespaces):
    if isinstance(node, list):
        for child in node:
            move_links_and_assets(child, path, namespace, namespaces)
        return
    if not isinstance(node, dict):
        return

    kind = node.get("t")
    content = node.get("c")
    if kind in ATTRIBUTE_POSITION:
        attr = content[ATTRIBUTE_POSITION[kind]]
        if attr[0]:
            attr[0] = f"{namespace}-{attr[0]}"
    if kind == "Image":
        target = content[2]
        if target[0].startswith("figures/"):
            target[0] = str((path.parent / unquote(target[0])).relative_to(ROOT))
    if kind == "Link":
        target = content[2]
        file_name, _, anchor = target[0].partition("#")
        if not file_name and anchor:
            target[0] = f"#{namespace}-{anchor}"
        elif file_name.endswith(".md") and "://" not in file_name:
            linked_path = (path.parent / unquote(file_name)).resolve()
            if linked_path in namespaces:
                linked_namespace = namespaces[linked_path]
                target[0] = f"#{linked_namespace}-{anchor or 'start'}"

    move_links_and_assets(content, path, namespace, namespaces)


def make_book(lang, chapters, include_appendices=True):
    manuscripts = [
        (f"ch{chapter:02}", (ROOT / f"chapters/{chapter:02}/chapter{chapter:02}.{lang}.md").resolve())
        for chapter in chapters
    ]
    if include_appendices:
        for letter in "AB":
            app_path = (ROOT / f"appendices/{letter}/appendix{letter}.{lang}.md").resolve()
            if app_path.is_file():
                manuscripts.append((f"app-{letter.lower()}", app_path))

    namespaces = {path: namespace for namespace, path in manuscripts}
    locale, title, subtitle, footer, editionnote = build_metadata(lang, chapters, include_appendices)
    combined = None
    for namespace, path in manuscripts:
        source = read_manuscript(path, lang)
        if combined is None:
            combined = {
                "pandoc-api-version": source["pandoc-api-version"],
                "meta": {
                    "lang": {"t": "MetaString", "c": locale},
                    "title": {"t": "MetaString", "c": title},
                    "subtitle": {"t": "MetaString", "c": subtitle},
                    "footer": {"t": "MetaString", "c": footer},
                    "editionnote": {"t": "MetaString", "c": editionnote},
                },
                "blocks": [],
            }
        else:
            combined["blocks"].append({"t": "RawBlock", "c": ["latex", r"\clearpage"]})
        blocks = source["blocks"]
        if blocks[0]["t"] != "Header" or blocks[0]["c"][0] != 1:
            raise ValueError(f"Expected a chapter heading in {path}")
        blocks[0]["c"][1][0] = "start"
        move_links_and_assets(blocks, path, namespace, namespaces)
        combined["blocks"].extend(blocks)
    return combined


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=("ko", "en"), default="ko")
    parser.add_argument(
        "--chapters",
        default="all",
        help="Chapters to include: 'all' (auto-detected), 'part1' (available 01–06), 'part23' (07–14), or explicit ranges like '01-05'.",
    )
    parser.add_argument("--no-appendices", action="store_true", help="Exclude Appendices A and B.")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--to-latex", action="store_true", help="Write standalone LaTeX instead of PDF.")
    options = parser.parse_args()

    lang = options.lang
    available = discover_chapters(lang)
    chapters = parse_chapter_spec(options.chapters, available)
    include_appendices = not options.no_appendices
    ext = "tex" if options.to_latex else "pdf"
    slug = slug_ranges(chapters)
    output = (options.output or ROOT / f"build/lecture-notes-{slug}.{lang}.{ext}").resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        "pandoc", "--from=json", "--standalone", "--no-highlight",
        f"--template=templates/book.{lang}.tex",
        "--output", str(output),
    ]
    if options.to_latex:
        cmd.append("--to=latex")
    else:
        cmd.append("--pdf-engine=xelatex")

    subprocess.run(
        cmd,
        input=json.dumps(make_book(lang, chapters, include_appendices), ensure_ascii=False).encode(),
        cwd=ROOT,
        check=True,
    )
    print(output)


if __name__ == "__main__":
    main()
