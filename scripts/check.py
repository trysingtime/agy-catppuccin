#!/usr/bin/env python3
"""Deterministic schema, drift, and WCAG contrast checks for agy-catppuccin."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from generate import PALETTES, build_theme

ROOT = Path(__file__).resolve().parent.parent
THEMES_DIR = ROOT / "themes"
HEX_RE = re.compile(r"^#[0-9a-f]{6}$")

EXPECTED_TOP_KEYS = {"name", "light", "paintScreen", "cursor", "chromaStyle", "colors", "code"}
EXPECTED_COLOR_KEYS = {
    "bg", "fg", "accent", "border", "userFg", "agentFg",
    "addFg", "addBg", "addWordBg", "removeFg", "removeBg", "removeWordBg",
    "lineNumFg", "toolFg", "taskFg", "errorFg", "warningFg", "linkFg",
    "mutedFg", "dimFg", "hoverBg", "searchBg", "searchActiveBg",
}
EXPECTED_CODE_KEYS = {
    "keyword", "string", "comment", "number", "type", "func",
    "atom", "variable", "builtin", "operator", "meta", "property", "tag",
}
VALID_CHROMA_STYLES = {
    "catppuccin-latte", "catppuccin-frappe", "catppuccin-macchiato", "catppuccin-mocha",
}


def luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    rgb = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def check_theme_file(slug: str, palette: dict[str, str | bool], errors: list[str]) -> None:
    path = THEMES_DIR / f"catppuccin-{slug}.json"
    if not path.is_file():
        errors.append(f"{path.name}: missing theme file")
        return

    raw = path.read_text(encoding="utf-8")
    expected_raw = json.dumps(build_theme(palette), indent=2) + "\n"
    if raw != expected_raw:
        errors.append(f"{path.name}: drifted from scripts/generate.py (re-run python3 scripts/generate.py)")

    data = json.loads(raw)
    if set(data.keys()) != EXPECTED_TOP_KEYS:
        errors.append(f"{path.name}: top-level keys mismatch: {set(data.keys()) ^ EXPECTED_TOP_KEYS}")
        return

    if data["chromaStyle"] not in VALID_CHROMA_STYLES:
        errors.append(f"{path.name}: invalid chromaStyle {data['chromaStyle']!r}")
    if not HEX_RE.match(data["cursor"]):
        errors.append(f"{path.name}: invalid cursor hex {data['cursor']!r}")

    colors = data["colors"]
    code = data["code"]
    if set(colors.keys()) != EXPECTED_COLOR_KEYS:
        errors.append(f"{path.name}: colors keys mismatch: {set(colors.keys()) ^ EXPECTED_COLOR_KEYS}")
        return
    if set(code.keys()) != EXPECTED_CODE_KEYS:
        errors.append(f"{path.name}: code keys mismatch: {set(code.keys()) ^ EXPECTED_CODE_KEYS}")
        return

    for section_name, mapping in (("colors", colors), ("code", code)):
        for k, v in mapping.items():
            if not isinstance(v, str) or not HEX_RE.match(v):
                errors.append(f"{path.name}: {section_name}.{k} invalid 6-digit lowercase hex {v!r}")

    bg = colors["bg"]
    fg = colors["fg"]
    is_light = bool(data["light"])
    min_on_bg = {
        "fg": 7.0,
        "accent": 3.3 if is_light else 4.5,
        "userFg": 3.3 if is_light else 4.5,
        "toolFg": 3.3 if is_light else 4.5,
        "taskFg": 3.3 if is_light else 4.5,
        "agentFg": 2.9 if is_light else 4.5,
        "errorFg": 4.5,
        "warningFg": 2.6 if is_light else 4.5,
        "linkFg": 3.3 if is_light else 4.5,
        "mutedFg": 4.5,
    }
    for key, threshold in min_on_bg.items():
        cr = contrast_ratio(colors[key], bg)
        if cr < threshold:
            errors.append(f"{path.name}: colors.{key} ({colors[key]}) on bg ({bg}) contrast {cr:.2f}:1 < {threshold}:1")

    comment_cr = contrast_ratio(code["comment"], bg)
    if comment_cr < 3.0:
        errors.append(f"{path.name}: code.comment ({code['comment']}) on bg ({bg}) contrast {comment_cr:.2f}:1 < 3.0:1")

    min_fg_on_tint = {
        "addBg": 4.5,
        "removeBg": 4.5,
        "searchBg": 4.5,
        "searchActiveBg": 3.8,
    }
    for key, threshold in min_fg_on_tint.items():
        cr = contrast_ratio(fg, colors[key])
        if cr < threshold:
            errors.append(f"{path.name}: fg ({fg}) on colors.{key} ({colors[key]}) contrast {cr:.2f}:1 < {threshold}:1")


def main() -> int:
    errors: list[str] = []
    expected_files = {f"catppuccin-{slug}.json" for slug in PALETTES}
    actual_files = {p.name for p in THEMES_DIR.glob("*.json")}
    unexpected = actual_files - expected_files
    if unexpected:
        errors.append(f"unexpected files in themes/: {sorted(unexpected)}")

    for slug, palette in PALETTES.items():
        check_theme_file(slug, palette, errors)

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"check passed ({len(PALETTES)} themes verified).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
