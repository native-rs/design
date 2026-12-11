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
