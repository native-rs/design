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
    desktop = json.loads((ROOT / "tokens/desktop.v1.json").read_text(encoding="utf-8"))
    metrics = DATA["metrics"]
    check(desktop["unit"] == "DIP" and desktop["schema_version"] == 1, "Invalid desktop units")
    check(metrics["window_radius"] == 8, "Ordinary window radius must follow the Path outer-frame role (8 DIP)")
    bar = desktop["srez"]
    check(bar["bar_height"] == metrics["button_height"] + 2 * bar["inset"], "Capture bar clipping")
    check(desktop["clip"]["thumbnail"] < metrics["two_line_row_height"], "Thumbnail clipping")
    check(desktop["flow"]["padding"] == metrics["gap_xl"], "Transfer spacing")
    demo = (ROOT / "docs/desktop.html").read_text(encoding="utf-8")
    embedded = json.JSONDecoder().raw_decode(demo.split("const T=", 1)[1])[0]
    check(embedded == DATA, "Refresh desktop.html with the current Design tokens")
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


def ratio(a, b):
    low, high = sorted((luminance(a), luminance(b)))
    return (high + .05) / (low + .05)


def check_profile():
    """Accent presets, density and window materials a user's profile may choose from."""
    check(re.fullmatch(r"\d+\.\d+\.\d+", DATA["release"]), "release is not a version")
    roles = ("action", "action_hover", "action_pressed", "action_text")
    for name, accent in DATA["accents"].items():
        for mode in ("light", "dark"):
            colors = accent[mode]
            check(tuple(colors) == roles, f"{name}/{mode}: accent roles")
            for role in roles[:3]:
                check(ratio(colors["action_text"], colors[role]) >= 4.5, f"{name}/{mode}: text on {role}")
            for surface in ("paper", "canvas", "selected"):
                check(ratio(colors["action"], DATA[mode][surface]) >= 3, f"{name}/{mode}: accent on {surface}")
    for mode in ("light", "dark"):
        check(DATA["accents"]["graphite"][mode] == {r: DATA[mode][r] for r in roles}, "graphite is the default action")
    for app, name in DATA["apps"].items():
        check(name in DATA["accents"], f"{app}: unknown accent {name}")
    check(len(set(DATA["apps"].values())) == len(DATA["apps"]), "two programs share an accent")
    # The selected row is `selected` mixed with the accent; its text stays the ink.
    for name, accent in DATA["accents"].items():
        for mode in ("light", "dark"):
            alpha = DATA["wash"][f"{mode}_accent_opacity"]
            tint, under = (bytes.fromhex(c[1:]) for c in (accent[mode]["action"], DATA[mode]["selected"]))
            row = "#" + bytes(round(u + (t - u) * alpha) for t, u in zip(tint, under)).hex()
            if name == "graphite":
                row = DATA[mode]["selected"]
            check(ratio(DATA[mode]["ink"], row) >= 7, f"{name}/{mode}: text on the selected row")
            check(ratio(row, DATA[mode]["hover"]) >= 1.2, f"{name}/{mode}: the selected row reads as hovered")
    for role, source in DATA["density"]["compact"].items():
        metrics = DATA["metrics"]
        check(metrics[source] <= metrics[role], f"compact {role} is larger than the regular one")
    check(DATA["density"]["default"] == "comfortable", "density default")
    check(DATA["backdrop"]["default"] in DATA["backdrop"]["materials"], "default material is not listed")
    check("solid" in DATA["backdrop"]["materials"], "an opaque material must exist")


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
    check_profile()
    check_assets()
