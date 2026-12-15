"""Compare sibling native-rs checkouts with design. Read only, no network."""
import argparse
from pathlib import Path

DESIGN = Path(__file__).resolve().parent
APPS = "clip ctrl flow hub pack path run shift srez".split()
COMPONENTS = APPS + "benchmarks bridge design sdk website".split()
REPOS = [name for name in COMPONENTS if name != "design"] + [".github"]


def copies(name):
    for mode in ("light", "dark"):
        suffix = f"-{mode}.svg"
        if name == ".github":
            for key, group in [("avatar", "logo"), ("org", "banners")]:
                yield f"profile/media/{key}{suffix}", f"brand/{group}/{key}{suffix}"
            for key in COMPONENTS:
                yield f"profile/media/{key}{suffix}", f"brand/icons/{key}{suffix}"
            continue
        yield f"media/{name}{suffix}", f"brand/banners/{name}{suffix}"
        if name == "pack":
            yield f"media/logo{suffix}", f"brand/logo/mark{suffix}"
            yield f"media/pack-icon{suffix}", f"brand/icons/pack{suffix}"
            still = f"pack-{mode}-still.svg"
            yield f"media/{still}", f"brand/banners/{still}"
        else:
            yield f"media/logo{suffix}", f"brand/icons/{name}{suffix}"
        if name == "website":
            yield f"media/wordmark{suffix}", f"brand/logo/wordmark{suffix}"
            for key in APPS:
                yield f"media/{key}{suffix}", f"brand/icons/{key}{suffix}"
    if name == "website":
        yield "native-ui.v2.css", "tokens/native-ui.v2.css"
    if name in ("clip", "flow", "hub", "run"):
        yield "vendor/native-ui/tokens/native-ui.v2.json", "tokens/native-ui.v2.json"
    if name == "sdk":
        yield "crates/native-ui/tokens/desktop.v1.json", "tokens/desktop.v1.json"
    if name in ("flow", "clip"):
        yield "vendor/native-ui/tokens/desktop.v1.json", "tokens/desktop.v1.json"
    if name == "flow":
        yield "assets/mark.svg", "brand/glyphs/flow.svg"
    if name in ("sdk", "pack", "path"):
        prefix = "vendor/native-sdk/" if name in ("pack", "path") else ""
        yield prefix + "crates/native-ui/tokens/native-ui.v2.json", "tokens/native-ui.v2.json"


def expected_bytes(source, origin):
    data = origin.read_bytes()
    if source != "brand/glyphs/flow.svg":
        return data
    # The Windows shell mark uses the full 24px glyph, with a light outline
    # for dark desktops. The README uses the framed 64px icon above.
    prefix, path_marker, rest = data.partition(b"<path ")
    path, close, suffix = rest.partition(b"/>")
    if not path_marker or not close or suffix.strip() != b"</svg>":
        raise ValueError(f"{source}: expected a single path for the shell mark")
    return (prefix + path_marker + path +
            b' stroke="#f3f3f3" stroke-width="1" stroke-linejoin="round"/>' +
            b'<path fill="#1a1a1a" ' + path + close + suffix)


def compare(root, repos):
    issues = []
    count = 0
    for name in repos:
        if not (root / name).is_dir():
            issues.append(f"{name}: missing checkout")
            continue
        for dest, source in copies(name):
            count += 1
            path = root / name / dest
            origin = DESIGN / source
            if not origin.is_file():
                issues.append(f"design/{source}: missing source")
            elif not path.is_file():
                issues.append(f"{name}/{dest}: missing file")
            elif path.read_bytes() != expected_bytes(source, origin):
                issues.append(f"{name}/{dest} differs from design/{source}")
    return count, issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DESIGN.parent)
    parser.add_argument("--only", nargs="+", choices=REPOS)
    args = parser.parse_args()
    count, issues = compare(args.root, sorted(set(args.only or REPOS)))
    if issues:
        raise SystemExit("\n".join(issues))
    print(f"Verified {count} copies against design")
