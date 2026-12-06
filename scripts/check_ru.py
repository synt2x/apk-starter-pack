#!/usr/bin/env python3
"""Проверка пар «английский оригинал -> русский перевод».

Ищет все .md внутри skills/, у каждого не-русского файла требует .ru.md,
сравнивает число заголовков и размеры. Код возврата 1, если что-то не так.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

# Навыки, написанные изначально по-русски: у них нет .ru.md.
RUSSIAN_NATIVE = {"apk-starter"}

HEADING = re.compile(r"^#{1,6}\s", re.MULTILINE)


def skill_name(path: Path) -> str:
    rel = path.relative_to(SKILLS)
    return rel.parts[0]


def is_translation(path: Path) -> bool:
    return path.name.endswith(".ru.md")


def target_for(path: Path) -> Path:
    return path.with_name(path.name[: -len(".md")] + ".ru.md")


def count_headings(text: str) -> int:
    return len(HEADING.findall(text))


def main() -> int:
    problems: list[str] = []
    rows: list[tuple[str, int, int, float]] = []

    for src in sorted(SKILLS.rglob("*.md")):
        if is_translation(src):
            continue
        if skill_name(src) in RUSSIAN_NATIVE:
            continue

        dst = target_for(src)
        rel = src.relative_to(ROOT).as_posix()

        if not dst.exists():
            problems.append(f"нет перевода: {rel} -> {dst.relative_to(ROOT).as_posix()}")
            continue

        src_text = src.read_text(encoding="utf-8")
        dst_text = dst.read_text(encoding="utf-8")

        src_h = count_headings(src_text)
        dst_h = count_headings(dst_text)
        if src_h != dst_h:
            problems.append(f"разное число заголовков: {rel} ({src_h}) / {dst.name} ({dst_h})")

        ratio = len(dst_text.encode("utf-8")) / max(len(src_text.encode("utf-8")), 1)
        if not 0.5 <= ratio <= 2.5:
            problems.append(f"подозрительный размер: {rel} / {dst.name} = x{ratio:.2f}")

        rows.append((rel, src_h, dst_h, ratio))

    for rel, src_h, dst_h, ratio in rows:
        print(f"ok  {rel:45} headings {src_h:>2}/{dst_h:<2}  x{ratio:.2f}")

    for problem in problems:
        print(f"!!  {problem}", file=sys.stderr)

    print(f"\nфайлов проверено: {len(rows)}, проблем: {len(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
