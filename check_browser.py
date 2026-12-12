"""Exercise generated SVGs in Chrome with and without motion."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "previews"
TOKENS = json.loads((ROOT / "tokens/native-ui.v2.json").read_text(encoding="utf-8"))

# SVG coordinates are measured on the actual drawn elements, including CSS transforms.
CHECK_BOUNDS = """() => {
    const svg = document.documentElement;
    const frame = svg.getBoundingClientRect();
    const animations = document.getAnimations();
    for (const animation of animations) animation.pause();
    const violations = [];
    for (let i = 0; i <= 20; ++i) {
        for (const a of animations) {
            const timing = a.effect.getTiming();
            a.currentTime = timing.delay + timing.duration * i / 20;
        }
        for (const a of animations) {
            const rect = a.effect.target.getBoundingClientRect();
            const left = frame.left + frame.width * 750 / 1280;
            if (rect.left < left - 1 || rect.top < frame.top - 1 ||
                rect.right > frame.right + 1 || rect.bottom > frame.bottom + 1) {
                violations.push([a.animationName, i, rect.toJSON()]);
            }
        }
    }
    return {count: animations.length, violations};
}"""


def check_banners(browser):
    page = browser.new_page(viewport={"width": 1280, "height": 400})
    count = 0
    for path in sorted((ROOT / "brand/banners").glob("*.svg")):
        page.emulate_media(reduced_motion="no-preference")
        page.goto(path.as_uri())
        report = page.evaluate(CHECK_BOUNDS)
        assert not report["violations"], (path.name, report["violations"][:1])
        assert bool(report["count"]) == (not path.stem.endswith("-still")), path.name
        page.emulate_media(reduced_motion="reduce")
        page.wait_for_function("document.getAnimations().length === 0", timeout=3000)
        page.locator("svg").screenshot(path=OUTPUT / path.with_suffix(".png").name)
        count += 1
    page.close()
    print(f"Verified {count} banners in Chrome")


def check_css(browser):
    page = browser.new_page()
    page.set_content('<section id="nested"></section>')
    page.add_style_tag(path=str(ROOT / "tokens/native-ui.v2.css"))
    for mode, other in (("dark", "light"), ("light", "dark")):
        page.emulate_media(color_scheme=mode, reduced_motion="reduce")
        values = page.evaluate("""other => {
            const root = document.documentElement;
            const nested = document.querySelector('#nested');
            nested.dataset.theme = other;
            const get = (node, key) => getComputedStyle(node).getPropertyValue('--native-' + key).trim();
            return [get(root, 'paper'), get(nested, 'paper'), get(root, 'control-ms')];
        }""", other)
        assert values == [TOKENS[mode]["paper"], TOKENS[other]["paper"], "0ms"], values
    page.close()


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    with sync_playwright() as runtime:
        chrome = runtime.chromium.launch(channel="chrome")
        check_css(chrome)
        check_banners(chrome)
        chrome.close()
