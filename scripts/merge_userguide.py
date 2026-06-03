from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import sys

import pypandoc


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "source"
OUTPUT = ROOT / "opengate_user_guide.md"
ORDER_FILE = ROOT / "rst_merge_order.txt"
COMMIT_FILE = ROOT / "source_commit.txt"


@dataclass(frozen=True)
class TocTree:
    caption: str | None
    entries: tuple[str, ...]


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def parse_toctrees(path: Path) -> list[TocTree]:
    lines = read_lines(path)
    trees: list[TocTree] = []
    i = 0
    while i < len(lines):
        if not lines[i].startswith(".. toctree::"):
            i += 1
            continue

        i += 1
        caption: str | None = None
        entries: list[str] = []
        while i < len(lines):
            line = lines[i]
            if line.strip() == "":
                i += 1
                continue
            if not line.startswith((" ", "\t")):
                break

            stripped = line.strip()
            if stripped.startswith(":caption:"):
                caption = stripped.split(":", 2)[-1].strip()
            elif not stripped.startswith(":") and not stripped.startswith(".."):
                entries.append(stripped)
            i += 1

        trees.append(TocTree(caption=caption, entries=tuple(entries)))
    return trees


def strip_toctrees(text: str) -> str:
    lines = text.splitlines()
    result: list[str] = []
    i = 0
    while i < len(lines):
        if not lines[i].startswith(".. toctree::"):
            result.append(lines[i])
            i += 1
            continue

        i += 1
        while i < len(lines):
            line = lines[i]
            if line.strip() == "":
                i += 1
                continue
            if not line.startswith((" ", "\t")):
                break
            i += 1
    return "\n".join(result).strip() + "\n"


def resolve_rst(entry: str) -> Path:
    cleaned = entry.split()[0]
    path = SOURCE_DIR / cleaned
    if path.suffix != ".rst":
        path = path.with_suffix(".rst")
    return path


def build_events(path: Path, visited: set[Path], events: list[tuple[str, str | Path]]) -> None:
    path = path.resolve()
    if path in visited:
        return
    if not path.exists():
        raise FileNotFoundError(f"Missing toctree entry: {path}")

    visited.add(path)
    events.append(("file", path))
    for tree in parse_toctrees(path):
        if tree.caption:
            events.append(("caption", tree.caption))
        for entry in tree.entries:
            build_events(resolve_rst(entry), visited, events)


def convert_rst(path: Path) -> str:
    text = strip_toctrees(path.read_text(encoding="utf-8"))
    markdown = pypandoc.convert_text(
        text,
        "gfm",
        format="rst",
        extra_args=["--wrap=none"],
    )
    markdown = markdown.replace("../figures/", "figures/")
    markdown = markdown.replace("../developer_guide/", "developer_guide/")
    markdown = re.sub(r"\n{3,}", "\n\n", markdown.strip())
    return markdown


def main() -> int:
    events: list[tuple[str, str | Path]] = []
    build_events(SOURCE_DIR / "index.rst", set(), events)

    all_rst = {path.resolve() for path in SOURCE_DIR.glob("*.rst")}
    ordered_rst = [value for kind, value in events if kind == "file"]
    missing = sorted(all_rst - set(ordered_rst))
    if missing:
        raise RuntimeError("RST files not reachable from toctree: " + ", ".join(p.name for p in missing))

    commit = COMMIT_FILE.read_text(encoding="utf-8").strip() if COMMIT_FILE.exists() else "unknown"
    chunks = [
        "# OpenGATE User Guide\n",
        f"Source: https://github.com/OpenGATE/opengate/tree/master/docs/source/user_guide\n",
        f"Commit: `{commit}`\n",
        "Merge order: recursive expansion of `index.rst` toctree entries.\n",
    ]

    order_lines: list[str] = []
    for kind, value in events:
        if kind == "caption":
            chunks.append(f"\n\n## {value}\n")
            continue

        path = Path(value)
        rel = path.relative_to(SOURCE_DIR)
        order_lines.append(str(rel))
        chunks.append(f"\n\n<!-- Source: {rel} -->\n\n")
        chunks.append(convert_rst(path))

    OUTPUT.write_text("\n".join(chunks).strip() + "\n", encoding="utf-8")
    ORDER_FILE.write_text("\n".join(order_lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT}")
    print(f"Included {len(order_lines)} RST files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
