# Обложки native.

`objects.py` содержит утверждённые формы знаков. `studio.py` рисует объёмные модели, `covers.py` собирает обложки README и статичные версии для режима с уменьшенным движением.

Для рендера в Linux нужен EGL и пакеты Python Pillow, NumPy, Shapely, mapbox-earcut и ModernGL. Передайте начертания Manrope Regular и Bold.

```bash
python render/covers.py --out covers --bold /path/to/Manrope-Bold.ttf --regular /path/to/Manrope-Regular.ttf
```

Можно передать имена компонентов в конце команды. Флаг `--still` создаёт только статичный PNG.
