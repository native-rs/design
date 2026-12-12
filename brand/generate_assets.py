#!/usr/bin/env python3
"""Собирает логотип, значки компонентов и баннеры native. из токенов.

Все ассеты — плоские SVG. Баннеры анимированы средствами CSS внутри SVG и
остаются неподвижными, если в системе включено уменьшение движения. Текст переводится в кривые из Inter, поэтому
результат не зависит от шрифтов на машине и в браузере.

Зависимость: fonttools (`pip install fonttools`).
"""

from __future__ import annotations

import json
import re
from string import Template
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
    ("pack", "Pack", "Открывай, собирай и распаковывай ZIP"),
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


EASE = "cubic-bezier(.2,0,0,1)"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def style(css: str) -> str:
    return f"<style>{css}{STILL}</style>"


def mark(theme: dict, x: float, y: float, size: float) -> str:
    """Знак native.: две одинаковые полосы со сдвигом и точка. Сетка 24 × 24."""
    return (
        f'<g transform="translate({x:g} {y:g}) scale({size / 24:g})" fill="{theme["ink"]}">'
        '<rect x="3" y="5.2" width="13" height="5.6" rx="2.8"/>'
        '<rect x="8" y="13.2" width="13" height="5.6" rx="2.8"/>'
        '<circle cx="4.4" cy="16" r="2.2"/></g>'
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


def avatar(theme: dict) -> str:
    """Знак на поле `canvas` для аватара организации."""
    return svg(256, 256, f'<rect width="256" height="256" fill="{theme["canvas"]}"/>' + mark(theme, 56, 56, 144), "native.")


def lockup(theme: dict, x: float, baseline: float, size: float) -> tuple[str, float]:
    """Знак и слово `native.` на одной линии. Возвращает разметку и ширину."""
    side = size * 1.1
    word, width = text("native.", x + side * 1.22, baseline, size, 700, theme["ink"], -size * 0.025)
    return mark(theme, x, baseline - side * 0.82, side) + word, side * 1.22 + width


def wordmark(theme: dict) -> str:
    body, width = lockup(theme, 0, 46, 44)
    return svg(int(width + 4), 64, body, "native.")


def panel(theme: dict, x: float, y: float, width: float, height: float) -> str:
    return (
        f'<rect x="{x + 0.5:g}" y="{y + 0.5:g}" width="{width - 1:g}" height="{height - 1:g}" rx="8" '
        f'fill="{theme["paper"]}" stroke="{theme["rule"]}"/>'
    )


def right_text(value: str, right: float, baseline: float, size: float, fill: str) -> str:
    body, width = text(value, 0, baseline, size, 400, fill)
    return f'<g transform="translate({right - width:.2f} 0)">{body}</g>'


def selection(theme: dict, x: float, y: float, width: float, row: float, count: int, hold: float = 2.2) -> str:
    """Выделение с признаком текущего пункта, которое по очереди проходит строки."""
    step = 100 / count
    frames = "".join(
        f"{index * step:.2f}%,{(index + 1) * step - 10 / count:.2f}%{{transform:translateY({index * row:g}px)}}"
        for index in range(count)
    )
    return (
        style(f"@keyframes sel{{{frames}to{{transform:translateY(0)}}}}.sel{{animation:sel {count * hold:g}s {EASE} infinite}}")
        + f'<g class="sel"><rect x="{x:g}" y="{y:g}" width="{width:g}" height="{row - 2:g}" rx="6" fill="{theme["selected"]}"/>'
        f'<rect x="{x:g}" y="{y + (row - 2 - 16) / 2:g}" width="3" height="16" rx="1.5" fill="{theme["action"]}"/></g>'
    )


def row(theme: dict, x: float, y: float, width: float, height: float, icon: str | None, title: str, note: str) -> str:
    parts = []
    left = x + 14
    if icon:
        parts.append(glyph(icon, left, y + (height - 2 - 18) / 2, 18, theme["ink"]))
        left += 30
    label, _ = text(title, left, y + height / 2 + 4, 14, 400, theme["ink"])
    parts.append(label)
    if note:
        parts.append(right_text(note, x + width - 14, y + height / 2 + 4, 13, theme["muted"]))
    return "".join(parts)


def rows_scene(theme: dict, x: float, y: float, width: float, items: list[tuple[str | None, str, str]]) -> str:
    height = 30
    parts = [selection(theme, x + 6, y + 4, width - 12, height, len(items))]
    for index, (icon, title, note) in enumerate(items):
        parts.append(row(theme, x + 6, y + 4 + index * height, width - 12, height, icon, title, note))
    return "".join(parts)


def progress(theme: dict, x: float, y: float, width: float, name: str, fraction: float) -> str:
    # Transform in local coordinates so renderers without transform-box never move the bar.
    return (
        f'<g transform="translate({x:g} {y:g})">'
        f'<rect width="{width:g}" height="3" rx="1.5" fill="{theme["rule"]}"/>'
        f'<rect class="{name}" width="{width:g}" height="3" rx="1.5" fill="{theme["action"]}" '
        f'transform="scale({fraction:g} 1)"/></g>'
    )


def scene_path(theme, x, y, w, h):
    return rows_scene(theme, x, y, w, [("path", "Документы", "Папка"), ("path", "Проекты", "Папка"), ("path", "Загрузки", "Папка")])


def scene_clip(theme, x, y, w, h):
    return rows_scene(theme, x, y, w, [(None, "github.com/native-rs", "Ссылка"), (None, "cargo test --workspace", "Текст"), (None, "Снимок экрана", "Изображение")])


def scene_run(theme, x, y, w, h):
    parts = [f'<rect x="{x + 10}" y="{y + 10}" width="{w - 20}" height="30" rx="6" fill="{theme["panel"]}"/>']
    parts.append(glyph("run", x + 20, y + 16, 18, theme["muted"]))
    css, cursor = "", x + 48
    for index, char in enumerate("path"):
        letter, width = text(char, cursor, y + 30, 14, 400, theme["ink"])
        start = 8 + index * 7
        css += f"@keyframes t{index}{{0%,{start}%{{opacity:0}}{start + 1}%,94%{{opacity:1}}to{{opacity:0}}}}.t{index}{{animation:t{index} 6s linear infinite}}"
        parts.append(f'<g class="t{index}">{letter}</g>')
        cursor += width
    css += "@keyframes hit{0%,40%{opacity:0}46%,94%{opacity:1}to{opacity:0}}.hit{animation:hit 6s linear infinite}"
    parts.append(style(css))
    hit = (
        f'<rect x="{x + 6}" y="{y + 50}" width="{w - 12}" height="32" rx="6" fill="{theme["selected"]}"/>'
        f'<rect x="{x + 6}" y="{y + 58}" width="3" height="16" rx="1.5" fill="{theme["action"]}"/>'
        + row(theme, x + 6, y + 50, w - 12, 34, "path", "Path", "Файловый менеджер")
    )
    parts.append(f'<g class="hit">{hit}</g>')
    return "".join(parts)


def scene_ctrl(theme, x, y, w, h):
    parts = [style(
        "@keyframes on{0%,18%{opacity:0}24%,68%{opacity:1}74%,to{opacity:0}}"
        "@keyframes knob{0%,18%{transform:translateX(0)}24%,68%{transform:translateX(18px)}74%,to{transform:translateX(0)}}"
        f".on{{animation:on 6s {EASE} infinite}}.knob{{animation:knob 6s {EASE} infinite}}.late{{animation-delay:1.2s}}"
    )]
    for index, title in enumerate(["Не беспокоить", "Ночной свет"]):
        top = y + 10 + index * 38
        label, _ = text(title, x + 20, top + 22, 14, 400, theme["ink"])
        late = " late" if index else ""
        tx = x + w - 20 - 38
        parts.append(
            label
            + f'<rect x="{tx}" y="{top + 8}" width="38" height="20" rx="10" fill="{theme["muted"]}"/>'
            f'<rect class="on{late}" x="{tx}" y="{top + 8}" width="38" height="20" rx="10" fill="{theme["action"]}" opacity="0"/>'
            f'<circle class="knob{late}" cx="{tx + 10}" cy="{top + 18}" r="6" fill="{theme["paper"]}"/>'
        )
    return "".join(parts)


def scene_shift(theme, x, y, w, h):
    left, top, width, height = x + 12, y + 12, w - 24, h - 24
    half, third = (width - 6) / 2, (width - 6) / 3
    def window(wx, wy, ww, wh, active=False):
        fill = theme["edge"] if active else theme["panel"]
        return f'<rect x="{wx:g}" y="{wy:g}" width="{ww:g}" height="{wh:g}" rx="6" fill="{fill}" stroke="{theme["edge"]}"/>'
    layouts = [
        window(left, top, half, height, True) + window(left + half + 6, top, half, height),
        window(left, top, third * 2, height, True) + window(left + third * 2 + 6, top, third, height),
        window(left, top, half, height, True) + window(left + half + 6, top, half, (height - 6) / 2)
        + window(left + half + 6, top + (height - 6) / 2 + 6, half, (height - 6) / 2),
    ]
    css = ""
    for index in (1, 2):
        a = index * 33
        css += f"@keyframes l{index}{{0%,{a}%{{opacity:0}}{a + 3}%,{a + 30}%{{opacity:1}}{a + 33}%,to{{opacity:0}}}}.l{index}{{animation:l{index} 7.5s linear infinite}}"
    css += "@keyframes l0{0%,33%{opacity:1}36%,96%{opacity:0}to{opacity:1}}.l0{animation:l0 7.5s linear infinite}"
    parts = [style(css), f'<g class="l0">{layouts[0]}</g>']
    parts += [f'<g class="l{index}" opacity="0">{layouts[index]}</g>' for index in (1, 2)]
    return "".join(parts)


def scene_flow(theme, x, y, w, h):
    parts = [glyph("flow", x + 16, y + 16, 18, theme["ink"])]
    title, _ = text("Проекты", x + 46, y + 30, 14, 400, theme["ink"])
    count, _ = text("1 248 файлов", x + 46, y + 52, 12, 400, theme["muted"])
    parts += [title, count, right_text("D:\\Архив", x + w - 16, y + 30, 13, theme["muted"])]
    parts.append(style("@keyframes fill{0%{transform:scaleX(.04)}78%,to{transform:scaleX(1)}}.fill{animation:fill 7s cubic-bezier(.3,0,.2,1) infinite}"))
    parts.append(progress(theme, x + 16, y + 72, w - 32, "fill", 0.62))
    return "".join(parts)


def scene_srez(theme, x, y, w, h):
    left, top, width, height = x + 28, y + 16, w - 140, h - 32
    handles = "".join(
        f'<rect x="{hx - 3:g}" y="{hy - 3:g}" width="6" height="6" rx="1.5" fill="{theme["action"]}"/>'
        for hx in (0, width) for hy in (0, height)
    )
    return (
        style(
            "@keyframes grab{0%,6%{transform:scale(.25,.3)}46%,88%{transform:scale(1)}to{transform:scale(.25,.3)}}"
            f".grab{{animation:grab 6s {EASE} infinite}}"
        )
        + f'<rect x="{x + 8}" y="{y + 8}" width="{w - 16}" height="{h - 16}" rx="4" fill="{theme["panel"]}"/>'
        f'<g transform="translate({left:g} {top:g})"><g class="grab"><rect width="{width:g}" height="{height:g}" fill="{theme["selected"]}" '
        f'stroke="{theme["action"]}" stroke-width="1.5" vector-effect="non-scaling-stroke"/>'
        f'{handles}</g></g>'
    )


def scene_hub(theme, x, y, w, h):
    css = ""
    parts = []
    for index, (name, title) in enumerate([("path", "Path"), ("clip", "Clip"), ("srez", "Srez")]):
        top = y + 4 + index * 30
        a = 6 + index * 22
        css += f"@keyframes u{index}{{0%,{a}%{{transform:scaleX(0)}}{a + 26}%,to{{transform:scaleX(1)}}}}.u{index}{{animation:u{index} 8s cubic-bezier(.3,0,.2,1) infinite}}"
        parts.append(row(theme, x + 6, top, w - 12, 30, name, title, ""))
        parts.append(progress(theme, x + w - 20 - 120, top + 13, 120, f"u{index}", 1))
    return style(css) + "".join(parts)


def scene_design(theme, x, y, w, h):
    names = ["canvas", "paper", "selected", "edge", "action"]
    size, gap = 56, 16
    left = x + (w - len(names) * size - (len(names) - 1) * gap) / 2
    step = 100 / len(names)
    frames = "".join(
        f"{index * step:.2f}%,{(index + 1) * step - 2:.2f}%{{transform:translateX({index * (size + gap)}px)}}"
        for index in range(len(names))
    )
    parts = [style(f"@keyframes pick{{{frames}to{{transform:translateX(0)}}}}.pick{{animation:pick 9s {EASE} infinite}}")]
    for index, name in enumerate(names):
        parts.append(
            f'<rect x="{left + index * (size + gap) + 0.5:g}" y="{y + 18.5}" width="{size - 1}" height="43" rx="6" '
            f'fill="{theme[name]}" stroke="{theme["edge"]}"/>'
        )
    parts.append(f'<rect class="pick" x="{left + size / 2 - 8:g}" y="{y + 72}" width="16" height="3" rx="1.5" fill="{theme["action"]}"/>')
    return "".join(parts)


def scene_sdk(theme, x, y, w, h):
    return rows_scene(theme, x, y, w, [(None, "native-ui", "Интерфейс"), (None, "native-contracts", "Протокол"), (None, "native-fs", "Файлы")])


def scene_bridge(theme, x, y, w, h):
    box_w, box_h, top = 112, 36, y + (h - 36) / 2
    def box(bx, title):
        label, width = text(title, 0, top + 23, 14, 400, theme["ink"])
        return (
            f'<rect x="{bx:g}" y="{top:g}" width="{box_w}" height="{box_h}" rx="6" fill="{theme["panel"]}"/>'
            f'<g transform="translate({bx + (box_w - width) / 2:.2f} 0)">{label}</g>'
        )
    start, end = x + 20 + box_w + 12, x + w - 20 - box_w - 12
    return (
        style(
            f"@keyframes frame{{0%,8%{{transform:translateX(0)}}42%,58%{{transform:translateX({end - start:g}px)}}92%,to{{transform:translateX(0)}}}}"
            f".frame{{animation:frame 5s {EASE} infinite}}"
        )
        + box(x + 20, "Clip") + box(x + w - 20 - box_w, "Path")
        + f'<rect x="{start:g}" y="{y + h / 2 - 0.5:g}" width="{end - start:g}" height="1" fill="{theme["edge"]}"/>'
        f'<rect class="frame" x="{start - 5:g}" y="{y + h / 2 - 3:g}" width="10" height="6" rx="3" fill="{theme["action"]}"/>'
    )


def scene_benchmarks(theme, x, y, w, h):
    css, parts = "", []
    for index, (title, share) in enumerate([("Запуск", 0.42), ("Первое действие", 0.7), ("Память в покое", 0.55)]):
        top = y + 4 + index * 30
        label, _ = text(title, x + 20, top + 19, 14, 400, theme["ink"])
        css += f"@keyframes b{index}{{0%,6%{{transform:scaleX(0)}}{40 + index * 8}%,to{{transform:scaleX({share})}}}}.b{index}{{animation:b{index} 7s cubic-bezier(.3,0,.2,1) infinite}}"
        parts.append(label + progress(theme, x + 160, top + 13, w - 180, f"b{index}", share))
    return style(css) + "".join(parts)


def scene_website(theme, x, y, w, h):
    return rows_scene(theme, x, y, w, [("path", "Path", "Файловый менеджер"), ("clip", "Clip", "История буфера обмена"), ("srez", "Srez", "Снимки экрана")])


SCENES = {
    "path": scene_path, "clip": scene_clip, "run": scene_run, "ctrl": scene_ctrl, "shift": scene_shift,
    "flow": scene_flow, "srez": scene_srez, "hub": scene_hub, "design": scene_design, "sdk": scene_sdk,
    "bridge": scene_bridge, "benchmarks": scene_benchmarks, "website": scene_website,
}


def org_banner(theme: dict) -> str:
    width, height = 1280, 400
    parts = [f'<rect width="{width}" height="{height}" rx="8" fill="{theme["canvas"]}"/>']
    brand, _ = lockup(theme, 72, 168, 60)
    parts.append(brand)
    for index, line in enumerate(["Утилиты для Windows 11 на Rust.", "Одна визуальная система, общий системный слой."]):
        tagline, _ = text(line, 72, 228 + index * 30, 20, 400, theme["muted"])
        parts.append(tagline)
    panel_x, panel_w, step = 760, 448, 34
    panel_y = (height - 16 - len(COMPONENTS) * step) // 2
    parts.append(panel(theme, panel_x, panel_y, panel_w, 16 + len(COMPONENTS) * step))
    parts.append(selection(theme, panel_x + 8, panel_y + 9, panel_w - 16, step, len(COMPONENTS)))
    for index, (name, title, note) in enumerate(COMPONENTS):
        if name == "pack":
            note = "Архиватор ZIP"
        parts.append(row(theme, panel_x + 8, panel_y + 9 + index * step, panel_w - 16, step, name, title, note))
    return svg(width, height, "".join(parts), "native. — утилиты для Windows 11 на Rust")


def repo_banner(theme: dict, name: str, title: str, note: str) -> str:
    width, height = 1280, 200
    parts = [f'<rect width="{width}" height="{height}" rx="8" fill="{theme["canvas"]}"/>']
    brand, brand_width = lockup(theme, 72, 96, 40)
    slash, slash_width = text("/", 72 + brand_width + 14, 96, 40, 400, theme["disabled_text"])
    repo, _ = text(title.lower(), 72 + brand_width + 14 + slash_width + 12, 96, 40, 400, theme["muted"], -0.6)
    line, _ = text(note, 72, 146, 18, 400, theme["muted"])
    parts += [brand, slash, repo, line]
    panel_x, panel_y, panel_w, panel_h = 800, 51, 408, 98
    if name == "pack":
        template = (BRAND / "scenes/pack.svg.in").read_text(encoding="utf-8").strip()
        parts.append(Template(template).substitute(theme))
    else:
        parts.append(panel(theme, panel_x, panel_y, panel_w, panel_h))
        parts.append(SCENES[name](theme, panel_x, panel_y, panel_w, panel_h))
    return svg(width, height, "".join(parts), f"native. / {title.lower()}")


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    count = 0
    for mode in ("light", "dark"):
        theme = TOKENS[mode]
        write(BRAND / "logo" / f"mark-{mode}.svg", mark_icon(theme))
        write(BRAND / "logo" / f"wordmark-{mode}.svg", wordmark(theme))
        write(BRAND / "logo" / f"avatar-{mode}.svg", avatar(theme))
        write(BRAND / "banners" / f"org-{mode}.svg", org_banner(theme))
        count += 4
        for name, title, _ in COMPONENTS + PLATFORM:
            write(BRAND / "icons" / f"{name}-{mode}.svg", component_icon(name, title, theme))
            count += 1
        for name, title, note in COMPONENTS + PLATFORM:
            banner = repo_banner(theme, name, title, note)
            write(BRAND / "banners" / f"{name}-{mode}.svg", banner)
            if name == "pack":
                still = re.sub(r"<style>.*?</style>", "", banner, flags=re.S)
                write(BRAND / "banners" / f"{name}-{mode}-still.svg", still)
                count += 1
            count += 1
    print(f"Собрано файлов: {count}")


if __name__ == "__main__":
    main()
