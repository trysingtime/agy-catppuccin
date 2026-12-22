#!/usr/bin/env python3
"""Generate native Antigravity CLI (agy) themes for all 4 Catppuccin flavors."""

from __future__ import annotations

import json
from pathlib import Path

PALETTES: dict[str, dict[str, str | bool]] = {
    "latte": {
        "name": "Catppuccin Latte",
        "light": True,
        "chromaStyle": "catppuccin-latte",
        "rosewater": "#dc8a78",
        "flamingo": "#dd7878",
        "pink": "#ea76cb",
        "mauve": "#8839ef",
        "red": "#d20f39",
        "maroon": "#e64553",
        "peach": "#fe640b",
        "yellow": "#df8e1d",
        "green": "#40a02b",
        "teal": "#179299",
        "sky": "#04a5e5",
        "sapphire": "#209fb5",
        "blue": "#1e66f5",
        "lavender": "#7287fd",
        "text": "#4c4f69",
        "subtext1": "#5c5f77",
        "subtext0": "#6c6f85",
        "overlay2": "#7c7f93",
        "overlay1": "#8c8fa1",
        "overlay0": "#9ca0b0",
        "surface2": "#acb0be",
        "surface1": "#bcc0cc",
        "surface0": "#ccd0da",
        "base": "#eff1f5",
        "mantle": "#e6e9ef",
        "crust": "#dce0e8",
    },
    "frappe": {
        "name": "Catppuccin Frappe",
        "light": False,
        "chromaStyle": "catppuccin-frappe",
        "rosewater": "#f2d5cf",
        "flamingo": "#eebebe",
        "pink": "#f4b8e4",
        "mauve": "#ca9ee6",
        "red": "#e78284",
        "maroon": "#ea999c",
        "peach": "#ef9f76",
        "yellow": "#e5c890",
        "green": "#a6d189",
        "teal": "#81c8be",
        "sky": "#99d1db",
        "sapphire": "#85c1dc",
        "blue": "#8caaee",
        "lavender": "#babbf1",
        "text": "#c6d0f5",
        "subtext1": "#b5bfe2",
        "subtext0": "#a5adce",
        "overlay2": "#949cbb",
        "overlay1": "#838ba7",
        "overlay0": "#737994",
        "surface2": "#626880",
        "surface1": "#51576d",
        "surface0": "#414559",
        "base": "#303446",
        "mantle": "#292c3c",
        "crust": "#232634",
    },
    "macchiato": {
        "name": "Catppuccin Macchiato",
        "light": False,
        "chromaStyle": "catppuccin-macchiato",
        "rosewater": "#f4dbd6",
        "flamingo": "#f0c6c6",
        "pink": "#f5bde6",
        "mauve": "#c6a0f6",
        "red": "#ed8796",
        "maroon": "#ee99a0",
        "peach": "#f5a97f",
        "yellow": "#eed49f",
        "green": "#a6da95",
        "teal": "#8bd5ca",
        "sky": "#91d7e3",
        "sapphire": "#7dc4e4",
        "blue": "#8aadf4",
        "lavender": "#b7bdf8",
        "text": "#cad3f5",
        "subtext1": "#b8c0e0",
        "subtext0": "#a5adcb",
        "overlay2": "#939ab7",
        "overlay1": "#8087a2",
        "overlay0": "#6e738d",
        "surface2": "#5b6078",
        "surface1": "#494d64",
        "surface0": "#363a4f",
        "base": "#24273a",
        "mantle": "#1e2030",
        "crust": "#181926",
    },
    "mocha": {
        "name": "Catppuccin Mocha",
        "light": False,
        "chromaStyle": "catppuccin-mocha",
        "rosewater": "#f5e0dc",
        "flamingo": "#f2cdcd",
        "pink": "#f5c2e7",
        "mauve": "#cba6f7",
        "red": "#f38ba8",
        "maroon": "#eba0ac",
        "peach": "#fab387",
        "yellow": "#f9e2af",
        "green": "#a6e3a1",
        "teal": "#94e2d5",
        "sky": "#89dceb",
        "sapphire": "#74c7ec",
        "blue": "#89b4fa",
        "lavender": "#b4befe",
        "text": "#cdd6f4",
        "subtext1": "#bac2de",
        "subtext0": "#a6adc8",
        "overlay2": "#9399b2",
        "overlay1": "#7f849c",
        "overlay0": "#6c7086",
        "surface2": "#585b70",
        "surface1": "#45475a",
        "surface0": "#313244",
        "base": "#1e1e2e",
        "mantle": "#181825",
        "crust": "#11111b",
    },
}


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def blend(fg_hex: str, bg_hex: str, alpha: float) -> str:
    fr, fg, fb = hex_to_rgb(fg_hex)
    br, bg, bb = hex_to_rgb(bg_hex)
    r = round(fr * alpha + br * (1.0 - alpha))
    g = round(fg * alpha + bg * (1.0 - alpha))
    b = round(fb * alpha + bb * (1.0 - alpha))
    return f"#{r:02x}{g:02x}{b:02x}"


def build_theme(p: dict[str, str | bool]) -> dict:
    is_light = bool(p["light"])
    base = str(p["base"])
    return {
        "name": p["name"],
        "light": is_light,
        "paintScreen": False,
        "cursor": p["rosewater"],
        "chromaStyle": p["chromaStyle"],
        "colors": {
            "bg": base,
            "fg": p["text"],
            "accent": p["mauve"],
            "border": p["overlay0"],
            "userFg": p["mauve"],
            "agentFg": p["green"],
            "addFg": p["green"],
            "addBg": blend(str(p["green"]), base, 0.14 if is_light else 0.16),
            "addWordBg": blend(str(p["green"]), base, 0.28 if is_light else 0.32),
            "removeFg": p["red"],
            "removeBg": blend(str(p["red"]), base, 0.12 if is_light else 0.16),
            "removeWordBg": blend(str(p["red"]), base, 0.26 if is_light else 0.32),
            "lineNumFg": p["overlay1"] if is_light else p["overlay0"],
            "toolFg": p["mauve"],
            "taskFg": p["mauve"] if is_light else p["lavender"],
            "errorFg": p["red"],
            "warningFg": p["peach"] if is_light else p["yellow"],
            "linkFg": p["blue"],
            "mutedFg": p["subtext1"] if is_light else p["subtext0"],
            "dimFg": p["overlay2"] if is_light else p["overlay1"],
            "hoverBg": p["mantle"] if is_light else p["surface0"],
            "searchBg": blend(str(p["mauve"]), base, 0.18 if is_light else 0.24),
            "searchActiveBg": blend(str(p["peach"]), base, 0.32 if is_light else 0.38),
        },
        "code": {
            "keyword": p["mauve"],
            "string": p["green"],
            "comment": p["overlay2"],
            "number": p["peach"],
            "type": p["yellow"],
            "func": p["blue"],
            "atom": p["peach"],
            "variable": p["text"],
            "builtin": p["maroon"],
            "operator": p["sky"],
            "meta": p["pink"],
            "property": p["lavender"],
            "tag": p["teal"],
        },
    }


def main() -> None:
    out_dir = Path(__file__).resolve().parent.parent / "themes"
    out_dir.mkdir(parents=True, exist_ok=True)
    for slug, palette in PALETTES.items():
        theme = build_theme(palette)
        target = out_dir / f"catppuccin-{slug}.json"
        target.write_text(json.dumps(theme, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {target}")


if __name__ == "__main__":
    main()
