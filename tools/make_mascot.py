"""Write assets/mascot.json and assets/icon.svg: a neutral sound-wave badge.

mascot.json maps four moods (ok, think, listen, calm) to [viewBox, svg content].
Colours come from the ec-* classes in src/app.html, so the badge follows the language and theme.
"""
import json
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
DISC = '<circle class="ec-o" cx="50" cy="50" r="46"/><circle class="ec-b" cx="50" cy="50" r="41"/>'


def bars(cx, heights, w=7, gap=5):
    x = cx - (len(heights) * w + (len(heights) - 1) * gap) / 2
    out = ""
    for i, h in enumerate(heights):
        out += f'<rect class="ec-bar ec-d{i}" x="{x:g}" y="{50 - h / 2:g}" width="{w}" height="{h}" rx="{w / 2:g}" style="fill:#fff"/>'
        x += w + gap
    return out


def arc(r, i):
    return "".join(
        f'<path class="ec-arc ec-d{i}" style="fill:none;stroke:var(--acc)" stroke-width="4" stroke-linecap="round" '
        f'd="M{50 + s * r * .87:.1f} {50 - r * .5:.1f}A{r} {r} 0 0 {1 if s > 0 else 0} {50 + s * r * .87:.1f} {50 + r * .5:.1f}"/>'
        for s in (-1, 1))


def dot(x, i):
    return f'<circle class="ec-bar ec-d{i}" cx="{x}" cy="50" r="6" style="fill:#fff"/>'


def star(x, y, r):
    return f'<path class="ec-g ec-spk" d="M{x} {y - r}Q{x} {y} {x + r} {y}Q{x} {y} {x} {y + r}Q{x} {y} {x - r} {y}Q{x} {y} {x} {y - r}Z"/>'


CHECK = '<path fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" d="M31 52l13 13 26-29"/>'
WAVE = (14, 30, 46, 30, 14)
moods = {
    "calm": [[0, 0, 100, 100], DISC + bars(50, WAVE)],
    "listen": [[-22, 0, 144, 100], DISC + bars(50, (24, 44, 56, 44, 24)) + arc(56, 1) + arc(66, 2)],
    "think": [[0, 0, 100, 100], DISC + dot(30, 0) + dot(50, 1) + dot(70, 2)],
    "ok": [[-14, -8, 128, 112], DISC + CHECK + star(100, 8, 13) + star(-3, 20, 9) + star(106, 84, 8)],
}
ASSETS.mkdir(exist_ok=True)
(ASSETS / "mascot.json").write_text(json.dumps(moods, indent=1) + "\n", encoding="utf-8")
icon = bars(50, WAVE).replace('class="ec-bar ec-d', 'data-i="').replace('style="fill:#fff"', 'fill="#fff"')
(ASSETS / "icon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#1B6341"/>'
    + icon + "</svg>\n", encoding="utf-8")
