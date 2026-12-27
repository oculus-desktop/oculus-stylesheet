#!/usr/bin/env python3
"""Every Tokyo variant, in both styles, keeps its text readable (WCAG AA, 4.5:1).

Usage: tokyo-contrast.py BUILD_DIR"""

import glob
import os
import re
import sys


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    channels = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def ratio(a, b):
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def colors(path):
    """The first definition of each color after _tokyo.scss's, which is the one without high contrast."""
    with open(path, encoding="utf-8") as handle:
        css = handle.read().split("@media (prefers-contrast")[0]

    names = {}
    for name, value in re.findall(r"@define-color (\w+) ([^;]+);", css):
        value = {"white": "#ffffff", "black": "#000000"}.get(value, value)
        if re.fullmatch(r"#[0-9a-fA-F]{6}", value):
            names[name] = value
    return names


def main():
    files = sorted(glob.glob(os.path.join(sys.argv[1], "**", "*-tokyo*.css"), recursive=True))
    if len(files) != 22:
        sys.exit(f"expected 11 accents in two styles, found {len(files)} files")

    failures = []
    for path in files:
        c = colors(path)
        pairs = [(text, surface) for text in ("fg_color", "tokyo_dim", "accent_color")
                 for surface in ("tokyo_page", "tokyo_card")]
        pairs += [("fg_color", "tokyo_side"), ("tokyo_dim", "tokyo_side"), ("fg_color", "selected_bg_color"),
                  ("tokyo_on_accent", "accent_color")]
        for text, surface in pairs:
            found = ratio(c[text], c[surface])
            if found < 4.5:
                failures.append(f"{os.path.basename(path)}: {text} on {surface} is {found:.2f}")

    print("\n".join(failures) or f"{len(files)} stylesheets readable")
    sys.exit(1 if failures else 0)


main()
