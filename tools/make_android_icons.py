"""Render the Android launcher icons and splash screens from assets/icon.svg.

Needs: pip install playwright && playwright install chromium
"""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "mobile/android/app/src/main/res"
svg = (ROOT / "assets/icon.svg").read_text(encoding="utf-8").strip()
glyph = re.sub(r"<rect width.*?/>", "", svg, count=1)  # bars only
bars_green = glyph.replace('fill="#fff"', 'fill="#1B6341"')
SPLASH = {"drawable": (480, 320), "drawable-land-mdpi": (480, 320), "drawable-land-hdpi": (800, 480),
          "drawable-land-xhdpi": (1280, 720), "drawable-land-xxhdpi": (1600, 960), "drawable-land-xxxhdpi": (1920, 1280),
          "drawable-port-mdpi": (320, 480), "drawable-port-hdpi": (480, 800), "drawable-port-xhdpi": (720, 1280),
          "drawable-port-xxhdpi": (960, 1600), "drawable-port-xxxhdpi": (1280, 1920)}

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    def shot(path, w, h, bg, size, art, radius="0"):
        path.parent.mkdir(parents=True, exist_ok=True)
        page.set_viewport_size({"width": w, "height": h})
        page.set_content(f'<style>*{{margin:0}}svg{{display:block;width:100%}}</style><div style="width:{w}px;height:{h}px;background:{bg};'
                         f'border-radius:{radius};overflow:hidden;display:grid;place-items:center"><div style="width:{size}px">{art}</div></div>')
        page.screenshot(path=str(path), omit_background=True)

    for name, k in {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}.items():
        s, f = int(48 * k), int(108 * k)
        shot(RES / f"mipmap-{name}/ic_launcher.png", s, s, "transparent", s, svg)
        shot(RES / f"mipmap-{name}/ic_launcher_round.png", s, s, "#1B6341", int(s * .9), glyph, "50%")
        shot(RES / f"mipmap-{name}/ic_launcher_foreground.png", f, f, "transparent", int(f * .62), glyph)
    for folder, (w, h) in SPLASH.items():
        shot(RES / folder / "splash.png", w, h, "#F7F5F0", int(min(w, h) * .3), bars_green)
    browser.close()
print("icons and splash screens written")
