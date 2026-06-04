from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import time
from typing import Iterable

from deep_translator import GoogleTranslator


ROOT = Path(__file__).resolve().parents[1]
SOURCE_MD = ROOT / "gate9_user_guide.md"
OUTPUT_MD = ROOT / "gate9_user_guide_bilingual.md"
CACHE_PATH = ROOT / ".translation_cache_en_zh.json"


TECH_TERMS = [
    "OpenGATE",
    "GATE",
    "Geant4",
    "Geant4-DNA",
    "Python",
    "NumPy",
    "SciPy",
    "ITK",
    "ROOT",
    "DICOM",
    "PET",
    "SPECT",
    "CT",
    "MRI",
    "LINAC",
    "GAN",
    "OptiGAN",
    "Actor",
    "Actors",
    "actor",
    "actors",
    "Source",
    "Sources",
    "source",
    "sources",
    "Volume",
    "Volumes",
    "volume",
    "volumes",
    "Filter",
    "Filters",
    "filter",
    "filters",
    "Simulation",
    "simulation",
    "PhysicsList",
    "PhaseSpace",
    "Voxel",
    "Voxelized",
    "DoseActor",
    "PhaseSpaceActor",
    "SimulationStatisticsActor",
]


@dataclass
class Heading:
    level: int
    english: str
    chinese: str
    anchor: str


class Translator:
    def __init__(self) -> None:
        self._translator = GoogleTranslator(source="en", target="zh-CN")
        self._cache = self._load_cache()
        self.calls = 0

    def _load_cache(self) -> dict[str, str]:
        if not CACHE_PATH.exists():
            return {}
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))

    def save(self) -> None:
        CACHE_PATH.write_text(
            json.dumps(self._cache, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

    def translate(self, text: str) -> str:
        normalized = text.strip()
        if not normalized:
            return ""
        key = sha256(normalized.encode("utf-8")).hexdigest()
        if key in self._cache:
            cached = self._cache[key]
            if not re.search(r"ZXQ\d{4}QXZ|｟PH\d{4}｠|§\d{4}§", cached):
                return cached
            del self._cache[key]

        protected, placeholders = protect_fragments(normalized)
        result = self._translate_with_retry(protected)
        if result is None:
            result = protected
        for placeholder, value in reversed(placeholders.items()):
            result = result.replace(placeholder, value)
            index = placeholder.strip("§")
            result = re.sub(rf"§\s*{re.escape(index)}\s*§", lambda _match: value, result)
        result = cleanup_translation(result)
        self._cache[key] = result
        self.calls += 1
        if self.calls % 25 == 0:
            self.save()
            print(f"Translated {self.calls} new blocks...", flush=True)
        return result

    def _translate_with_retry(self, text: str) -> str | None:
        last_error: Exception | None = None
        for attempt in range(5):
            try:
                return self._translator.translate(text)
            except Exception as exc:  # pragma: no cover - network/service variability
                last_error = exc
                time.sleep(1.5 * (attempt + 1))
        raise RuntimeError(f"Translation failed after retries: {last_error}") from last_error


def protect_fragments(text: str) -> tuple[str, dict[str, str]]:
    placeholders: dict[str, str] = {}

    def add(value: str) -> str:
        key = f"§{len(placeholders):04d}§"
        placeholders[key] = value
        return key

    patterns = [
        r"`[^`]+`",
        r"https?://[^\s)>\"]+",
        r"<span[^>]*>.*?</span>",
        r"\b[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)+\b",
        r"\b[A-Za-z_]+_[A-Za-z0-9_]+\b",
        r"\b[A-Z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*\b",
    ]
    for pattern in patterns:
        text = re.sub(pattern, lambda match: add(match.group(0)), text)

    for term in sorted(TECH_TERMS, key=len, reverse=True):
        text = re.sub(rf"\b{re.escape(term)}\b", lambda match: add(match.group(0)), text)

    return text, placeholders


def cleanup_translation(text: str) -> str:
    replacements = {
        "演员": "Actor",
        "参与者": "Actor",
        "体积": "Volume",
        "卷": "Volume",
        "源代码": "Source",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    text = re.sub(r"\s+([，。；：！？、）])", r"\1", text)
    text = re.sub(r"([（])\s+", r"\1", text)
    return text.strip()


def slugify(text: str, seen: dict[str, int]) -> str:
    slug = re.sub(r"<[^>]+>", "", text).lower()
    slug = re.sub(r"`([^`]+)`", r"\1", slug)
    slug = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", slug).strip("-")
    if not slug:
        slug = "section"
    count = seen.get(slug, 0)
    seen[slug] = count + 1
    return slug if count == 0 else f"{slug}-{count + 1}"


def is_heading(line: str) -> bool:
    return bool(re.match(r"^#{1,6}\s+\S", line))


def is_image(line: str) -> bool:
    return bool(re.match(r"^\s*!\[[^\]]*\]\([^)]+\)\s*$", line))


def is_html_comment(line: str) -> bool:
    return line.strip().startswith("<!--") and line.strip().endswith("-->")


def is_table_line(line: str) -> bool:
    stripped = line.strip()
    return stripped.startswith("|") and stripped.endswith("|")


def is_list_line(line: str) -> bool:
    return bool(re.match(r"^(\s*)([-*+]|\d+\.)\s+", line))


def is_blockquote(line: str) -> bool:
    return line.startswith(">")


def is_indented_code(line: str) -> bool:
    return line.startswith("    ") or line.startswith("\t")


def is_separator(line: str) -> bool:
    stripped = line.strip()
    return bool(re.match(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?$", stripped))


def gather_block(lines: list[str], start: int, predicate) -> tuple[list[str], int]:
    block: list[str] = []
    i = start
    while i < len(lines) and predicate(lines[i]):
        block.append(lines[i])
        i += 1
    return block, i


def gather_paragraph(lines: list[str], start: int) -> tuple[list[str], int]:
    block: list[str] = []
    i = start
    while i < len(lines):
        line = lines[i]
        if (
            not line.strip()
            or is_heading(line)
            or is_image(line)
            or is_html_comment(line)
            or is_table_line(line)
            or is_list_line(line)
            or is_blockquote(line)
            or is_indented_code(line)
            or line.startswith("```")
        ):
            break
        block.append(line)
        i += 1
    return block, i


def translate_list(block: Iterable[str], translator: Translator) -> list[str]:
    result: list[str] = []
    for line in block:
        match = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", line)
        if not match:
            result.append(line)
            continue
        indent, marker, text = match.groups()
        result.append(f"{indent}{marker} {translator.translate(text)}")
    return result


def translate_blockquote(block: Iterable[str], translator: Translator) -> list[str]:
    result: list[str] = []
    for line in block:
        text = re.sub(r"^>\s?", "", line).strip()
        if not text:
            result.append(">")
        elif text.startswith("[!"):
            result.append(line)
        else:
            result.append("> " + translator.translate(text))
    return result


def split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def translate_table(block: Iterable[str], translator: Translator) -> list[str]:
    result: list[str] = []
    for line in block:
        if is_separator(line):
            result.append(line)
            continue
        cells = split_table_row(line)
        result.append("| " + " | ".join(translator.translate(cell) if cell else "" for cell in cells) + " |")
    return result


def make_toc(headings: list[Heading]) -> list[str]:
    toc = [
        "## 目录 / Table of Contents",
        "",
    ]
    for heading in headings:
        if heading.level > 4:
            continue
        indent = "  " * max(0, heading.level - 1)
        toc.append(f"{indent}- [{heading.english} / {heading.chinese}](#{heading.anchor})")
    return toc


def build_bilingual(lines: list[str], translator: Translator) -> tuple[list[str], list[Heading]]:
    output: list[str] = []
    headings: list[Heading] = []
    seen_slugs: dict[str, int] = {}
    i = 0
    while i < len(lines):
        line = lines[i]

        if line.strip().startswith("<!--"):
            keep_comment = line.strip().startswith("<!-- Source:")
            if keep_comment:
                output.append(line)
            i += 1
            if "-->" in line:
                continue
            while i < len(lines):
                if keep_comment:
                    output.append(lines[i])
                if "-->" in lines[i]:
                    i += 1
                    break
                i += 1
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
            output.extend(block)
            continue

        if is_indented_code(line):
            block, i = gather_block(lines, i, lambda item: is_indented_code(item) or not item.strip())
            while block and not block[-1].strip():
                i -= 1
                block.pop()
            output.extend(block)
            continue

        if not line.strip() or is_html_comment(line) or is_image(line):
            output.append(line)
            i += 1
            continue

        if is_heading(line):
            match = re.match(r"^(#{1,6})\s+(.*)$", line)
            assert match
            hashes, title = match.groups()
            chinese = translator.translate(title)
            anchor = slugify(f"{title}-{chinese}", seen_slugs)
            headings.append(Heading(len(hashes), title, chinese, anchor))
            output.append(f'<a id="{anchor}"></a>')
            output.append(line)
            output.append("")
            output.append(f"**中文：{chinese}**")
            i += 1
            continue

        if is_table_line(line):
            block, i = gather_block(lines, i, is_table_line)
            output.extend(block)
            output.append("")
            output.append("中文：")
            output.extend(translate_table(block, translator))
            continue

        if is_list_line(line):
            block, i = gather_block(lines, i, lambda item: is_list_line(item) or not item.strip())
            while block and not block[-1].strip():
                i -= 1
                block.pop()
            output.extend(block)
            output.append("")
            output.append("中文：")
            output.extend(translate_list(block, translator))
            continue

        if is_blockquote(line):
            block, i = gather_block(lines, i, is_blockquote)
            output.extend(block)
            output.append("")
            output.extend(translate_blockquote(block, translator))
            continue

        block, i = gather_paragraph(lines, i)
        paragraph = " ".join(part.strip() for part in block)
        output.extend(block)
        output.append("")
        output.append(f"> 中文：{translator.translate(paragraph)}")

    return output, headings


def main() -> int:
    translator = Translator()
    lines = SOURCE_MD.read_text(encoding="utf-8").splitlines()
    body, headings = build_bilingual(lines, translator)
    toc = make_toc(headings)

    header = [
        "# GATE 9 User Guide / GATE 9 用户指南",
        "",
        "本文件为中英双语版：英文原文在前，中文译文紧随其后。代码块、命令、API 名称、链接和图片路径保持原样，便于复制与核对。",
        "",
        "## 术语说明 / Terminology Notes",
        "",
        "- Actor：GATE 中用于记录、统计、筛选或处理模拟信息的组件，保留英文术语。",
        "- Source：粒子或放射性源组件，保留英文术语。",
        "- Volume：几何体或体积组件，保留英文术语。",
        "- Filter：用于筛选粒子、步进或事件的组件，保留英文术语。",
        "- Geant4、OpenGATE、GATE、Python、ROOT、DICOM、PET、SPECT 等专有名词保持英文。",
        "",
    ]
    OUTPUT_MD.write_text("\n".join(header + toc + [""] + body).rstrip() + "\n", encoding="utf-8")
    translator.save()
    print(f"Wrote {OUTPUT_MD}")
    print(f"Headings in TOC: {len(headings)}")
    print(f"New translation calls: {translator.calls}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
