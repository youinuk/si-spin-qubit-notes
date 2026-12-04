#!/usr/bin/env python3
"""Build Chapters 7–14 and Appendices A–B as one PDF."""

import argparse
import json
import subprocess
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
BOOK_METADATA = {
    "en": ("en-US", "Silicon Quantum Dot Spin Qubit Notes",
           "Silicon Quantum Dot Spin Qubits / Chapters 7–14 and Appendices"),
    "ko": ("ko-KR", "실리콘 양자점과 스핀 큐비트 강의 노트",
           "실리콘 양자점과 스핀 큐비트 / 7–14장과 부록"),
}
ATTRIBUTE_POSITION = {
    "Header": 1, "Div": 0, "Span": 0, "Image": 0, "Link": 0,
    "Code": 0, "CodeBlock": 0, "Table": 0, "Figure": 0,
}


def read_manuscript(path, lang):
    reader = "markdown+smart" if lang == "en" else "markdown-smart"
    return json.loads(subprocess.check_output(
        ["pandoc", str(path), f"--from={reader}", "--to=json"], cwd=ROOT
    ))


def move_links_and_assets(node, path, namespace, namespaces):
    """Keep manuscript-relative figures and Markdown links valid in the book."""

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


def make_book(lang):
    manuscripts = [
        (f"ch{chapter:02}", ROOT / f"chapters/{chapter:02}/chapter{chapter:02}.{lang}.md")
        for chapter in range(7, 15)
    ] + [
        (f"app-{letter.lower()}", ROOT / f"appendices/{letter}/appendix{letter}.{lang}.md")
        for letter in "AB"
    ]
    namespaces = {path: namespace for namespace, path in manuscripts}
    locale, title, footer = BOOK_METADATA[lang]
    combined = None
    for namespace, path in manuscripts:
        source = read_manuscript(path, lang)
        if combined is None:
            combined = {
                "pandoc-api-version": source["pandoc-api-version"],
                "meta": {
                    "lang": {"t": "MetaString", "c": locale},
                    "title": {"t": "MetaString", "c": title},
                    "footer": {"t": "MetaString", "c": footer},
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
    parser.add_argument("--output", type=Path)
    options = parser.parse_args()
    lang = options.lang
    output = (options.output or ROOT / f"build/lecture-notes-07-14.{lang}.pdf").resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "pandoc", "--from=json", "--standalone", "--no-highlight",
            f"--template=templates/book.{lang}.tex", "--pdf-engine=xelatex",
            "--output", str(output),
        ],
        input=json.dumps(make_book(lang), ensure_ascii=False).encode(),
        cwd=ROOT,
        check=True,
    )
    print(output)


if __name__ == "__main__":
    main()
