<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/banners/design-dark.svg">
  <img src="brand/banners/design-light.svg" alt="native. / design" width="100%">
</picture>

Визуальная система native.: токены, правила интерфейса и айдентика. Здесь собраны правила для окон, установщиков и страниц проектов.

**[Как выглядят компоненты: макет, выпущенное окно, расхождения](docs/released-ui.md)**

[Правила окон Windows](docs/desktop.md) · [Интерактивный стенд Среза, Flow и Clip](docs/desktop.html) · [Исторический аудит от 12 декабря](docs/audit-2026-12-12.md)

## Что где лежит

| Путь | Назначение |
| --- | --- |
| [`INTERFACE.md`](INTERFACE.md) | Правила интерфейса: поверхности, состояния, размеры, значки, айдентика |
| [`tokens/native-ui.v2.json`](tokens/native-ui.v2.json) | Источник правды: темы `light` и `dark`, `accents`, `apps`, `density`, `backdrop`, `metrics`, `type`, `motion`; `release` — версия Design |
| [`tokens/CONTROLS.md`](tokens/CONTROLS.md) | Каталог общих элементов: устройство, клавиатура, масштаб, узкое окно, профиль оформления |
| [`icons/actions`](icons/actions) | Значки действий для панелей и меню: Fluent UI System Icons, тот же набор, что в Path |
| [`icons/files`](icons/files) | Цветные знаки типа файла для списков, где Windows значок дать не может: содержимое архива, запись буфера обмена |
| [`docs/elements.html`](docs/elements.html) | Живой образец элементов в обеих темах, собирается `python3 docs/elements.py` |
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
| SDK | Копии `native-ui.v2.json` и `desktop.v1.json`. Из них собираются константы Rust |
| Flow и Clip | Те же два JSON в `vendor/native-ui/tokens`. Для проверки запусти `python3 check_consumers.py --only sdk flow clip` |
| Pack и Path | Снимки SDK внутри проекта. Обновляются отдельно после проверки SDK |
| Срез и его Setup | Скрипт `scripts/sync-palette.py` в Срезе читает обе темы и размеры панелей из `desktop.v1.json`, затем обновляет `srez-ui` |
| Сайт | Сгенерированный CSS и SVG для каталога и загрузок |
| GitHub | Для Pack используются `media/pack-icon-*.svg` и четыре варианта баннера. В профиле организации знаки лежат в `profile/media` |

### Как проверить копии в остальных репозиториях

Разместите рабочие копии рядом с `design`, сохранив имена репозиториев, включая `.github`. Скрипт читает только локальные файлы. Сравнение побайтовое, поэтому используйте одинаковые окончания строк. Можно выбрать отдельные проекты.

```bash
python3 check_consumers.py
python3 check_consumers.py --only website sdk pack
python3 ../srez/scripts/sync-palette.py tokens/native-ui.v2.json --check
```

Первая команда проверяет баннеры и знаки, JSON в SDK и локальных копиях native-ui, а также CSS сайта. Для значка Flow в оболочке Windows проверяем исходный вектор с обводкой, для README — значок на подложке. Третья команда сверяет палитры и размеры Среза. Автоматическая сборка этого репозитория проверяет исходники и рендеры внутри `design`. Для сравнения с соседними проектами нужны их рабочие копии: скрипт не загружает файлы с GitHub.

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
