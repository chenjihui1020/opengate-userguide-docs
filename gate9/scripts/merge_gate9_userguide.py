from __future__ import annotations

from pathlib import Path
import re
import sys

import pypandoc


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "source"
OUTPUT = ROOT / "gate9_user_guide.md"
ORDER_FILE = ROOT / "rst_merge_order.txt"
COMMIT_FILE = ROOT / "source_commit.txt"


def parse_toctree_entries(path: Path) -> list[Path]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    entries: list[Path] = []
    i = 0
    while i < len(lines):
        if not lines[i].startswith(".. toctree::"):
            i += 1
            continue
        i += 1
        while i < len(lines):
            line = lines[i]
            if not line.strip():
                i += 1
                continue
            if not line.startswith((" ", "\t")):
                break
            stripped = line.strip()
            if not stripped.startswith(":") and not stripped.startswith(".."):
                entry = stripped.split()[0]
                candidate = SOURCE_DIR / entry
                if candidate.suffix != ".rst":
                    candidate = candidate.with_suffix(".rst")
                if candidate.exists():
                    entries.append(candidate.resolve())
            i += 1
    return entries


def strip_toctrees(text: str) -> str:
    lines = text.splitlines()
    output: list[str] = []
    i = 0
    while i < len(lines):
        if not lines[i].startswith(".. toctree::"):
            output.append(lines[i])
            i += 1
            continue
        i += 1
        while i < len(lines):
            if not lines[i].strip():
                i += 1
                continue
            if not lines[i].startswith((" ", "\t")):
                break
            i += 1
    return "\n".join(output).strip() + "\n"


def expand_includes(text: str, parent: Path) -> str:
    lines = text.splitlines()
    output: list[str] = []
    for line in lines:
        match = re.match(r"^\.\. include::\s+(.+?)\s*$", line)
        if not match:
            output.append(line)
            continue
        included = (parent / match.group(1)).resolve()
        if not included.exists():
            output.append(line)
            continue
        rel = included.relative_to(SOURCE_DIR)
        included_text = included.read_text(encoding="utf-8", errors="replace")
        output.extend(
            [
                "",
                f"<!-- Source include: {rel} -->",
                "",
                expand_includes(included_text, included.parent),
            ]
        )
    return "\n".join(output)


def build_order(path: Path, seen: set[Path], order: list[Path]) -> None:
    path = path.resolve()
    if path in seen:
        return
    seen.add(path)
    order.append(path)
    for child in parse_toctree_entries(path):
        build_order(child, seen, order)


def rewrite_local_images(markdown: str) -> str:
    def replace_figure(match: re.Match[str]) -> str:
        target, alt, caption = match.groups()
        image = f"![{alt}](figures/{Path(target).name})"
        if caption:
            return f"{image}\n\n*{caption.strip()}*"
        return image

    markdown = re.sub(
        r'<figure>\s*<img src="([^"]+)"[^>]*alt="([^"]*)"[^>]*/>\s*(?:<figcaption>(.*?)</figcaption>\s*)?</figure>',
        replace_figure,
        markdown,
        flags=re.S,
    )

    def replace(match: re.Match[str]) -> str:
        alt, target = match.groups()
        if target.startswith(("http://", "https://", "#", "figures/")):
            return match.group(0)
        clean = target.split()[0]
        return f"![{alt}](figures/{Path(clean).name})"

    return re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", replace, markdown)


def convert_rst(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    text = expand_includes(text, path.parent)
    text = strip_toctrees(text)
    markdown = pypandoc.convert_text(
        text,
        "gfm",
        format="rst",
        extra_args=["--wrap=none"],
    )
    markdown = rewrite_local_images(markdown)
    return re.sub(r"\n{3,}", "\n\n", markdown.strip())


def main() -> int:
    order: list[Path] = []
    build_order(SOURCE_DIR / "index.rst", set(), order)
    package_requirements = (SOURCE_DIR / "package_requirements.rst").resolve()
    if package_requirements not in order:
        order.append(package_requirements)
    commit = COMMIT_FILE.read_text(encoding="utf-8").strip()

    chunks = [
        "# GATE 9 User Guide",
        "",
        "Online source: https://opengate.readthedocs.io/en/latest/visualization.html",
        "Source repository: https://github.com/OpenGATE/Gate/tree/develop/docs",
        f"Source commit: `{commit}`",
        "",
        "Merge order: recursive expansion of `index.rst` toctree entries.",
    ]
    for path in order:
        rel = path.relative_to(SOURCE_DIR)
        chunks.extend(["", f"<!-- Source: {rel} -->", "", convert_rst(path)])

    OUTPUT.write_text("\n".join(chunks).rstrip() + "\n", encoding="utf-8")
    order_names = [str(path.relative_to(SOURCE_DIR)) for path in order]
    introduction_index = order_names.index("introduction.rst")
    order_names.insert(introduction_index + 1, "gatert.rst (included by introduction.rst)")
    ORDER_FILE.write_text("\n".join(order_names) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT}")
    print(f"Included {len(order)} RST files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
