"""Browser test: every screen, three languages, light and dark, phone and desktop.

    pip install playwright && playwright install chromium
    python build.py && python tests/test_app.py
"""
import csv
import functools
import re
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SCREENS = {
    "dz": ["home", "path", "explore", "me", "lex", "ab", "abl", "ser", "vb", "hw", "map", "ask", "th", "read", "jr", "gram"],
    "it": ["home", "path", "explore", "me", "lex", "read", "jr", "gram", "conj", "dic", "sc", "th"],
}
SCREENS["en"] = SCREENS["it"]
fails = []


def check(ok, label):
    if not ok:
        fails.append(label)
        print("FAIL", label)


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "dist")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{srv.server_port}/"


def new_page(browser, url, hour, size, init=""):
    ctx = browser.new_context(viewport=size, accept_downloads=True)
    page = ctx.new_page()
    page.errors, page.outside = [], []
    page.on("pageerror", lambda e: page.errors.append(str(e)))
    page.on("console", lambda m: page.errors.append(m.text) if m.type == "error" else None)
    page.on("request", lambda r: page.outside.append(r.url) if not r.url.startswith((url, "data:", "blob:")) else None)
    # test hook: evaluate code inside the app's own scope
    page.route(url, lambda r: r.fulfill(content_type="text/html; charset=utf-8", body=(ROOT / "dist/index.html").read_text(
        encoding="utf-8").replace("build();render();\nif(NAT)", "build();render();window.__ev=s=>eval(s);\nif(NAT)")))
    page.add_init_script(f"Date.prototype.getHours=()=>{hour};" + init)
    page.goto(url)
    page.wait_for_timeout(1600)
    return page


def ev(page, code):
    return page.evaluate("s=>{const r=window.__ev(s);return r===undefined||typeof r==='object'?null:r}", code)


def main():
    words = list(csv.DictReader(open(ROOT / "data/darija_constantine.csv", encoding="utf-8")))
    url = serve()
    with sync_playwright() as p:
        b = p.chromium.launch()
        for hour, size in ((12, {"width": 390, "height": 844}), (22, {"width": 1280, "height": 800})):
            pg = new_page(b, url, hour, size)
            tag = f"{size['width']}px/{hour}h"
            check(pg.locator(".onb").count() == 1, f"{tag} welcome screen")
            pg.click(".onb [data-act=ob2]")
            check(ev(pg, "W.dz.length") == len(words), f"{tag} the app holds exactly the published list")
            for screen, wanted in (("home", f"sur {len(words)} confirmés"), ("path", f"{len(words)} confirmés"),
                                   ("map", f"{len(words)} mots confirmés"), ("hw", f"/ {len(words)} mots")):
                ev(pg, f"S.lang='dz';accent();go('{screen}')")
                check(wanted in pg.inner_text("#app"), f"{tag} {screen} shows {len(words)} words")
            readme = (ROOT / "README.md").read_text(encoding="utf-8")
            check(f"{len(words)} entries" in readme, "README shows the same number")
            for lang, screens in SCREENS.items():
                ev(pg, f"S.lang='{lang}';accent();go('home')")
                for s in screens:
                    ev(pg, {"vb": "act('vbopen','dir')", "abl": "act('abopen','0')", "th": f"act('theme','{'daily' if lang == 'dz' else 'food'}')"}.get(s, f"go('{s}')"))
                    pg.wait_for_timeout(30)
                    text = pg.inner_text("#app")
                    check(len(text) > 60, f"{tag} {lang}/{s} has content")
                    check(not re.search(r"Claude|artifact|undefined|\bNaN\b|\[object|Facebook", text), f"{tag} {lang}/{s}: " + str(re.findall(r".{0,30}(?:Claude|artifact|undefined|\bNaN\b|\[object|Facebook).{0,30}", text)[:2]))
                    check(pg.evaluate("document.documentElement.scrollWidth<=innerWidth"), f"{tag} {lang}/{s} no sideways scroll")
                ev(pg, "go('chat')")
                check(ev(pg, "tab") == "explore", f"{tag} {lang} conversation is not reachable")
                # one full session, answering everything right
                ev(pg, "startS('')")
                for _ in range(80):
                    if not ev(pg, "!!Q"):
                        break
                    ev(pg, "cur.q.f==='intro'?next():(answer(true,'x'),clearTimeout(timer),next())")
                check(ev(pg, "!!Q") is False and "Séance finie" in pg.inner_text("#app"), f"{tag} {lang} session ends")
                ev(pg, "startS('place')")
                for _ in range(80):
                    if not ev(pg, "!!Q"):
                        break
                    ev(pg, "answer(false,'');clearTimeout(timer);next()")
                check("Placement terminé" in pg.inner_text("#app"), f"{tag} {lang} placement test ends")
                for g in ("rush", "tf", "pairs", "surv", "rushx", "vbc" if lang == "dz" else "conj"):
                    ev(pg, f"startRush('{g}')")
                    pg.wait_for_timeout(120)
                    check(ev(pg, "!!R"), f"{tag} {lang} game {g}")
                    ev(pg, "act('rquit')")
                ev(pg, "startGrid(true)")
                check(ev(pg, "!!G"), f"{tag} {lang} word grid")
                ev(pg, "act('gquit')")
            for old in ("rp", "rpv"):
                check(pg.locator(f"[data-v={old}]").count() == 0, f"{tag} no real-post screen")
            # handwriting: draw, compare, judge yourself
            pg.evaluate("document.querySelectorAll('.ov').forEach(o=>o.remove())")  # celebration screen
            ev(pg, "S.lang='dz';accent();go('hw')")
            pg.wait_for_timeout(200)
            pg.locator("#hwcv").scroll_into_view_if_needed()
            box = pg.locator("#hwcv").bounding_box()
            pg.mouse.move(box["x"] + 200, box["y"] + 90)
            pg.mouse.down()
            pg.mouse.move(box["x"] + 120, box["y"] + 170, steps=8)
            pg.mouse.up()
            check(pg.inner_text("#hwgo") == "Comparer", f"{tag} handwriting offers a comparison")
            pg.click("#hwgo")
            check("Compare avec le modèle" in pg.inner_text("#hwfb"), f"{tag} handwriting shows the model")
            pg.click("#hwok")
            check("C’est juste" in pg.inner_text("#hwfb"), f"{tag} handwriting result")
            # journal without correction
            ev(pg, "S.lang='it';accent();go('jr')")
            pg.fill("#jri", "Oggi ho mangiato una pizza.")
            pg.click("[data-act=jsend]")
            check("Entrée enregistrée" in pg.inner_text("#app"), f"{tag} journal keeps the text")
            # backup and restore, reload, own words
            ev(pg, "go('me')")
            pg.click("[data-act=exp]")
            check('"v":3' in pg.input_value("#bk"), f"{tag} progress export")
            with pg.expect_download() as d:
                ev(pg, "act('recapimg')")
            check(d.value.suggested_filename == "gray-semaine.png", f"{tag} weekly image download")
            pg.reload()
            pg.wait_for_timeout(1600)
            check(pg.locator(".onb").count() == 0, f"{tag} progress survives a reload")
            check(pg.evaluate("document.fonts.check('700 20px Fraunces')&&[...document.fonts].some(f=>f.status==='loaded')"), f"{tag} local fonts")
            check(not pg.outside, f"{tag} no outside request: {pg.outside[:3]}")
            check(not pg.errors, f"{tag} no error: {pg.errors[:3]}")
            pg.context.close()
        # inside claude.ai the optional features come back
        fake = "window.claude={use:async n=>{if(n!=='sample')return null;const f=async()=>({text:'ok'});f.json=async()=>({reply:'Ciao!',fr:'Salut !',fix:'',cat:'',words:[]});f.limits=async()=>({images:true});return f}};"
        pg = new_page(b, url, 12, {"width": 390, "height": 844}, fake)
        pg.click(".onb [data-act=ob2]")
        ev(pg, "S.lang='it';go('explore')")
        check("Converser" in pg.inner_text("#app"), "conversation shown when available")
        ev(pg, "go('chat');act('ctopic','Libre')")
        pg.wait_for_timeout(200)
        check("Ciao!" in pg.inner_text("#app"), "conversation answers when available")
        check(not pg.errors, f"optional features: {pg.errors[:3]}")
        b.close()
    print("FAILED: %d" % len(fails) if fails else "All checks passed")
    sys.exit(bool(fails))


if __name__ == "__main__":
    main()
