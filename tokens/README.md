# Токены интерфейсов native.

Единый источник правды для всех компонентов **native.** (GPUI) и сайта — **`native-ui.v2.json`** (`schema_version: 2`, `revision: 2.3.0`). Предыдущая бежевая схема `v1` удалена при переходе на единый плоский стиль **Windows 11 Fluent**.

## Что задает `native-ui.v2.json`

- **Две равноправные темы (`light` и `dark`)**: чистые плоские поверхности Windows 11 Fluent (`#F3F3F3`/`#FFFFFF` и `#202020`/`#1C1C1C`), нейтральный графитовый акцент (`#2E2E30` / `#DCDCDC`) без синего и без фиолетового, WCAG AA >= 4.5:1 на всех состояниях кнопок.
- **Поверхности Windows (`backdrop`)**: параметры подложки `mica_alt` и прозрачности для окон и всплывающих панелей.
- **Метрики (`metrics`)**: отступы 4/8/12/16/24 DIP, высоты контролов (28/30/32/40 DIP), радиусы (6/8px) и 1px hairlines.
- **Типографика (`type`)**: `Segoe UI Variable` (фоллбек `Segoe UI, Inter, sans-serif`) с весами 400/500/600/700.
- **Движение (`motion`)**: короткие переходы (90/130/160 мс), обнуляемые при `prefers-reduced-motion`.

## Экспорт в CSS и Rust

- Для `native-rs/website`: `python3 tokens/export_css.py` генерирует `tokens/native-ui.v2.css`.
- Для `native-rs/sdk`: `native-ui` компилирует `native-ui.v2.json` через `build.rs` в `Theme::LIGHT`, `Theme::DARK` и `Theme::BACKDROP` с GPUI-слоем.
