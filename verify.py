"""Check the committed design outputs without touching the working tree."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "tokens/native-ui.v2.json").read_text(encoding="utf-8"))


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def luminance(color):
    channels = [v / 255 for v in bytes.fromhex(color[1:])]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
    return sum(a * b for a, b in zip(linear, (.2126, .7152, .0722)))


def contrast(mode, text, backgrounds, minimum):
    for background in backgrounds.split():
        low, high = sorted(luminance(DATA[mode][key]) for key in (text, background))
        ratio = (high + .05) / (low + .05)
        check(ratio >= minimum, f"{mode}: {text}/{background} {ratio:.3f} < {minimum}")


def check_tokens():
    check(DATA["light"].keys() == DATA["dark"].keys(), "Different palette keys")
    for mode in ("light", "dark"):
        for color in DATA[mode].values():
            check(re.fullmatch(r"#[a-fA-F0-9]{6}", color), f"Invalid RGB value: {color}")
        neutral = "paper canvas panel raised hover selected pressed"
        for text in ("ink", "muted"):
            contrast(mode, text, neutral, 4.5)
        contrast(mode, "focus", neutral + " danger_fill danger_hover danger_pressed", 3)
        contrast(mode, "action_text", "action action_hover action_pressed", 4.5)
        contrast(mode, "danger", "danger_fill danger_hover danger_pressed", 4.5)
        contrast(mode, "success", "success_fill", 4.5)
        contrast(mode, "warning", "warning_fill", 4.5)
        contrast(mode, "action", "selected", 3)
        contrast(mode, "hover", "selected", 1.2)
        # The hover wash laid over the paper gives the hover colour itself, so a row looks the same on every surface.
        tint = bytes.fromhex(DATA["wash"][f"{mode}_tint"][1:])
        alpha = DATA["wash"][f"{mode}_hover_opacity"]
        for surface in ("paper", "canvas", "panel"):
            under = bytes.fromhex(DATA[mode][surface][1:])
            mixed = [round(u + (t - u) * alpha) for u, t in zip(under, tint)]
            if surface == "paper":
                want = bytes.fromhex(DATA[mode]["hover"][1:])
                check(all(abs(a - b) <= 1 for a, b in zip(mixed, want)), f"{mode}: wash over paper is not hover")
            check(max(abs(a - b) for a, b in zip(mixed, under)) >= 8, f"{mode}: hover is not visible on {surface}")


def outputs(root):
    paths = [root / "tokens/native-ui.v2.css"]
    for folder in ("banners", "logo", "icons"):
        paths.extend((root / "brand" / folder).glob("*.svg"))
    return {p.relative_to(root): p.read_text(encoding="utf-8") for p in paths}


def check_assets():
    actual = outputs(ROOT)
    with tempfile.TemporaryDirectory() as temp:
        dest = Path(temp)
        for folder in ("tokens", "brand"):
            shutil.copytree(ROOT / folder, dest / folder)
        for path in actual:
            (dest / path).unlink()
        for script in ("brand/generate_assets.py", "tokens/export_css.py"):
            subprocess.run([sys.executable, str(dest / script)], check=True)
        generated = outputs(dest)
    for path in sorted(actual.keys() | generated.keys()):
        check(actual.get(path) == generated.get(path), f"Regenerate {path}")
        data = actual[path]
        if path.suffix == ".css":
            for key in DATA["motion"]:
                check(f"--native-{key.replace('_', '-')}: 0ms;" in data, key)
            continue
        svg = ElementTree.fromstring(data)
        check(svg.get("aria-label") and svg.get("viewBox"), str(path))
        if path.parent.name != "banners":
            continue
        if path.stem.endswith("-still"):
            moving = actual[path.with_name(path.name.replace("-still", ""))]
            check(data == re.sub(r"<style>.*?</style>", "", moving, flags=re.S), str(path))
        else:
            check("prefers-reduced-motion" in data and "animation:none" in data, str(path))
        if path.name.startswith(("benchmarks-", "flow-", "hub-")):
            check("transform-box" not in data and 'transform="scale(' in data, str(path))
    print(f"Verified {len(actual) - 1} SVG files, CSS and both palettes")


if __name__ == "__main__":
    check_tokens()
    check_assets()
