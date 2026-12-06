"""Build the static site into dist/ from the text files in content/.

Usage:
    python build.py
"""

import re
import shutil
from pathlib import Path

import yaml
from PIL import Image, ImageOps
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup, escape

ROOT = Path(__file__).parent
DIST = ROOT / "dist"

MAX_PHOTO = 1600     # longest side for photos, in px
HEADSHOT_WIDTH = 480  # headshot shows at 160px; 3x keeps it sharp on high-DPI screens

PAGES = [
    # (template, output file, content file)
    ("home.html", "index.html", "home.yaml"),
    ("beliefs.html", "beliefs.html", "beliefs.yaml"),
    ("about.html", "about.html", "about.yaml"),
    ("runs.html", "runs.html", "runs.yaml"),
]


def load_yaml(name):
    with open(ROOT / "content" / name, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def links(text):
    """Turn [text](url) in content into links. External links open in a new tab."""
    def repl(m):
        label, url = m.group(1), m.group(2)
        new_tab = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
        return f'<a href="{url}"{new_tab}>{label}</a>'
    return Markup(re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", repl, str(escape(text))))


def copy_images(headshot):
    """Copy images/ to dist/images/, shrinking big photos so they load fast and render sharp."""
    out_dir = DIST / "images"
    out_dir.mkdir()
    for src in (ROOT / "images").iterdir():
        dst = out_dir / src.name
        if src.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            shutil.copy(src, dst)
            continue
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            if f"images/{src.name}" == headshot:
                im.thumbnail((HEADSHOT_WIDTH, HEADSHOT_WIDTH * 10), Image.LANCZOS)
            else:
                im.thumbnail((MAX_PHOTO, MAX_PHOTO), Image.LANCZOS)
            if src.suffix.lower() in (".jpg", ".jpeg"):
                im.convert("RGB").save(dst, quality=85, optimize=True, progressive=True)
            else:
                im.save(dst, optimize=True)


def main():
    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=True)
    env.filters["links"] = links
    site = load_yaml("site.yaml")

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()

    for template, out, content in PAGES:
        html = env.get_template(template).render(site=site, current=out, page=load_yaml(content))
        (DIST / out).write_text(html, encoding="utf-8")
        print(f"wrote dist/{out}")

    shutil.copy(ROOT / "static" / "style.css", DIST / "style.css")
    copy_images(load_yaml("home.yaml").get("headshot"))


if __name__ == "__main__":
    main()
