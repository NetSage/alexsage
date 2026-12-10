#!/usr/bin/env python3
"""Build extra/alexsage-light.json from VS Code's Light+ theme (MIT).

Sets the code background to pale vellum and darkens any token colour that
falls under WCAG AA (4.5:1) on it, keeping its hue. Run from the repo root:

  curl -fsSLO https://raw.githubusercontent.com/shikijs/textmate-grammars-themes/main/packages/tm-themes/themes/light-plus.json
  python3 extra/make-light-theme.py light-plus.json
"""
import colorsys, json, re, sys

BG = "#fbf6ea"   # vellum: a lighter tint of the page's parchment
FG = "#2a2118"   # the site's ink
MIN = 4.6        # a little headroom over 4.5

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + 0.05) / (b + 0.05)

def fix(h):
    h = h.upper()
    if len(h) != 7 or ratio(h, BG) >= MIN:
        return h
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    hh, l, s = colorsys.rgb_to_hls(r, g, b)
    while ratio(h, BG) < MIN:
        l -= 0.005
        r, g, b = colorsys.hls_to_rgb(hh, l, s)
        h = "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))
    return h

theme = json.load(open(sys.argv[1]))
theme["name"] = "alexsage-light"
theme["displayName"] = "alexsage light (from Light+)"
theme["colors"] = {"editor.background": BG, "editor.foreground": FG}
theme.pop("semanticTokenColors", None)
theme.pop("semanticHighlighting", None)
changed = {}
for rule in theme["tokenColors"]:
    st = rule.get("settings", {})
    fg = st.get("foreground")
    if fg and re.fullmatch(r"#[0-9A-Fa-f]{6}", fg):
        new = fix(fg)
        if new != fg.upper():
            changed[fg.upper()] = new
        st["foreground"] = new
json.dump(theme, open("extra/alexsage-light.json", "w"), indent=2)
for old, new in sorted(changed.items()):
    print(f"{old} -> {new}  ({ratio(old, BG):.2f} -> {ratio(new, BG):.2f})")
