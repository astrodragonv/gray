#!/usr/bin/env python3
"""Build Gray: src/app.html + data/ + assets/ -> dist/ (static site, works offline).

    python build.py            # build dist/
    python build.py --mobile   # also copy the build to mobile/www for Capacitor

Only the Python standard library is needed.
"""
import csv
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def script_json(value):
    """JSON that is safe inside a <script> element."""
    text = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return text.replace("<", "\\u003c")


def load_darija():
    """Read the word list. Row order is learning order (most common first)."""
    entries, seen = [], set()
    with open(ROOT / "data" / "darija_constantine.csv", encoding="utf-8", newline="") as f:
        for n, row in enumerate(csv.DictReader(f), start=2):
            for key in ("id", "arabizi", "arabic", "french"):
                if not (row[key] or "").strip():
                    sys.exit(f"darija_constantine.csv, line {n}: '{key}' is empty")
            if row["id"] in seen:
                sys.exit(f"darija_constantine.csv, line {n}: duplicate id {row['id']}")
            seen.add(row["id"])
            entries.append({
                "id": row["id"], "w": row["arabizi"], "ar": row["arabic"], "fr": row["french"],
                "ty": row["type"], "thr": row["theme"],
                "v": [v for v in row["variants"].split("|") if v],
                "s": "c",  # confirmed
            })
    return entries


def main():
    read = lambda *p: (ROOT.joinpath(*p)).read_text(encoding="utf-8")
    courses = {lang: json.loads(read("data", f"{lang}.json")) for lang in ("it", "en")}
    parts = {
        "__DATA__": {"w": {k: c["words"] for k, c in courses.items()},
                     "s": {k: c["sentences"] for k, c in courses.items()}},
        "__DZB__": load_darija(),
        "__FREQ__": {k: " ".join(read("data", f"frequency_{k}.txt").split()) for k in courses},
        "__MASCOT__": json.loads(read("assets", "mascot.json")),
    }
    html = read("src", "app.html")
    for marker, value in parts.items():
        if html.count(marker) != 1:
            sys.exit(f"src/app.html must contain {marker} exactly once")
        html = html.replace(marker, script_json(value))

    dist = ROOT / "dist"
    shutil.rmtree(dist, ignore_errors=True)
    dist.mkdir()
    (dist / "index.html").write_text(html, encoding="utf-8", newline="\n")
    shutil.copy(ROOT / "assets" / "icon.svg", dist / "icon.svg")
    shutil.copytree(ROOT / "fonts", dist / "fonts")
    for notice in (ROOT / "LICENSES").glob("OFL-*.txt"):  # the font licence must travel with the fonts
        shutil.copy(notice, dist / "fonts" / notice.name)
    print(f"dist/index.html: {len(html) // 1024} KB, {len(parts['__DZB__'])} darija entries")

    if "--mobile" in sys.argv[1:]:
        www = ROOT / "mobile" / "www"
        shutil.rmtree(www, ignore_errors=True)
        shutil.copytree(dist, www)
        print("mobile/www updated")


if __name__ == "__main__":
    main()
