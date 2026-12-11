# native. Design System

Единая визуальная система экосистемы **native.** в стиле **Clean Native под Windows 11**: слои Mica / Mica Alt, чистые нейтральные светлые и темные поверхности без синего, контрастный графитовый акцент, типографика `Segoe UI Variable` (с фоллбеком на `Inter`), строгая геометрия и единая система иконок.

## Структура репозитория

| Папка / файл | Назначение |
| --- | --- |
| `INTERFACE.md` | Спецификация стиля Clean Native Windows 11: поверхности, контраст, типографика, окна и анимации |
| `tokens/native-ui.v2.json` | Единый источник правды по токенам (`light`, `dark`, `backdrop`, `icons`, `metrics`, `type`, `motion`) |
| `tokens/export_css.py` | Генератор `tokens/native-ui.v2.css` (CSS-переменные + `prefers-color-scheme` + `prefers-reduced-motion`) |
| `brand/generate_assets.py` | Воспроизводимый генератор логотипов, SVG-иконок всех компонентов и light/dark баннеров |
| `brand/icons/` | Единые SVG-иконки (`light` и `dark`) для всех компонентов `native.` |
| `brand/banners/` | Light/Dark баннеры организации в стиле Windows 11 Mica |

## Обновление ассетов и токенов

```bash
python3 tokens/export_css.py
python3 brand/generate_assets.py
```

После обновления `tokens/native-ui.v2.json` синхронизируйте файл и SHA коммита в `native-rs/sdk/crates/native-ui/tokens/`.
