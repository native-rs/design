"""Render the documentation covers from the approved studio models."""
import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from studio import draw_object, model, shadow

COVERS = {
    "native": ("native.", "Утилиты для Windows"),
    "srez": ("Срез", "Снимки, разметка и запись экрана"),
    "clip": ("Clip", "История буфера обмена"),
    "path": ("Path", "Файловый менеджер"),
    "flow": ("Flow", "Перенос и копирование файлов"),
    "shift": ("Shift", "Управление окнами"),
    "ctrl": ("Ctrl", "Панель быстрых настроек"),
    "run": ("Run", "Запуск приложений и команд"),
    "hub": ("Hub", "Каталог приложений native."),
    "bridge": ("Bridge", "Интеграция с Windows"),
    "sdk": ("SDK", "Общие библиотеки для утилит"),
    "design": ("Design", "Айдентика и интерфейсы native."),
    "website": ("Website", "Каталог и загрузки"),
    "benchmarks": ("Benchmarks", "Замеры скорости и памяти"),
}
W, H = 1160, 266
BACK = "#FAF8F5"
INK = "#25221E"
MUTED = "#645C54"


def union(bounds):
    return (
        min(b[0] for b in bounds),
        min(b[1] for b in bounds),
        max(b[2] for b in bounds),
        max(b[3] for b in bounds),
    )


def cover(key, output, bold, regular, still):
    name, description = COVERS[key]
    base = Image.new("RGBA", (W, H), BACK)
    pen = ImageDraw.Draw(base)
    pen.line((0, H - 1, W, H - 1), fill="#E0DAD1")
    if key == "native":
        pen.text((62, 46), name, font=ImageFont.truetype(bold, 98), fill=INK, anchor="lt")
        pen.text((66, 172), description, font=ImageFont.truetype(regular, 30), fill=MUTED, anchor="lt")
    else:
        pen.text((64, 46), "native.", font=ImageFont.truetype(bold, 19), fill=MUTED, anchor="lt")
        pen.text((61, 82), name, font=ImageFont.truetype(bold, 78 if len(name) < 9 else 62), fill=INK, anchor="lt")
        pen.text((66, 182), description, font=ImageFont.truetype(regular, 26), fill=MUTED, anchor="lt")
    shadow(base, (832, 212, 1032, 233), amount=24, softness=14)

    vao, buffer = model(key)
    count = 1 if still else 52
    objects = []
    try:
        for index in range(count):
            angle = math.tau * index / count
            raw = draw_object(vao, angle)
            objects.append((raw, raw.getchannel("A").getbbox()))
    finally:
        vao.release()
        buffer.release()
    crop = union([bounds for _, bounds in objects])
    scale = min(285 / (crop[2] - crop[0]), 181 / (crop[3] - crop[1]))
    size = (round((crop[2] - crop[0]) * scale), round((crop[3] - crop[1]) * scale))
    pos = (930 - size[0] // 2, 121 - size[1] // 2)
    frames = []
    for raw, _ in objects:
        frame = base.copy()
        frame.alpha_composite(raw.crop(crop).resize(size, Image.Resampling.LANCZOS), pos)
        frames.append(frame.convert("RGB"))

    target = output / key
    target.mkdir(parents=True, exist_ok=True)
    frames[0].save(target / "showcase.png", optimize=True)
    if not still:
        frames[0].save(target / "showcase.webp", save_all=True, append_images=frames[1:],
                       duration=135, loop=0, quality=91, method=5, minimize_size=True)
    print(key, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--bold", required=True)
    parser.add_argument("--regular", required=True)
    parser.add_argument("--still", action="store_true")
    parser.add_argument("products", choices=list(COVERS), nargs="*")
    args = parser.parse_args()
    for product in args.products or COVERS:
        cover(product, args.out, args.bold, args.regular, args.still)
