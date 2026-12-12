"""Export Native application glyphs to the shell and launcher UIs.

python export_apps.py out  (requires Pillow and PyMuPDF)
The paths below are relative to each consumer's repository root.
"""
import io
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import fitz
from PIL import Image

ROOT = Path(__file__).parent
KEYS = "hub path flow run pack clip srez ctrl shift".split()
# Windows does not switch ICO resources with the desktop background.
# Add a paper interior for contrast, keeping the exterior transparent.
PAPER = {
    "path": "M3 9V6Q3 4 5 4H9L11 6.5H19Q21 6.5 21 9V18Q21 20 19 20H5Q3 20 3 18Z",
    "hub": "M4 4H12V7L17 2L22 7L17 12H20V20H4Z",
    "clip": "M5 5H9V3H15V5H19V21H5Z",
    "run": "M4 11a7 7 0 1 1 14 0a7 7 0 1 1-14 0",
    "srez": "M4 4H20V20H4Z",
    "pack": "M4 4H20V8H19V18Q19 20 17 20H7Q5 20 5 18V8H4Z",
}
DEST = {"clip": "assets/buffer", "pack": "installer/art/pack", "srez": "srez/assets/srez",
        "path": "assets/path"}
SIZES = (16, 20, 24, 32, 40, 48, 64, 128, 256)


def glyph(key):
    svg = ET.parse(ROOT / "brand" / "glyphs" / (key + ".svg"))
    (element,) = svg.getroot()
    assert element.tag.endswith("}path") and svg.getroot().get("viewBox") == "0 0 24 24"
    return element.attrib["d"]


def export(out):
    data = {k: glyph(k) for k in KEYS}
    templates = []
    for key, d in data.items():
        art = f'<path fill="currentColor" d="{d}"/>'
        templates.append(f'<template id="native.{key}"><svg width="36" height="36" '
                         f'viewBox="0 0 24 24" aria-hidden="true">{art}</svg></template>')
        if key in ("ctrl", "shift"):
            continue
        target = out / key / DEST.get(key, "assets/mark")
        target.parent.mkdir(parents=True, exist_ok=True)
        interior = (f'<path fill="#f3f3f3" d="{PAPER[key]}"/>' if key in PAPER else
                    f'<path d="{d}" stroke="#f3f3f3" stroke-width="1" stroke-linejoin="round"/>')
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
               + interior + f'<path fill="#1a1a1a" d="{d}"/></svg>')
        target.with_suffix(".svg").write_text(svg, encoding="utf-8")
        with fitz.open(stream=svg.encode(), filetype="svg") as doc:
            pix = doc[0].get_pixmap(matrix=fitz.Matrix(24, 24), alpha=True)
            image = Image.open(io.BytesIO(pix.tobytes())).convert("RGBA")
        image.save(target.with_suffix(".ico"), sizes=[(i, i) for i in SIZES])
        if key == "srez":
            for suffix, color in (("", "#1a1a1a"), ("-dark", "#f3f3f3")):
                cover = svg.replace(interior, "").replace("#1a1a1a", color)
                with fitz.open(stream=cover.encode(), filetype="svg") as doc:
                    doc[0].get_pixmap(matrix=fitz.Matrix(8, 8), alpha=True).save(
                        str(target.parent / f"settings-cover{suffix}.png"))
            for status, color in (("update", "#1476e3"), ("record", "#d12626")):
                badge = f'<circle cx="19" cy="19" r="4" fill="{color}" stroke="#fff"/>'
                state = svg.replace("</svg>", badge + "</svg>")
                with fitz.open(stream=state.encode(), filetype="svg") as doc:
                    pix = doc[0].get_pixmap(matrix=fitz.Matrix(24, 24), alpha=True)
                    Image.open(io.BytesIO(pix.tobytes())).save(
                        f"{target}-{status}.ico", sizes=[(i, i) for i in SIZES])
        if key == "clip":
            for i in (32, 64):
                image.resize((i, i), Image.Resampling.LANCZOS).save(f"{target}-{i}.png")
        if key in ("flow", "clip", "path"):
            folder = target.parent if key != "path" else out / "path/installer/art"
            folder.mkdir(parents=True, exist_ok=True)
            for name, w, h, size in (("mark", 96, 96, 52), ("side", 164, 314, 76)):
                panel = Image.new("RGB", (w, h), "#f3f3f3")
                badge = image.resize((size, size), Image.Resampling.LANCZOS)
                panel.paste(badge, ((w-size)//2, (h-size)//2), badge)
                panel.save(folder / f"setup-{name}.bmp")
    outlines = {}
    for key in "peek find disk term task dock note audio clean extension".split():
        d = outlines[key] = glyph(key)
        stroke = (f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="1.6" '
                  'stroke-linecap="round" stroke-linejoin="round"/>')
        templates.append(f'<template id="native.{key}"><svg width="36" height="36" '
                         f'viewBox="0 0 24 24" aria-hidden="true">{stroke}</svg></template>')
        if key in ("peek", "find", "disk"):
            line = stroke.replace("currentColor", "#1a1a1a")
            rim = stroke.replace("currentColor", "#f3f3f3").replace('width="1.6"', 'width="2.65"')
            svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
                   + rim + line + '</svg>')
            with fitz.open(stream=svg.encode(), filetype="svg") as doc:
                pix = doc[0].get_pixmap(matrix=fitz.Matrix(24, 24), alpha=True)
                Image.open(io.BytesIO(pix.tobytes())).save(
                    out / f"path/assets/{key}.ico", sizes=[(i, i) for i in SIZES])
    (out / "templates.html").write_text("\n".join(templates) + "\n", encoding="utf-8")
    (out / "glyphs.js").write_text("// Generated by native-rs/design export_apps.py\n"
                                  "const glyphs=" + json.dumps(data, indent=2) + ";\n"
                                  "const outlines=" + json.dumps(outlines, indent=2) + ";\n", encoding="utf-8")


if __name__ == "__main__":
    export(Path(sys.argv[1]))
