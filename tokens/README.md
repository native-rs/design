# Токены интерфейсов native.

Единый источник правды для всех компонентов **native.** (GPUI) и сайта — **`native-ui.v2.json`** (`schema_version: 2`, `revision: 2.1.0`). Предыдущая бежевая схема `v1` удалена при переходе на единый стиль **Clean Native Windows 11**.

## Что задает `native-ui.v2.json`

- **Две равноправные темы (`light` и `dark`)**: мягкие полупрозрачные поверхности Windows 11 Mica Alt (`#E8E9EC`/`#F6F6F8`/`#FCFCFD` и `#1A1A1E`/`#242428`/`#2C2C32`), спокойный сланцево-лавандовый акцент (`#634E84` / `#B6A0D6`) без синего и без резких черных плашек, WCAG AA >= 4.5:1 на всех состояниях кнопок.
- **Поверхности Windows (`backdrop`)**: параметры подложки `mica_alt` и прозрачности для окон и всплывающих панелей.
- **Метрики (`metrics`)**: отступы 4/8/12/16/24 DIP, высоты контролов (28/32/34/40/42 DIP), радиусы (6/10/12px) и 1px hairlines.
- **Типографика (`type`)**: `Segoe UI Variable` (фоллбек `Inter, Segoe UI, sans-serif`) с весами 400/500/600/700.
- **Движение (`motion`)**: короткие переходы (90/130/160 мс), обнуляемые при `prefers-reduced-motion`.

## Экспорт в CSS и Rust

- Для `native-rs/website`: `python3 tokens/export_css.py` генерирует `tokens/native-ui.v2.css`.
- Для `native-rs/sdk`: `native-ui` компилирует `native-ui.v2.json` через `build.rs` в `Theme::LIGHT`, `Theme::DARK` и `Theme::BACKDROP` с GPUI-слоем.
