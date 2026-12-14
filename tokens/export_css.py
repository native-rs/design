#!/usr/bin/env python3
"""Generate CSS custom properties from tokens/native-ui.v2.json for native-rs/website."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "native-ui.v2.json"
OUT = ROOT / "native-ui.v2.css"


def k(name: str) -> str:
    return name.replace("_", "-")


def emit_block(selector: str, entries: list[tuple[str, str]], indent: str = "") -> str:
    lines = [f"{indent}{selector} {{"]
    for name, val in entries:
        lines.append(f"{indent}  --native-{k(name)}: {val};")
    lines.append(f"{indent}}}")
    return "\n".join(lines)


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))

    root_entries: list[tuple[str, str]] = []
    for name, val in data["light"].items():
        root_entries.append((name, val))
    for name, val in data["metrics"].items():
        root_entries.append((name, f"{val}px"))
    t = data["type"]
    generic = {"sans-serif", "serif", "monospace", "system-ui", "ui-sans-serif"}
    families = [t["family"]] + [f.strip() for f in t["fallback"].split(",") if f.strip()]
    formatted = [f if f.lower() in generic else f"'{f}'" for f in families]
    if not any(f.lower() == "sans-serif" for f in families):
        formatted.append("sans-serif")
    root_entries.append(("font-family", ", ".join(formatted)))
    for name in ("caption_size", "secondary_size", "body_size", "lead_size", "section_size", "heading_size"):
        root_entries.append((name, f"{t[name]}px"))
    for name, val in t.items():
        if name.startswith("weight_"):
            root_entries.append((name, str(val)))
    for name, val in data["backdrop"].items():
        if isinstance(val, list):
            continue
        root_entries.append((f"backdrop_{name}", str(val)))
    for name, val in data["wash"].items():
        root_entries.append((f"wash_{name}", str(val)))
    for name, val in data["motion"].items():
        root_entries.append((name, f"{val}ms"))

    light_entries = list(data["light"].items())
    dark_entries = [(name, val) for name, val in data["dark"].items()]
    reduced_motion_entries = [(name, "0ms") for name in data["motion"].keys()]

    css = "\n\n".join([
        f"/* Generated from native-ui.v2.json (revision {data['revision']}). Do not edit by hand. */",
        emit_block(":root", root_entries),
        "@media (prefers-color-scheme: dark) {\n" + emit_block(":root:not([data-theme='light'])", dark_entries, "  ") + "\n}",
        emit_block("[data-theme='light']", light_entries),
        emit_block("[data-theme='dark']", dark_entries),
        "@media (prefers-reduced-motion: reduce) {\n" + emit_block(":root", reduced_motion_entries, "  ") + "\n}",
    ]) + "\n"

    OUT.write_text(css, encoding="utf-8")
    print(f"Wrote {OUT} ({len(css)} bytes)")


if __name__ == "__main__":
    main()
