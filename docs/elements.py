#!/usr/bin/env python3
"""Build docs/elements.html: every shared element of native. in both themes, from the tokens."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tokens"))
import export_css  # noqa: E402

export_css.main()
CSS = export_css.OUT.read_text(encoding="utf-8")

STYLE = """
* { box-sizing: border-box; margin: 0; }
body { font: 400 var(--native-body-size)/1.35 var(--native-font-family); background: #8a8a8a; padding: 24px; }
.themes { display: grid; grid-template-columns: repeat(auto-fit, minmax(760px, 1fr)); gap: 24px; }
.theme { color: var(--native-ink); display: grid; gap: 24px; align-content: start; }
[data-theme] { --wash: rgb(0 0 0 / var(--native-wash-light-hover-opacity)); }
[data-theme=dark] { --wash: rgb(255 255 255 / var(--native-wash-dark-hover-opacity)); }
h2 { font-size: var(--native-secondary-size); font-weight: 600; color: #fff; margin-bottom: -16px; }
.window { background: var(--native-canvas); border-radius: var(--native-window-radius); overflow: hidden; border: 1px solid var(--native-rule); }
.title { height: var(--native-toolbar-height); display: flex; align-items: center; gap: var(--native-gap-sm); padding-left: var(--native-gap-md); font-weight: 600; }
.title .caption { margin-left: auto; display: flex; }
.title .caption span { width: 46px; height: var(--native-toolbar-height); display: grid; place-items: center; font-size: 10px; color: var(--native-muted); }
.title .caption span:hover { background: var(--wash); }
.band { display: flex; align-items: center; gap: var(--native-gap-xs); padding: 0 var(--native-gap-sm); }
.band.commands { border-bottom: 1px solid var(--native-rule); margin: calc(-1 * var(--native-gap-sm)) calc(-1 * var(--native-gap-sm)) var(--native-gap-xs); }
.band .rule { width: 1px; height: 20px; background: var(--native-rule); margin: 0 var(--native-gap-xs); }
.band .end { margin-left: auto; }
.band.address { height: var(--native-address-height); }
.band.commands { height: var(--native-command-bar-height); }
.body { display: flex; }
.body > .paper { border-top: 1px solid var(--native-rule); border-left: 1px solid var(--native-rule); display: flex; flex-direction: column; }
.settings .body { border-top: 1px solid var(--native-rule); }
.settings .body > .paper { border-top: 0; display: block; }
.caption-row { height: var(--native-compact-height); display: flex; align-items: center; justify-content: space-between; padding: 0 var(--native-gap-sm); margin-top: var(--native-gap-sm); color: var(--native-muted); font-size: var(--native-secondary-size); }
.group-head { height: var(--native-compact-height); display: flex; align-items: center; gap: var(--native-gap-sm); padding: 0 var(--native-gap-sm); color: var(--native-muted); font-size: var(--native-secondary-size); }
.group-head::after { content: ""; flex: 1; height: 1px; background: var(--native-rule); }
.cols { height: var(--native-compact-height); display: flex; align-items: center; padding: 0 var(--native-gap-md) 0 44px; color: var(--native-muted); font-size: var(--native-secondary-size); border-bottom: 1px solid var(--native-rule); margin: 0 calc(-1 * var(--native-gap-sm)) var(--native-gap-xs); }
.cols span:last-child { margin-left: auto; }
.side .spacer { flex: 1; min-height: var(--native-gap-lg); }
.side { display: flex !important; flex-direction: column; }
.paper .status { margin: auto calc(-1 * var(--native-gap-sm)) calc(-1 * var(--native-gap-sm)); }
.side { width: var(--native-sidebar-width); padding: var(--native-gap-sm); display: grid; gap: var(--native-nav-item-gap); align-content: start; }
.nav { position: relative; height: var(--native-nav-item-height); display: flex; align-items: center; gap: var(--native-gap-md); padding: 0 var(--native-gap-md); border-radius: var(--native-control-radius); }
.nav:hover, .row:hover, .item:hover, .tool:hover { background: var(--wash); }
.nav.on, .row.on { background: var(--native-selected); }
.row.on.joined-below { border-bottom-left-radius: 0; border-bottom-right-radius: 0; }
.row.on.joined-above { border-top-left-radius: 0; border-top-right-radius: 0; }
.glyph { width: var(--native-icon-size); height: var(--native-icon-size); border: 1.5px solid var(--native-muted); border-radius: 3px; flex: none; }
.on > .glyph { border-color: var(--native-action); }
.paper { flex: 1; background: var(--native-paper); padding: var(--native-gap-sm); min-width: 0; }
.row { position: relative; height: var(--native-row-height); display: flex; align-items: center; gap: var(--native-gap-md); padding: 0 var(--native-gap-md); border-radius: var(--native-control-radius); }
.row .meta { margin-left: auto; color: var(--native-muted); font-size: var(--native-secondary-size); }
.status { height: var(--native-compact-height); display: flex; align-items: center; padding: 0 var(--native-gap-md); color: var(--native-muted); font-size: var(--native-secondary-size); border-top: 1px solid var(--native-rule); }
.tab { height: var(--native-tab-height); min-width: var(--native-tab-min-width); max-width: var(--native-tab-max-width); padding: 0 var(--native-gap-md); display: flex; align-items: center; border-radius: var(--native-control-radius) var(--native-control-radius) 0 0; align-self: end; font-weight: 400; }
.tab.on { background: var(--native-paper); }
.btn { height: var(--native-button-height); padding: 0 var(--native-gap-lg); display: inline-flex; align-items: center; gap: var(--native-gap-sm); border-radius: var(--native-control-radius); border: 1px solid transparent; font: inherit; color: inherit; }
.btn.primary { background: var(--native-action); color: var(--native-action-text); }
.btn.primary:hover { background: var(--native-action-hover); }
.btn.quiet { background: var(--wash); border-color: var(--native-edge); }
.btn.quiet:not(.off):hover { background: var(--native-pressed); }
.btn.off { color: var(--native-muted); opacity: var(--native-wash-disabled-opacity); }
.tool { height: var(--native-button-height); padding: 0 var(--native-gap-sm); display: inline-flex; align-items: center; gap: var(--native-gap-sm); border-radius: var(--native-control-radius); }
.tool.on { background: var(--native-selected); }
.address .field { background: var(--native-paper); border-color: transparent; color: var(--native-ink); }
.field b { font-weight: 600; }
.field { height: var(--native-button-height); flex: 1; display: flex; align-items: center; gap: var(--native-gap-sm); padding: 0 var(--native-gap-sm); border-radius: var(--native-control-radius); background: var(--wash); border: 1px solid var(--native-edge); color: var(--native-muted); }
.field.focus { border-color: var(--native-focus); color: var(--native-ink); }
.field .glyph { width: var(--native-field-icon-size); height: var(--native-field-icon-size); border-radius: 50%; }
.menu { width: 280px; background: var(--native-raised); border: 1px solid var(--native-rule); border-radius: var(--native-popup-radius); padding: var(--native-gap-xs); }
.item { height: var(--native-menu-row-height); display: flex; align-items: center; gap: var(--native-gap-md); padding: 0 var(--native-gap-sm); border-radius: var(--native-menu-item-radius); }
.item kbd { margin-left: auto; font: inherit; font-size: var(--native-secondary-size); color: var(--native-muted); }
.item.hot { background: var(--wash); }
.sep { height: 1px; background: var(--native-rule); margin: var(--native-gap-xs) 0; }
.switch { display: inline-flex; align-items: center; gap: var(--native-gap-md); color: var(--native-muted); }
.switch i { width: var(--native-switch-width); height: var(--native-switch-height); padding: 0 var(--native-switch-inset); display: flex; align-items: center; border: 1px solid var(--native-muted); border-radius: 999px; }
.switch i::after { content: ""; width: var(--native-switch-thumb); height: var(--native-switch-thumb); border-radius: 50%; background: var(--native-muted); }
.switch.on i { background: var(--native-selected); justify-content: flex-end; }
.slider { position: relative; width: var(--native-slider-width); height: var(--native-slider-height); }
.slider::before { content: ""; position: absolute; left: 9px; right: 9px; top: 10px; height: var(--native-slider-track); border-radius: 999px; background: linear-gradient(to right, var(--native-action) 60%, var(--native-pressed) 60%); }
.slider::after { content: ""; position: absolute; top: 3px; left: calc(60% - 9px); width: var(--native-slider-thumb); height: var(--native-slider-thumb); border-radius: 50%; background: var(--native-paper); border: 1px solid var(--native-edge); }
.meter { height: var(--native-progress-height); width: 160px; border-radius: 999px; background: linear-gradient(to right, var(--native-action) 42%, var(--native-pressed) 42%); }
.settings .side { width: var(--native-settings-nav-width); padding: var(--native-gap-lg) var(--native-gap-md); }
.settings .nav.on { font-weight: 600; }
.settings .side b { font-size: var(--native-heading-size); font-weight: 600; padding: 0 var(--native-gap-sm) var(--native-gap-md); }
.settings .side .field { margin-bottom: var(--native-gap-sm); flex: none; }
.settings .paper { padding: var(--native-gap-lg) var(--native-gap-xl); }
.settings h3 { font-size: var(--native-heading-size); font-weight: 600; }
.group { padding: var(--native-settings-section-gap) 0 var(--native-gap-xs); font-weight: 600; }
.setting { min-height: var(--native-settings-row-min-height); display: flex; align-items: center; gap: var(--native-gap-lg); padding: 10px var(--native-settings-row-padding); border-bottom: 1px solid var(--native-rule); }
.setting p { color: var(--native-muted); font-size: var(--native-secondary-size); }
.setting > :last-child { margin-left: auto; }
.loose { display: flex; flex-wrap: wrap; gap: var(--native-gap-lg); align-items: flex-start; padding: var(--native-gap-lg); background: var(--native-paper); border-radius: var(--native-window-radius); }
"""


def window() -> str:
    def row(name: str, size: str, state: str = "") -> str:
        return f'<div class="row {state}"><i class="glyph"></i>{name}<span class="meta">{size}</span></div>'

    def nav(name: str, state: str = "") -> str:
        return f'<div class="nav {state}"><i class="glyph"></i>{name}</div>'

    tool = '<span class="tool"><i class="glyph"></i></span>'
    return f"""<div class="window">
<div class="title">Path<div class="tab" style="margin-left:24px">Документы</div><div class="tab on">Загрузки</div><div class="caption"><span>—</span><span>☐</span><span>✕</span></div></div>
<div class="band address">{tool}{tool}{tool}<div class="field"><i class="glyph"></i>C: › Пользователи › <b>Загрузки</b></div>{tool}</div>
<div class="body"><div class="side">{nav("Главная")}<div class="caption-row">Закреплённые<span>⌄</span></div>{nav("Рабочий стол")}{nav("Загрузки", "on")}{nav("Документы")}<div class="caption-row">Устройства<span>⌄</span></div>{nav("Локальный диск (C:)")}<div class="spacer"></div>{nav("Корзина")}{nav("Настройки")}</div>
<div class="paper"><div class="band commands"><span class="tool"><i class="glyph"></i>Создать</span><i class="rule"></i>{tool}{tool}{tool}<i class="rule"></i><span class="tool"><i class="glyph"></i>Сортировка</span><span class="tool on"><i class="glyph"></i>Вид</span><span class="tool end">{'<i class="glyph"></i>'}</span></div>
<div class="cols"><span>Имя</span><span>Размер</span></div>
<div class="group-head">Сегодня 2</div>{row("Архив.7z", "310 МБ")}{row("Hub-Preview-Setup.exe", "17,8 МБ")}
<div class="group-head">Вчера 5</div>{row("Снимок 1.png", "6,59 МБ")}{row("Снимок 2.png", "9,85 МБ", "on joined-below")}{row("Снимок 3.webp", "1,32 МБ", "on joined-above joined-below")}{row("Снимок 4.png", "7,99 МБ", "on joined-above")}{row("Заметки.txt", "2 КБ")}
<div class="status">7 элементов · Выбрано 3 элемента · 19,1 МБ</div></div></div></div>"""


def controls() -> str:
    return """<div class="loose">
<button class="btn primary">Установить</button><button class="btn quiet">Отмена</button><button class="btn quiet off" disabled>Недоступно</button>
<span class="switch on">Вкл.<i></i></span><span class="switch">Выкл.<i></i></span><div class="slider"></div><div class="meter"></div>
<div class="menu"><div class="item"><i class="glyph"></i>Открыть<kbd>Enter</kbd></div><div class="item hot"><i class="glyph"></i>Копировать<kbd>Ctrl+C</kbd></div><div class="item"><i class="glyph"></i>Отправить<kbd>›</kbd></div><div class="sep"></div><div class="item"><i class="glyph"></i>Свойства<kbd>Alt+Enter</kbd></div></div>
</div>"""


def settings() -> str:
    nav = [("Общие", "on"), ("Вид", ""), ("Сочетания клавиш", ""), ("О программе", "")]
    return f"""<div class="window settings">
<div class="title">Срез<div class="caption"><span>—</span><span>☐</span><span>✕</span></div></div>
<div class="body"><div class="side"><b>Настройки</b><div class="field"><i class="glyph"></i>Поиск в настройках</div>{"".join(f'<div class="nav {c}"><i class="glyph"></i>{n}</div>' for n, c in nav)}</div>
<div class="paper"><h3>Общие</h3><div class="group">Запуск</div>
<div class="setting"><i class="glyph"></i><div>Запускать при входе в Windows<p>Срез ждёт сочетание клавиш в фоне</p></div><span class="switch on">Вкл.<i></i></span></div>
<div class="setting"><i class="glyph"></i><div>Папка для снимков<p>C:\\Users\\Sava\\Pictures\\Срез</p></div><button class="btn quiet">Изменить</button></div>
<div class="group">Снимок</div>
<div class="setting"><i class="glyph"></i><div>Толщина линии</div><div class="slider"></div></div>
<div class="setting"><i class="glyph"></i><div>Копировать в буфер после снимка</div><span class="switch">Выкл.<i></i></span></div>
</div></div></div>"""


def main() -> None:
    def theme(name: str, title: str) -> str:
        return f'<div class="theme" data-theme="{name}"><h2>{title}: окно</h2>{window()}<h2>{title}: элементы</h2>{controls()}<h2>{title}: окно настроек</h2>{settings()}</div>'

    html = f'<!doctype html><html lang="ru"><meta charset="utf-8"><title>Элементы native.</title><style>{CSS}{STYLE}</style><body><div class="themes">{theme("light", "Светлая")}{theme("dark", "Тёмная")}</div></body></html>\n'
    out = ROOT / "docs" / "elements.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
