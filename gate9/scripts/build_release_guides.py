from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import sys

from build_bilingual_guide import (
    Translator,
    gather_block,
    gather_paragraph,
    is_blockquote,
    is_heading,
    is_image,
    is_indented_code,
    is_list_line,
    is_separator,
    is_table_line,
    make_toc,
    slugify,
    split_table_row,
    translate_blockquote,
    translate_list,
)


ROOT = Path(__file__).resolve().parents[1]
SOURCE_MD = ROOT / "gate9_user_guide.md"
EN_TOC_MD = ROOT / "gate9_user_guide_en.md"
ZH_MD = ROOT / "gate9_user_guide_zh.md"


@dataclass
class EnHeading:
    level: int
    english: str
    chinese: str
    anchor: str


def skip_html_comment(lines: list[str], i: int) -> tuple[list[str], int]:
    line = lines[i]
    if line.strip().startswith("<!-- Source:"):
        return [line], i + 1
    i += 1
    while i < len(lines):
        if "-->" in lines[i]:
            i += 1
            break
        i += 1
    return [], i


def translate_table_only(block: list[str], translator: Translator) -> list[str]:
    result: list[str] = []
    for line in block:
        if is_separator(line):
            result.append(line)
            continue
        cells = split_table_row(line)
        result.append("| " + " | ".join(translator.translate(cell) if cell else "" for cell in cells) + " |")
    return result


def collect_en_headings(lines: list[str]) -> list[EnHeading]:
    headings: list[EnHeading] = []
    seen: dict[str, int] = {}
    i = 0
    in_code = False
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("<!--"):
            _, i = skip_html_comment(lines, i)
            continue
        if line.startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if not in_code and is_heading(line):
            match = re.match(r"^(#{1,6})\s+(.*)$", line)
            assert match
            hashes, title = match.groups()
            anchor = slugify(title, seen)
            headings.append(EnHeading(len(hashes), title, "", anchor))
        i += 1
    return headings


def build_english_with_toc(lines: list[str]) -> None:
    headings = collect_en_headings(lines)
    by_title: dict[str, list[str]] = {}
    for heading in headings:
        by_title.setdefault(heading.english, []).append(heading.anchor)

    out = [
        "# GATE 9 User Guide",
        "",
        "Online source: https://opengate.readthedocs.io/en/latest/visualization.html",
        "Source repository: https://github.com/OpenGATE/Gate/tree/develop/docs",
        f"Commit: `{(ROOT / 'source_commit.txt').read_text(encoding='utf-8').strip()}`",
        "",
        "## Table of Contents",
        "",
    ]
    for heading in headings:
        if heading.level > 4:
            continue
        indent = "  " * max(0, heading.level - 1)
        out.append(f"{indent}- [{heading.english}](#{heading.anchor})")
    out.append("")

    seen_index: dict[str, int] = {}
    i = 0
    in_code = False
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("<!--"):
            kept, i = skip_html_comment(lines, i)
            out.extend(kept)
            continue
        if line.startswith("```"):
            in_code = not in_code
            out.append(line)
            i += 1
            continue
        if not in_code and is_heading(line):
            match = re.match(r"^(#{1,6})\s+(.*)$", line)
            assert match
            title = match.group(2)
            index = seen_index.get(title, 0)
            seen_index[title] = index + 1
            out.append(f'<a id="{by_title[title][index]}"></a>')
            out.append(line)
            i += 1
            continue
        out.append(line)
        i += 1

    EN_TOC_MD.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(f"Wrote {EN_TOC_MD}")


def build_chinese(lines: list[str], translator: Translator) -> None:
    body: list[str] = []
    headings = []
    seen_slugs: dict[str, int] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("<!--"):
            kept, i = skip_html_comment(lines, i)
            body.extend(kept)
            continue
        if line.startswith("```"):
            block = [line]
            i += 1
            while i < len(lines):
                block.append(lines[i])
                if lines[i].startswith("```"):
                    i += 1
                    break
                i += 1
            body.extend(block)
            continue
        if is_indented_code(line):
            block, i = gather_block(lines, i, lambda item: is_indented_code(item) or not item.strip())
            while block and not block[-1].strip():
                i -= 1
                block.pop()
            body.extend(block)
            continue
        if not line.strip() or is_image(line):
            body.append(line)
            i += 1
            continue
        if is_heading(line):
            match = re.match(r"^(#{1,6})\s+(.*)$", line)
            assert match
            hashes, title = match.groups()
            chinese = translator.translate(title)
            anchor = slugify(chinese, seen_slugs)
            headings.append(EnHeading(len(hashes), title, chinese, anchor))
            body.append(f'<a id="{anchor}"></a>')
            body.append(f"{hashes} {chinese}")
            i += 1
            continue
        if is_table_line(line):
            block, i = gather_block(lines, i, is_table_line)
            body.extend(translate_table_only(block, translator))
            continue
        if is_list_line(line):
            block, i = gather_block(lines, i, lambda item: is_list_line(item) or not item.strip())
            while block and not block[-1].strip():
                i -= 1
                block.pop()
            body.extend(translate_list(block, translator))
            continue
        if is_blockquote(line):
            block, i = gather_block(lines, i, is_blockquote)
            body.extend(translate_blockquote(block, translator))
            continue
        block, i = gather_paragraph(lines, i)
        paragraph = " ".join(part.strip() for part in block)
        body.append(translator.translate(paragraph))

    header = [
        "# GATE 9 用户指南",
        "",
        "本文件为中文译本。代码块、命令、API 名称、链接和图片路径保持原样，便于复制与核对。",
        "",
        "## 目录",
        "",
    ]
    for heading in headings:
        if heading.level > 4:
            continue
        indent = "  " * max(0, heading.level - 1)
        header.append(f"{indent}- [{heading.chinese}](#{heading.anchor})")
    header.append("")

    ZH_MD.write_text("\n".join(header + body).rstrip() + "\n", encoding="utf-8")
    translator.save()
    print(f"Wrote {ZH_MD}")
    print(f"New translation calls: {translator.calls}")


def main() -> int:
    lines = SOURCE_MD.read_text(encoding="utf-8").splitlines()
    build_english_with_toc(lines)
    build_chinese(lines, Translator())
    return 0


if __name__ == "__main__":
    sys.exit(main())
