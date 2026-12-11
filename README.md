<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/banners/design-dark.svg">
  <img src="brand/banners/design-light.svg" alt="native. / design" width="100%">
</picture>

Визуальная система native.: токены, правила интерфейса и айдентика. Отсюда берут цвета, размеры и знаки все компоненты, SDK и сайт.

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
pip install fonttools
python3 tokens/export_css.py
python3 brand/generate_assets.py
```

После изменения токенов поднимите `revision`, скопируйте `tokens/native-ui.v2.json` в `native-rs/sdk/crates/native-ui/tokens/` и запишите commit в `SOURCE` рядом. Баннеры и значки из `brand/` копируются в `media/` репозиториев, которые их показывают. Баннер анимирован внутри самого SVG, поэтому в README он подключается обычным `<picture>` с двумя темами.

Сторонние материалы и их лицензии перечислены в [`brand/NOTICE.md`](brand/NOTICE.md).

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
| Path | <img src="brand/icons/path-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/path-dark.svg" width="32" height="32" alt=""> |
| Run | <img src="brand/icons/run-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/run-dark.svg" width="32" height="32" alt=""> |
| SDK | <img src="brand/icons/sdk-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/sdk-dark.svg" width="32" height="32" alt=""> |
| Shift | <img src="brand/icons/shift-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/shift-dark.svg" width="32" height="32" alt=""> |
| Срез | <img src="brand/icons/srez-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/srez-dark.svg" width="32" height="32" alt=""> |
| Website | <img src="brand/icons/website-light.svg" width="32" height="32" alt=""> | <img src="brand/icons/website-dark.svg" width="32" height="32" alt=""> |
