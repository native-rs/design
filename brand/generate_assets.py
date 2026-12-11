#!/usr/bin/env python3
"""Собирает логотип, значки компонентов и баннеры native. из токенов.

Все ассеты — плоские SVG. Текст переводится в кривые из Inter, поэтому
результат не зависит от шрифтов на машине и в браузере.

Зависимость: fonttools (`pip install fonttools`).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

BRAND = Path(__file__).resolve().parent
TOKENS = json.loads((BRAND.parent / "tokens" / "native-ui.v2.json").read_text(encoding="utf-8"))
FONTS = {
    400: TTFont(BRAND / "fonts" / "Inter-400Regular.ttf"),
    700: TTFont(BRAND / "fonts" / "Inter-700Bold.ttf"),
}

# Порядок задаёт порядок строк в баннере организации.
COMPONENTS = [
    ("path", "Path", "Файловый менеджер"),
    ("clip", "Clip", "История буфера обмена"),
    ("run", "Run", "Запуск и поиск"),
    ("ctrl", "Ctrl", "Быстрые настройки"),
    ("shift", "Shift", "Раскладка окон"),
    ("flow", "Flow", "Копирование и перенос файлов"),
    ("srez", "Srez", "Снимки экрана и пометки"),
    ("hub", "Hub", "Установка и обновления"),
]
PLATFORM = [
    ("design", "design", "Токены, спецификация интерфейса и айдентика"),
    ("sdk", "sdk", "Общие Rust-библиотеки и GPUI-кит"),
    ("bridge", "bridge", "Интеграция с Windows и локальный IPC"),
    ("benchmarks", "benchmarks", "Воспроизводимые замеры"),
    ("website", "website", "Сайт и загрузки"),
]


def text(value: str, x: float, baseline: float, size: float, weight: int, fill: str, tracking: float = 0.0) -> tuple[str, float]:
    """Возвращает <path> с текстом в кривых и его ширину."""
    font = FONTS[weight]
    glyphs = font.getGlyphSet()
    cmap = font.getBestCmap()
    scale = size / font["head"].unitsPerEm
    pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.2f}".rstrip("0").rstrip("."))
    cursor = x
    for char in value:
        name = cmap[ord(char)]
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, cursor, baseline)))
        cursor += glyphs[name].width * scale + tracking
    return f'<path d="{pen.getCommands()}" fill="{fill}"/>', cursor - tracking - x


def glyph(name: str, x: float, y: float, size: float, fill: str) -> str:
    source = (BRAND / "glyphs" / f"{name}.svg").read_text(encoding="utf-8")
    body = re.search(r"<svg[^>]*>(.*)</svg>", source, re.S).group(1)
    return f'<g transform="translate({x:g} {y:g}) scale({size / 24:g})" fill="{fill}">{body}</g>'


def mark(theme: dict, x: float, y: float, size: float) -> str:
    """Знак native.: плоская плитка цвета действия с «n.» внутри."""
    letter, width = text("n.", 0, 0, size * 0.56, 700, theme["action_text"], -size * 0.01)
    offset_x = x + (size - width) / 2
    offset_y = y + size * 0.68
    return (
        f'<rect x="{x:g}" y="{y:g}" width="{size:g}" height="{size:g}" rx="{size * 0.22:g}" fill="{theme["action"]}"/>'
        f'<g transform="translate({offset_x:.2f} {offset_y:.2f})">{letter}</g>'
    )


def svg(width: int, height: int, body: str, label: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{label}">{body}</svg>\n'
    )


def component_icon(name: str, title: str, theme: dict) -> str:
    body = (
        f'<rect x="0.5" y="0.5" width="63" height="63" rx="14" fill="{theme["panel"]}" stroke="{theme["rule"]}"/>'
        + glyph(name, 16, 16, 32, theme["ink"])
    )
    return svg(64, 64, body, title)


def mark_icon(theme: dict) -> str:
    return svg(64, 64, mark(theme, 0, 0, 64), "native.")


def wordmark(theme: dict) -> str:
    word, width = text("native.", 80, 45, 40, 700, theme["ink"], -1.0)
    return svg(int(80 + width + 4), 64, mark(theme, 0, 0, 64) + word, "native.")


def nav_row(theme: dict, x: float, y: float, width: float, name: str, title: str, note: str, active: bool) -> str:
    parts = []
    if active:
        parts.append(f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="36" rx="6" fill="{theme["selected"]}"/>')
        parts.append(f'<rect x="{x:g}" y="{y + 10:g}" width="3" height="16" rx="1.5" fill="{theme["action"]}"/>')
    parts.append(glyph(name, x + 14, y + 9, 18, theme["ink"]))
    label, _ = text(title, x + 44, y + 23, 14, 400, theme["ink"])
    hint, hint_width = text(note, 0, y + 23, 13, 400, theme["muted"])
    parts.append(label)
    parts.append(f'<g transform="translate({x + width - 14 - hint_width:.2f} 0)">{hint}</g>')
    return "".join(parts)


def org_banner(theme: dict) -> str:
    width, height = 1280, 400
    parts = [f'<rect width="{width}" height="{height}" rx="8" fill="{theme["canvas"]}"/>']
    parts.append(mark(theme, 72, 112, 56))
    word, _ = text("native.", 144, 157, 52, 700, theme["ink"], -1.4)
    parts.append(word)
    for index, line in enumerate(["Утилиты для Windows 11 на Rust.", "Одна визуальная система, общий системный слой."]):
        tagline, _ = text(line, 72, 222 + index * 30, 20, 400, theme["muted"])
        parts.append(tagline)
    panel_x, panel_y, panel_w = 760, 40, 448
    panel_h = 16 + len(COMPONENTS) * 38
    parts.append(
        f'<rect x="{panel_x + 0.5}" y="{panel_y + 0.5}" width="{panel_w - 1}" height="{panel_h - 1}" rx="8" '
        f'fill="{theme["paper"]}" stroke="{theme["rule"]}"/>'
    )
    for index, (name, title, note) in enumerate(COMPONENTS):
        parts.append(nav_row(theme, panel_x + 8, panel_y + 9 + index * 38, panel_w - 16, name, title, note, index == 0))
    return svg(width, height, "".join(parts), "native. — утилиты для Windows 11 на Rust")


def repo_header(theme: dict, name: str, note: str) -> str:
    width, height = 1280, 200
    parts = [f'<rect width="{width}" height="{height}" rx="8" fill="{theme["canvas"]}"/>']
    parts.append(mark(theme, 72, 60, 44))
    word, word_width = text("native.", 130, 95, 40, 700, theme["ink"], -1.0)
    slash, slash_width = text("/", 130 + word_width + 14, 95, 40, 400, theme["disabled_text"])
    repo, _ = text(name, 130 + word_width + 14 + slash_width + 12, 95, 40, 400, theme["muted"], -0.6)
    line, _ = text(note, 72, 146, 18, 400, theme["muted"])
    parts += [word, slash, repo, line]
    parts.append(glyph(name, width - 72 - 56, 72, 56, theme["disabled_text"]))
    return svg(width, height, "".join(parts), f"native. / {name}")


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    count = 0
    for mode in ("light", "dark"):
        theme = TOKENS[mode]
        write(BRAND / "logo" / f"mark-{mode}.svg", mark_icon(theme))
        write(BRAND / "logo" / f"wordmark-{mode}.svg", wordmark(theme))
        write(BRAND / "banners" / f"org-{mode}.svg", org_banner(theme))
        count += 3
        for name, title, _ in COMPONENTS + PLATFORM:
            write(BRAND / "icons" / f"{name}-{mode}.svg", component_icon(name, title, theme))
            count += 1
        for name, title, note in PLATFORM:
            write(BRAND / "banners" / f"{name}-{mode}.svg", repo_header(theme, title, note))
            count += 1
    print(f"Собрано файлов: {count}")


if __name__ == "__main__":
    main()
