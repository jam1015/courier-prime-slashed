#!/usr/bin/env -S fontforge -script
"""Generate Courier Prime Slashed: Courier Prime with the font's own `/`
glyph overlaid on the zero, clipped to the zero's outer outline, so `0` is
distinguishable from `O`.

Run with:  fontforge -script build.py /path/to/CourierPrime/fonts/ttf

The source directory is a checkout of
https://github.com/quoteunquoteapps/CourierPrime (fonts/ttf). Upstream TTFs
are deliberately not vendored here: this repo lives in a fontconfig-scanned
directory and every .ttf in it gets installed.
"""
import os
import sys

import fontforge

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
FAMILY = "Courier Prime Slashed"

VARIANTS = [
    # (source file,                 style label,   weight)
    ("CourierPrime-Regular.ttf",    "Regular",     "Regular"),
    ("CourierPrime-Bold.ttf",       "Bold",        "Bold"),
    ("CourierPrime-Italic.ttf",     "Italic",      "Regular"),
    ("CourierPrime-BoldItalic.ttf", "Bold Italic", "Bold"),
]


def outer_contour(layer):
    def area(c):
        b = c.boundingBox()
        return (b[2] - b[0]) * (b[3] - b[1])
    return max(layer, key=area).dup()


def slash_zero(font):
    zero = font["zero"]
    # zero and slash share the same advance width (monospace), so their
    # coordinates line up without translation.
    clip = fontforge.layer()
    clip.is_quadratic = zero.foreground.is_quadratic
    clip += outer_contour(zero.foreground)
    clip += font["slash"].foreground.dup()
    clip.correctDirection()
    clip.intersect()          # slash ∩ filled outer oval

    merged = zero.foreground.dup()
    merged += clip
    merged.removeOverlap()    # fuse into a single outline
    zero.foreground = merged
    zero.correctDirection()
    zero.round()


def build(src_dir, src, style_label, weight):
    font = fontforge.open(os.path.join(src_dir, src))

    suffix = style_label.replace(" ", "")
    fontname_base = FAMILY.replace(" ", "")
    font.familyname = FAMILY
    font.fontname = f"{fontname_base}-{suffix}"
    font.fullname = f"{FAMILY} {style_label}"
    font.weight = weight
    font.os2_weight = 700 if weight == "Bold" else 400

    font.sfnt_names = tuple(
        n for n in font.sfnt_names
        if n[1] not in ("Preferred Family", "Preferred Styles",
                        "WWS Family", "WWS Subfamily")
    )
    font.appendSFNTName("English (US)", "Family", FAMILY)
    font.appendSFNTName("English (US)", "SubFamily", style_label)
    font.appendSFNTName("English (US)", "Fullname", f"{FAMILY} {style_label}")
    font.appendSFNTName("English (US)", "PostScriptName", font.fontname)
    font.appendSFNTName("English (US)", "UniqueID", f"{font.fullname} 1.0")

    slash_zero(font)

    out = os.path.join(OUT_DIR, f"{fontname_base}-{suffix}.ttf")
    font.generate(out)
    font.close()
    print(f"wrote {out}")


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: fontforge -script build.py /path/to/CourierPrime/fonts/ttf")
    for src, style, weight in VARIANTS:
        build(sys.argv[1], src, style, weight)


if __name__ == "__main__":
    main()
