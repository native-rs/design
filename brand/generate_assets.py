#!/usr/bin/env python3
"""Generates Clean Native Windows 11 brand marks, component SVG icons, and light/dark hero banners."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS_PATH = ROOT / "tokens" / "native-ui.v2.json"
BRAND_DIR = ROOT / "brand"
ICONS_DIR = BRAND_DIR / "icons"
BANNERS_DIR = BRAND_DIR / "banners"

ICONS_DIR.mkdir(parents=True, exist_ok=True)
BANNERS_DIR.mkdir(parents=True, exist_ok=True)

TOKENS = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))

# Unified 64x64 Clean Native Windows 11 geometric glyphs (2px stroke, rounded caps/joins)
GLYPHS: dict[str, tuple[str, str]] = {
    "native": (
        "native.",
        '<rect x="17" y="17" width="13" height="13" rx="3.5" fill="{accent}"/>'
        '<rect x="34" y="17" width="13" height="13" rx="3.5" fill="{ink}" opacity="0.22"/>'
        '<rect x="17" y="34" width="13" height="13" rx="3.5" fill="{ink}" opacity="0.22"/>'
        '<rect x="34" y="34" width="13" height="13" rx="3.5" fill="{ink}"/>',
    ),
    "path": (
        "Path",
        '<path d="M16 23a3 3 0 0 1 3-3h9l3.5 4H45a3 3 0 0 1 3 3v15a3 3 0 0 1-3 3H19a3 3 0 0 1-3-3V23Z" '
        'fill="{accent}" fill-opacity="0.16" stroke="{accent}" stroke-width="2.2" stroke-linejoin="round"/>'
        '<path d="M16 29h32" stroke="{accent}" stroke-width="2.2"/>',
    ),
    "clip": (
        "Clip",
        '<rect x="20" y="19" width="24" height="29" rx="4" fill="{accent}" fill-opacity="0.14" stroke="{ink}" stroke-width="2.2"/>'
        '<rect x="26" y="15" width="12" height="6" rx="2" fill="{surface}" stroke="{accent}" stroke-width="2.2"/>'
        '<path d="M26 30h12M26 36h8" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>',
    ),
    "run": (
        "Run",
        '<circle cx="29" cy="29" r="10.5" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-width="2.3"/>'
        '<path d="M37 37l9 9" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>'
        '<path d="M27 25.5l5 3.5-5 3.5" fill="none" stroke="{accent}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    ),
    "ctrl": (
        "Ctrl",
        '<path d="M18 24h28M18 32h28M18 40h28" stroke="{ink}" stroke-width="2.2" stroke-linecap="round" opacity="0.45"/>'
        '<circle cx="26" cy="24" r="3.8" fill="{surface}" stroke="{accent}" stroke-width="2.3"/>'
        '<circle cx="38" cy="32" r="3.8" fill="{accent}" stroke="{accent}" stroke-width="2.3"/>'
        '<circle cx="28" cy="40" r="3.8" fill="{surface}" stroke="{ink}" stroke-width="2.3"/>',
    ),
    "shift": (
        "Shift",
        '<rect x="16" y="18" width="14" height="28" rx="3.5" fill="{accent}" fill-opacity="0.18" stroke="{accent}" stroke-width="2.2"/>'
        '<rect x="34" y="18" width="14" height="12" rx="3.5" fill="{ink}" fill-opacity="0.1" stroke="{ink}" stroke-width="2.2"/>'
        '<rect x="34" y="34" width="14" height="12" rx="3.5" fill="{ink}" fill-opacity="0.1" stroke="{ink}" stroke-width="2.2"/>',
    ),
    "flow": (
        "Flow",
        '<path d="M18 25h25m-6-6 6 6-6 6" fill="none" stroke="{accent}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M46 39H21m6-6-6 6 6 6" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" opacity="0.8"/>',
    ),
    "srez": (
        "Srez",
        '<path d="M22 17v24a4 4 0 0 0 4 4h21" fill="none" stroke="{ink}" stroke-width="2.3" stroke-linecap="round"/>'
        '<path d="M17 22h21a4 4 0 0 1 4 4v21" fill="none" stroke="{accent}" stroke-width="2.3" stroke-linecap="round"/>'
        '<rect x="26" y="26" width="12" height="12" rx="2.5" fill="{accent}" fill-opacity="0.22"/>',
    ),
    "hub": (
        "Hub",
        '<circle cx="32" cy="32" r="14" fill="{accent}" fill-opacity="0.12" stroke="{ink}" stroke-width="2.2"/>'
        '<path d="M32 24v12m-5-5 5 5 5-5" fill="none" stroke="{accent}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M25 40h14" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>',
    ),
}


def render_icon_svg(name: str, mode: str) -> str:
    pal = TOKENS[mode]
    bg_top = "#FFFFFF" if mode == "light" else "#303238"
    bg_bot = "#F2F4F8" if mode == "light" else "#23252A"
    border = "#D8DCE3" if mode == "light" else "#43464F"
    inner_hi = "#FFFFFF" if mode == "light" else "#FFFFFF"
    hi_op = "0.85" if mode == "light" else "0.08"
    accent = pal["action"]
    ink = pal["ink"]
    surface = pal["raised"]
    _, glyph_tpl = GLYPHS[name]
    glyph = glyph_tpl.format(accent=accent, ink=ink, surface=surface)
    grad_id = f"g-{name}-{mode}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64" fill="none">\n'
        f'  <defs>\n'
        f'    <linearGradient id="{grad_id}" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">\n'
        f'      <stop offset="0%" stop-color="{bg_top}"/>\n'
        f'      <stop offset="100%" stop-color="{bg_bot}"/>\n'
        f'    </linearGradient>\n'
        f'  </defs>\n'
        f'  <rect x="2" y="2" width="60" height="60" rx="15" fill="url(#{grad_id})" stroke="{border}" stroke-width="1.5"/>\n'
        f'  <rect x="3.2" y="3.2" width="57.6" height="57.6" rx="13.8" stroke="{inner_hi}" stroke-opacity="{hi_op}" stroke-width="1"/>\n'
        f'  {glyph}\n'
        f'</svg>\n'
    )


def render_wordmark_svg(mode: str) -> str:
    pal = TOKENS[mode]
    ink = pal["ink"]
    accent = pal["action"]
    bg_top = "#FFFFFF" if mode == "light" else "#303238"
    bg_bot = "#F2F4F8" if mode == "light" else "#23252A"
    border = "#D8DCE3" if mode == "light" else "#43464F"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="260" height="64" viewBox="0 0 260 64" fill="none">\n'
        f'  <defs>\n'
        f'    <linearGradient id="wm-{mode}" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">\n'
        f'      <stop offset="0%" stop-color="{bg_top}"/>\n'
        f'      <stop offset="100%" stop-color="{bg_bot}"/>\n'
        f'    </linearGradient>\n'
        f'  </defs>\n'
        f'  <rect x="2" y="2" width="60" height="60" rx="15" fill="url(#wm-{mode})" stroke="{border}" stroke-width="1.5"/>\n'
        f'  <rect x="17" y="17" width="13" height="13" rx="3.5" fill="{accent}"/>\n'
        f'  <rect x="34" y="17" width="13" height="13" rx="3.5" fill="{ink}" opacity="0.22"/>\n'
        f'  <rect x="17" y="34" width="13" height="13" rx="3.5" fill="{ink}" opacity="0.22"/>\n'
        f'  <rect x="34" y="34" width="13" height="13" rx="3.5" fill="{ink}"/>\n'
        f'  <text x="80" y="45" font-family="Segoe UI Variable, Inter, Segoe UI, sans-serif" font-size="38" font-weight="700" letter-spacing="-1.2" fill="{ink}">native<tspan fill="{accent}">.</tspan></text>\n'
        f'</svg>\n'
    )


def banner_html(mode: str) -> str:
    pal = TOKENS[mode]
    is_dark = mode == "dark"
    bg = "#19191B" if is_dark else "#EFEFF1"
    bloom_a = "rgba(255, 255, 255, 0.06)" if is_dark else "rgba(255, 255, 255, 0.90)"
    bloom_b = "rgba(255, 255, 255, 0.04)" if is_dark else "rgba(0, 0, 0, 0.045)"
    mica_bg = "rgba(34, 34, 37, 0.84)" if is_dark else "rgba(255, 255, 255, 0.80)"
    mica_border = "rgba(255, 255, 255, 0.10)" if is_dark else "rgba(24, 24, 27, 0.09)"
    card_bg = "rgba(44, 44, 48, 0.82)" if is_dark else "rgba(248, 248, 250, 0.90)"
    pill_bg = "rgba(255, 255, 255, 0.06)" if is_dark else "rgba(24, 24, 27, 0.05)"
    pill_border = "rgba(255, 255, 255, 0.11)" if is_dark else "rgba(24, 24, 27, 0.09)"
    sel_bg = "rgba(255, 255, 255, 0.11)" if is_dark else "rgba(24, 24, 27, 0.07)"
    sel_border = pal["action"]

    apps = [
        ("path", "Path", "Файлы"),
        ("clip", "Clip", "Буфер"),
        ("run", "Run", "Запуск"),
        ("ctrl", "Ctrl", "Центр"),
        ("shift", "Shift", "Окна"),
        ("flow", "Flow", "Потоки"),
        ("srez", "Srez", "Скрины"),
        ("hub", "Hub", "Пакеты"),
    ]
    tiles = []
    for idx, (key, title, desc) in enumerate(apps):
        svg = render_icon_svg(key, mode)
        selected_cls = " tile-selected" if idx == 0 else ""
        tiles.append(
            f'<div class="tile{selected_cls}">'
            f'<div class="tile-icon">{svg}</div>'
            f'<div class="tile-title">{title}</div>'
            f'<div class="tile-desc">{desc}</div>'
            f"</div>"
        )
    tiles_html = "\n".join(tiles)
    logo_svg = render_icon_svg("native", mode)

    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1280px;
    height: 400px;
    overflow: hidden;
    font-family: "Inter", "Segoe UI Variable", "Segoe UI", system-ui, sans-serif;
    background: {bg};
    color: {pal["ink"]};
    -webkit-font-smoothing: antialiased;
  }}
  .canvas {{
    position: relative;
    width: 1280px;
    height: 400px;
    padding: 36px 48px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 48px;
    background:
      radial-gradient(680px 420px at 14% 18%, {bloom_a}, transparent 68%),
      radial-gradient(640px 440px at 88% 82%, {bloom_b}, transparent 70%),
      {bg};
  }}
  .left {{
    display: flex;
    flex-direction: column;
    gap: 20px;
    max-width: 540px;
    z-index: 2;
  }}
  .brand-row {{
    display: flex;
    align-items: center;
    gap: 18px;
  }}
  .brand-icon svg {{
    width: 60px;
    height: 60px;
    display: block;
    filter: drop-shadow(0 8px 18px rgba(0, 0, 0, {0.35 if is_dark else 0.08}));
  }}
  .wordmark {{
    font-size: 56px;
    font-weight: 700;
    letter-spacing: -0.04em;
    line-height: 1;
    color: {pal["ink"]};
  }}
  .wordmark span {{
    color: {pal["action"]};
  }}
  .subtitle {{
    font-size: 21px;
    line-height: 1.42;
    font-weight: 450;
    color: {pal["muted"]};
    letter-spacing: -0.01em;
  }}
  .pills {{
    display: flex;
    gap: 8px;
    flex-wrap: nowrap;
    margin-top: 4px;
  }}
  .pill {{
    padding: 6px 12px;
    border-radius: 999px;
    background: {pill_bg};
    border: 1px solid {pill_border};
    font-size: 12.5px;
    font-weight: 550;
    color: {pal["ink"]};
    letter-spacing: 0.01em;
    white-space: nowrap;
  }}
  .mica-window {{
    width: 590px;
    padding: 20px;
    border-radius: 18px;
    background: {mica_bg};
    border: 1px solid {mica_border};
    box-shadow:
      0 24px 54px rgba(0, 0, 0, {0.42 if is_dark else 0.09}),
      inset 0 1px 0 rgba(255, 255, 255, {0.10 if is_dark else 0.85});
    backdrop-filter: blur(28px);
    display: flex;
    flex-direction: column;
    gap: 14px;
    z-index: 2;
  }}
  .win-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 4px;
  }}
  .win-title {{
    font-size: 13px;
    font-weight: 600;
    color: {pal["muted"]};
    letter-spacing: 0.01em;
  }}
  .win-dots {{
    display: flex;
    gap: 8px;
  }}
  .win-dot {{
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: {pill_border};
  }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
  }}
  .tile {{
    padding: 14px 10px 12px;
    border-radius: 12px;
    background: {card_bg};
    border: 1px solid {mica_border};
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
  }}
  .tile-selected {{
    background: {sel_bg};
    border: 1.5px solid {sel_border};
  }}
  .tile-icon svg {{
    width: 44px;
    height: 44px;
    display: block;
  }}
  .tile-title {{
    font-size: 13px;
    font-weight: 650;
    color: {pal["ink"]};
    margin-top: 2px;
  }}
  .tile-desc {{
    font-size: 11px;
    font-weight: 500;
    color: {pal["muted"]};
  }}
</style>
</head>
<body>
  <div class="canvas">
    <div class="left">
      <div class="brand-row">
        <div class="brand-icon">{logo_svg}</div>
        <div class="wordmark">native<span>.</span></div>
      </div>
      <div class="subtitle">
        Нативные компоненты Windows&nbsp;11 на Rust и GPUI — единая система Mica, чистая геометрия и нативная скорость.
      </div>
      <div class="pills">
        <div class="pill">Clean Native Win11</div>
        <div class="pill">Mica Alt</div>
        <div class="pill">Rust + GPUI</div>
        <div class="pill">Light &amp; Dark</div>
      </div>
    </div>
    <div class="mica-window">
      <div class="win-header">
        <div class="win-title">Экосистема native.</div>
        <div class="win-dots">
          <div class="win-dot"></div>
          <div class="win-dot"></div>
          <div class="win-dot"></div>
        </div>
      </div>
      <div class="grid">
        {tiles_html}
      </div>
    </div>
  </div>
</body>
</html>
"""


def main() -> None:
    for mode in ("light", "dark"):
        (BRAND_DIR / f"logo-{mode}.svg").write_text(
            render_wordmark_svg(mode), encoding="utf-8"
        )
        for name in GLYPHS:
            (ICONS_DIR / f"{name}-{mode}.svg").write_text(
                render_icon_svg(name, mode), encoding="utf-8"
            )
    print(f"Generated {len(GLYPHS) * 2} SVG icons and 2 wordmarks in {BRAND_DIR}")

    if os.environ.get("SKIP_BANNERS") == "1":
        return

    env_bin = os.environ.get("CHROME_BIN")
    candidates = [
        (shutil.which(env_bin) or env_bin) if env_bin else None,
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        shutil.which("chrome"),
        shutil.which("msedge"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.join(
            os.environ.get("LOCALAPPDATA", ""),
            r"Google\Chrome\Application\chrome.exe",
        ),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/home/ubuntu/.local/bin/google-chrome",
    ]
    chrome = next((p for p in candidates if p and os.path.isfile(p)), None)
    if not chrome:
        raise FileNotFoundError(
            "Headless Chrome/Chromium/Edge not found. Set CHROME_BIN or SKIP_BANNERS=1."
        )
    for mode in ("light", "dark"):
        with tempfile.NamedTemporaryFile(
            "w", suffix=".html", delete=False, encoding="utf-8"
        ) as f:
            f.write(banner_html(mode))
            html_path = f.name
        out = BANNERS_DIR / f"org-hero-{mode}.png"
        try:
            subprocess.run(
                [
                    chrome,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    "--hide-scrollbars",
                    "--window-size=1280,400",
                    "--force-device-scale-factor=2",
                    f"--screenshot={out}",
                    f"file://{html_path}",
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            print(f"Rendered {out} (2560x800)")
        finally:
            os.unlink(html_path)


if __name__ == "__main__":
    main()
