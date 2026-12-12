<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/banners/design-dark.svg">
  <img src="brand/banners/design-light.svg" alt="native. / design" width="100%">
</picture>

Визуальная система native.: токены, правила интерфейса и айдентика. Здесь собраны правила для окон, установщиков и страниц проектов.

## Что где лежит

| Путь | Назначение |
| --- | --- |
| [`INTERFACE.md`](INTERFACE.md) | Правила интерфейса: поверхности, состояния, размеры, значки, айдентика |
| [`tokens/native-ui.v2.json`](tokens/native-ui.v2.json) | Источник правды: темы `light` и `dark`, `backdrop`, `metrics`, `type`, `motion` |
| [`tokens/CONTROLS.md`](tokens/CONTROLS.md) | Общие контролы и их поведение |
| [`tokens/export_css.py`](tokens/export_css.py) | Собирает `tokens/native-ui.v2.css` для сайта |
| [`brand/generate_assets.py`](brand/generate_assets.py) | Собирает знак, значки компонентов и баннеры |
| [`brand/logo`](brand/logo), [`brand/icons`](brand/icons), [`brand/banners`](brand/banners) | Готовые SVG в светлой и тёмной теме |
| [`github-about.md`](github-about.md) | Описания и темы репозиториев организации |

## Как обновлять

```bash
python3 -m pip install fonttools==4.61.1
python3 tokens/export_css.py
python3 brand/generate_assets.py
python3 verify.py
```

После изменения токенов поднимите `revision`, скопируйте `tokens/native-ui.v2.json` в `native-rs/sdk/crates/native-ui/tokens/` и запишите commit в `SOURCE` рядом. Баннеры и значки из `brand/` копируются в `media/` репозиториев, которые их показывают. Баннер анимирован внутри самого SVG, поэтому в README он подключается обычным `<picture>` с двумя темами.

Сторонние материалы и их лицензии перечислены в [`brand/NOTICE.md`](brand/NOTICE.md).

## Что проверяется

`python3 verify.py` заново собирает графику и CSS во временной папке, сверяет содержимое, контраст обеих тем, статические версии Pack и настройки уменьшенного движения. Команда не меняет рабочие файлы.

В CI Chrome открывает все баннеры в двух режимах движения. Проверка останавливает анимации в 21 точке, контролирует границы движущихся элементов и сохраняет статические кадры. Также проверяются вложенные темы CSS. Для локального запуска с установленным Chrome нужны `python3 -m pip install playwright==1.56.0` и `python3 check_browser.py`.

| Потребитель | Как получает изменения |
| --- | --- |
| SDK | Копия JSON вместе с указанием исходной ревизии |
| Pack и Path | Снимки SDK внутри проекта. Обновляются отдельно после проверки SDK |
| Срез и его Setup | Скрипт `scripts/sync-palette.py` в Срезе читает светлую тему и собирает палитру для `srez-ui` |
| Сайт | Готовый CSS для будущего интерфейса |
| GitHub | Для Pack используются `media/pack-icon-*.svg` и четыре варианта баннера. В профиле организации знаки лежат в `profile/media` |

## Знаки компонентов

| Компонент | Светлый | Тёмный |
| --- | :---: | :---: |
| Benchmarks | <img src="brand/icons/benchmarks-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/benchmarks-dark.svg" width="32" height="32" alt=""> |
| Bridge | <img src="brand/icons/bridge-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/bridge-dark.svg" width="32" height="32" alt=""> |
| Clip | <img src="brand/icons/clip-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/clip-dark.svg" width="32" height="32" alt=""> |
| Ctrl | <img src="brand/icons/ctrl-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/ctrl-dark.svg" width="32" height="32" alt=""> |
| Design | <img src="brand/icons/design-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/design-dark.svg" width="32" height="32" alt=""> |
| Flow | <img src="brand/icons/flow-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/flow-dark.svg" width="32" height="32" alt=""> |
| Hub | <img src="brand/icons/hub-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/hub-dark.svg" width="32" height="32" alt=""> |
| Pack | <img src="brand/icons/pack-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/pack-dark.svg" width="32" height="32" alt=""> |
| Path | <img src="brand/icons/path-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/path-dark.svg" width="32" height="32" alt=""> |
| Run | <img src="brand/icons/run-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/run-dark.svg" width="32" height="32" alt=""> |
| SDK | <img src="brand/icons/sdk-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/sdk-dark.svg" width="32" height="32" alt=""> |
| Shift | <img src="brand/icons/shift-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/shift-dark.svg" width="32" height="32" alt=""> |
| Срез | <img src="brand/icons/srez-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/srez-dark.svg" width="32" height="32" alt=""> |
| Website | <img src="brand/icons/website-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/website-dark.svg" width="32" height="32" alt=""> |
