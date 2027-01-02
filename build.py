#!/usr/bin/env python3
"""Generate the Cascade Family Dental static site into ./site."""
from __future__ import annotations

import hashlib
import html
import json
import os
import posixpath
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image

import content

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
SRC = ROOT / "src"
SITE_ORIGIN = "https://cascadefamily.com"


def asset_version() -> str:
    """Stamp for local stylesheets and scripts.

    GitHub Pages caches those files for 600 seconds. The stamp is the short
    HEAD plus a hash of src/js, src/css, office hours, and the payment URL.
    Rebuilding after any of those change ships a new ?v= on every page, so
    there is no separate version number to bump.
    """
    try:
        head = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (subprocess.CalledProcessError, FileNotFoundError, OSError):
        head = "dev"
    digest = hashlib.sha1()
    digest.update(head.encode())
    for folder in (SRC / "js", SRC / "css"):
        for path in sorted(item for item in folder.rglob("*") if item.is_file()):
            digest.update(path.relative_to(ROOT).as_posix().encode())
            digest.update(path.read_bytes())
    digest.update(PAYMENT_PORTAL_URL.encode())
    digest.update(json.dumps(content.hours_windows(), separators=(",", ":")).encode())
    return f"{head}-{digest.hexdigest()[:8]}"


def versioned(ctx, path: str) -> str:
    return ctx.a(path) + "?v=" + ASSET_VERSION

# Empty on purpose. Do not print these. The public line tells people to call the office.
AFTER_HOURS_NUMBERS = {
    "payson": "",
    "spanish-fork": "",
    "springville": "",
}

# PAYMENT_PORTAL_URL
# Interim: CPTeller link from the current www.cascadefamily.com site.
# Replace this single constant with Open Dental's Payment Portal URL when it exists, then rebuild.
PAYMENT_PORTAL_URL = "https://secure.cpteller.com/terminal/portal/?op=1hR6iz21BJHF"
ASSET_VERSION = asset_version()

PHOTOS = {
    "lobby-03": "spanish-fork/spanish-fork-lobby-03.jpg",
    "lobby-01": "spanish-fork/spanish-fork-lobby-01.jpg",
    "lobby-02": "spanish-fork/spanish-fork-lobby-02.jpg",
    "reception-01": "spanish-fork/spanish-fork-reception-01.jpg",
    "operatory-01": "spanish-fork/spanish-fork-operatory-01.jpg",
    "hallway-01": "spanish-fork/spanish-fork-hallway-01.jpg",
    "pendants": "general/general-detail-pendants-01.jpg",
    "mirror": "general/general-detail-mirror-01.jpg",
}

def write_light_logo(src: Path, dest: Path) -> None:
    """Keep the gold leaf and recolor the white wordmark for Option B light view."""
    image = Image.open(src).convert("RGBA")
    pixels = image.load()
    width, height = image.size
    navy = (27, 42, 58)
    cream = (248, 243, 235)
    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            if a == 0:
                continue
            if r >= 200 and g >= 200 and b >= 200:
                pixels[x, y] = (navy[0], navy[1], navy[2], a)
            elif r >= 170 and g >= 170 and b >= 170 and abs(r - g) < 18 and abs(g - b) < 18:
                t = (r + g + b) / 3 / 255
                pixels[x, y] = (
                    int(navy[0] * t + cream[0] * (1 - t)),
                    int(navy[1] * t + cream[1] * (1 - t)),
                    int(navy[2] * t + cream[2] * (1 - t)),
                    a,
                )
    image.save(dest, optimize=True)


def materials_dir() -> Path:
    raw = os.environ.get("CASCADE_MATERIALS", "").strip()
    if not raw:
        raise SystemExit("Set CASCADE_MATERIALS to the folder of fonts, logos, and PDFs.")
    return Path(raw)


def pdf_sources() -> dict[str, Path]:
    folder = materials_dir() / "portal-new"
    return {
        "AboutYourBraces.pdf": folder / "AboutYourBraces.pdf",
        "DentureCleaning.pdf": folder / "DentureCleaning.pdf",
        "ExtractionPostOpInstructionsSpanish.pdf": folder / "ExtractionPostOpInstructionsSpanish.pdf",
        "PerioPostOpInstuctions.pdf": folder / "PerioPostOpInstuctions.pdf",
        "TakeHomeBleachingInstructions.pdf": folder / "TakeHomeBleachingInstructions.pdf",
    }


FLUORIDE_PDF = ROOT / "assets" / "WaterFluoridationLevelsUtah.pdf"
FLUORIDE_PDF_SITE = SITE / "images" / "WaterFluoridationLevelsUtah.pdf"


def copy_fluoride_pdf() -> None:
    """Publish the Utah water list and ADA dose table at the old patient-site URL."""
    if not FLUORIDE_PDF.is_file():
        raise SystemExit(f"Missing PDF: {FLUORIDE_PDF}")
    data = FLUORIDE_PDF.read_bytes()
    if not data.startswith(b"%PDF"):
        raise SystemExit(f"Fluoride file is not a PDF: {FLUORIDE_PDF}")
    FLUORIDE_PDF_SITE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(FLUORIDE_PDF, FLUORIDE_PDF_SITE)
    published = FLUORIDE_PDF_SITE.read_bytes()
    if not published.startswith(b"%PDF"):
        raise SystemExit(f"Published fluoride file is not a PDF: {FLUORIDE_PDF_SITE}")

PHOTO_META = {}


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def url_to_file(url: str) -> str:
    path = url[1:] if url.startswith("/") else url
    if path == "" or path.endswith("/"):
        path += "index.html"
    return path


def rel_url(from_file: str, url: str) -> str:
    if url.startswith(("http://", "https://", "tel:", "mailto:", "#")):
        return url
    target = url_to_file(url)
    from_dir = posixpath.dirname(from_file)
    rel = posixpath.relpath(target, from_dir if from_dir else ".")
    return rel


class Ctx:
    def __init__(self, lang: str, outfile: str):
        self.lang = lang
        self.outfile = outfile

    def a(self, url: str) -> str:
        return rel_url(self.outfile, url)

    def t(self, key: str) -> str:
        return content.UI[self.lang][key]

    def img(self, key: str, sizes: str, eager: bool = False) -> str:
        meta = PHOTO_META[key]
        alt = content.ALTS[key][self.lang]
        srcset = ", ".join(
            f"{self.a('/assets/photos/' + name)} {width}w" for width, name in meta["srcset"]
        )
        webp_srcset = ", ".join(
            f"{self.a('/assets/photos/' + Path(name).with_suffix('.webp').as_posix())} {width}w"
            for width, name in meta["srcset"]
        )
        loading = "eager" if eager else "lazy"
        extra = ' fetchpriority="high"' if eager else ""
        return (
            f'<picture><source type="image/webp" srcset="{webp_srcset}" sizes="{sizes}">'
            f'<img src="{self.a("/assets/photos/" + meta["src"])}" srcset="{srcset}" '
            f'sizes="{sizes}" alt="{esc(alt)}" width="{meta["w"]}" height="{meta["h"]}" '
            f'loading="{loading}" decoding="async"{extra}></picture>'
        )

    def hero_slide_img(self, src: str, alt: str) -> str:
        path = src.split("?")[0]
        stem_path = path.rsplit(".", 1)[0]
        folder = posixpath.dirname(path)
        base = posixpath.basename(stem_path)
        # Office photos are stored as name-width.jpg. Other slides keep one file.
        widths = []
        if "/assets/photos/" in path:
            prefix = base.rsplit("-", 1)[0]
            for width in (480, 768, 1100, 1333, 1600, 2000):
                candidate = SITE / "assets/photos" / f"{prefix}-{width}.jpg"
                if candidate.is_file() or (ROOT / "site/assets/photos" / f"{prefix}-{width}.jpg").is_file():
                    widths.append(width)
            if not widths:
                widths = [int(base.rsplit("-", 1)[-1])] if base.rsplit("-", 1)[-1].isdigit() else []
            jpg_srcset = ", ".join(
                f"{self.a(f'/assets/photos/{prefix}-{width}.jpg')} {width}w" for width in widths
            )
            webp_srcset = ", ".join(
                f"{self.a(f'/assets/photos/{prefix}-{width}.webp')} {width}w" for width in widths
            )
            fallback = (
                self.a(f"/assets/photos/{prefix}-{widths[-1]}.webp")
                if widths
                else self.a(path)
            )
            sizes = "(max-width: 900px) 100vw, 50vw"
            return (
                f'<picture><source type="image/webp" srcset="{webp_srcset}" sizes="{sizes}">'
                f'<img class="hero-photo" src="{fallback}" srcset="{webp_srcset}" sizes="{sizes}" '
                f'alt="{esc(alt)}" width="1800" height="1200" loading="lazy" decoding="async"></picture>'
            )
        webp = self.a(stem_path + ".webp")
        return (
            f'<picture><source type="image/webp" srcset="{webp}">'
            f'<img class="hero-photo" src="{webp}" alt="{esc(alt)}" '
            f'width="1800" height="1200" loading="lazy" decoding="async"></picture>'
        )

    def file(self, name: str) -> str:
        return self.a(f"/files/{name}")

    def hours(self) -> str:
        return hours_table(self)

    def office_hours(self, office) -> str:
        return hours_table(self, office["id"])

    def calls(self) -> str:
        return call_links(self)

    def placeholder(self, office_name: str) -> str:
        return placeholder(self, office_name)

    def figure(self, key: str, sizes: str, eager: bool = False) -> str:
        return figure(self, key, sizes, eager=eager)


def prepare_assets() -> None:
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "assets/css").mkdir(parents=True)
    (SITE / "assets/js").mkdir(parents=True)
    (SITE / "assets/fonts").mkdir(parents=True)
    (SITE / "assets/photos").mkdir(parents=True)
    (SITE / "files").mkdir(parents=True)
    shutil.copy(SRC / "css/site.css", SITE / "assets/css/site.css")
    shutil.copy(SRC / "css/forms.css", SITE / "assets/css/forms.css")
    forms_src = ROOT / "assets" / "forms"
    if forms_src.is_dir():
        shutil.copytree(forms_src, SITE / "assets" / "forms")
    shutil.copy(SRC / "js/site.js", SITE / "assets/js/site.js")
    windows = content.hours_windows()
    (SITE / "assets/js/office-hours.js").write_text(
        "var OFFICE_HOURS = " + json.dumps(windows, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    shutil.copy(SRC / "js/chat-config.js", SITE / "assets/js/chat-config.js")
    shutil.copy(SRC / "js/ask.js", SITE / "assets/js/ask.js")
    shutil.copy(SRC / "js/form-preview-map.js", SITE / "assets/js/form-preview-map.js")
    shutil.copy(SRC / "js/form-guide.js", SITE / "assets/js/form-guide.js")
    shutil.copy(SRC / "css/np-prototype.css", SITE / "assets/css/np-prototype.css")
    shutil.copy(SRC / "js/np-prototype.js", SITE / "assets/js/np-prototype.js")
    (SITE / "assets/js/payment.js").write_text(
        "// PAYMENT_PORTAL_URL\n"
        "// Interim processor: CPTeller, the payment link published on www.cascadefamily.com.\n"
        "// Replace this one string with Open Dental's Payment Portal URL when it exists.\n"
        f'var PAYMENT_PORTAL_URL = "{PAYMENT_PORTAL_URL}";\n'
        'document.querySelectorAll("[data-payment-portal]").forEach(function (node) {\n'
        "  node.href = PAYMENT_PORTAL_URL;\n"
        "});\n",
        encoding="utf-8",
    )
    materials = materials_dir()
    font_src = materials / "cascade-homepage-concepts/c-dark/assets/fonts"
    garamond = materials / "cascade-mobile-forms/assets/fonts"
    for font in (ROOT / "assets" / "fonts").glob("*.woff2"):
        shutil.copy(font, SITE / "assets/fonts" / font.name)
    logo_dir = materials / "cascade-homepage-concepts/c-dark/assets/logos"
    shutil.copy(logo_dir / "w01.png", SITE / "assets/logo.png")
    shutil.copy(logo_dir / "leaf-crop-from-w02.png", SITE / "assets/leaf.png")
    write_light_logo(SITE / "assets/logo.png", SITE / "assets/logo-light.png")
    hero_photo = ROOT / "assets" / "hero-mother-daughter.jpg"
    if not hero_photo.is_file():
        raise SystemExit("Missing assets/hero-mother-daughter.jpg")
    shutil.copy(hero_photo, SITE / "assets" / "hero-mother-daughter.jpg")
    hero_dir = ROOT / "assets" / "hero"
    if hero_dir.is_dir():
        (SITE / "assets" / "hero").mkdir(parents=True, exist_ok=True)
        for slide in hero_dir.glob("*.jpg"):
            shutil.copy(slide, SITE / "assets" / "hero" / slide.name)
    hero = Image.open(hero_photo).convert("RGB")
    for width in (640, 960, 1400):
        copy = hero.copy()
        copy.thumbnail((width, 1600), Image.Resampling.LANCZOS)
        copy.save(SITE / "assets" / f"hero-{width}.webp", "WEBP", quality=78)
        copy.save(SITE / "assets" / f"hero-{width}.jpg", "JPEG", quality=82, optimize=True)
    og = hero.copy()
    og.thumbnail((1200, 1600), Image.Resampling.LANCZOS)
    width, height = og.size
    top = max(0, (height - 630) // 3)
    og.crop((0, top, width, min(height, top + 630))).save(SITE / "assets" / "og.jpg", "JPEG", quality=80, optimize=True)
    doctor_src = ROOT / "assets" / "doctors"
    if doctor_src.is_dir():
        doctor_dest = SITE / "assets" / "doctors"
        doctor_dest.mkdir(parents=True, exist_ok=True)
        for path in sorted(doctor_src.iterdir()):
            if path.is_file():
                shutil.copy(path, doctor_dest / path.name)
        # Grid portraits display at 96px. Keep biography feature photos full size.
        for path in sorted(doctor_dest.iterdir()):
            if path.suffix.lower() not in {".jpg", ".jpeg", ".webp"}:
                continue
            if path.stem == "jensen-family":
                continue
            image = Image.open(path).convert("RGB")
            image.thumbnail((192, 192), Image.Resampling.LANCZOS)
            if path.suffix.lower() == ".webp":
                image.save(path, "WEBP", quality=78, method=6)
            else:
                image.save(path, "JPEG", quality=82, optimize=True)
    video_src = ROOT / "assets" / "video"
    if video_src.is_dir():
        video_dest = SITE / "assets" / "video"
        video_dest.mkdir(parents=True, exist_ok=True)
        for path in sorted(video_src.iterdir()):
            if path.is_file():
                shutil.copy(path, video_dest / path.name)
    img_src = ROOT / "assets" / "img"
    if img_src.is_dir():
        img_dest = SITE / "assets" / "img"
        img_dest.mkdir(parents=True, exist_ok=True)
        for path in sorted(img_src.iterdir()):
            if path.is_file():
                shutil.copy(path, img_dest / path.name)
    smiles_src = ROOT / "assets" / "smiles"
    if smiles_src.is_dir():
        smiles_dest = SITE / "assets" / "smiles"
        smiles_dest.mkdir(parents=True, exist_ok=True)
        for path in sorted(smiles_src.iterdir()):
            if path.is_file():
                shutil.copy(path, smiles_dest / path.name)
    gallery_src = ROOT / "assets" / "gallery"
    if gallery_src.is_dir():
        gallery_dest = SITE / "assets" / "gallery"
        gallery_dest.mkdir(parents=True, exist_ok=True)
        for path in sorted(gallery_src.iterdir()):
            if path.is_file():
                shutil.copy(path, gallery_dest / path.name)
    leaf = Image.open(logo_dir / "leaf-crop-from-w02.png").convert("RGBA")
    leaf.resize((64, 55), Image.Resampling.LANCZOS).save(SITE / "assets/favicon.png")
    zip_root = Path("/tmp/office-photos")
    if not zip_root.exists():
        shutil.unpack_archive(
            "/home/ubuntu/.cursor/projects/workspace/uploads/office-photos-web_f6fa.zip",
            zip_root,
        )
    for key, rel in PHOTOS.items():
        src = zip_root / rel
        image = Image.open(src).convert("RGB")
        width, height = image.size
        widths = []
        for target in (480, 768, 1100, 1600, 2000):
            if target >= width:
                continue
            widths.append(target)
        widths.append(width)
        srcset = []
        for target in widths:
            ratio = target / width
            resized = image.resize((target, round(height * ratio)), Image.Resampling.LANCZOS)
            filename = f"{key}-{target}.jpg"
            resized.save(SITE / "assets/photos" / filename, "JPEG", quality=82, optimize=True)
            resized.save(SITE / "assets/photos" / f"{key}-{target}.webp", "WEBP", quality=78, method=6)
            srcset.append((target, filename))
        PHOTO_META[key] = {"w": width, "h": height, "src": srcset[-1][1], "srcset": srcset}
    office_src = ROOT / "assets" / "photos" / "office-google"
    office_dest = SITE / "assets/photos/office-google"
    office_dest.mkdir(parents=True, exist_ok=True)
    for key in (
        "payson-lobby",
        "payson-playroom",
        "payson-hallway",
        "springville-lobby",
        "springville-reception",
        "springville-operatory",
    ):
        src = office_src / f"{key}.jpg"
        if not src.is_file():
            raise SystemExit(f"Missing office Google photo: {src}")
        image = Image.open(src).convert("RGB")
        width, height = image.size
        srcset = []
        for target in (480, 768, 1100, 1600):
            if target > width:
                continue
            ratio = target / width
            resized = image.resize((target, round(height * ratio)), Image.Resampling.LANCZOS)
            filename = f"office-google/{key}-{target}.jpg"
            resized.save(SITE / "assets/photos" / filename, "JPEG", quality=82, optimize=True)
            resized.save(
                SITE / "assets/photos" / f"office-google/{key}-{target}.webp",
                "WEBP",
                quality=78,
                method=6,
            )
            srcset.append((target, filename))
        PHOTO_META[key] = {"w": width, "h": height, "src": srcset[-1][1], "srcset": srcset}
    for name, path in pdf_sources().items():
        if not path.exists():
            raise SystemExit(f"Missing PDF: {path}")
        shutil.copy(path, SITE / "files" / name)
    copy_fluoride_pdf()
    # Springville 2012 photos are intentionally not copied.
    write_webp_copies()


def write_webp_copies() -> None:
    folders = [
        SITE / "assets/photos",
        SITE / "assets/doctors",
        SITE / "assets/smiles",
        SITE / "assets/gallery",
        SITE / "assets/hero",
        SITE / "assets/img",
        SITE / "assets/video",
    ]
    for folder in folders:
        if not folder.is_dir():
            continue
        for path in sorted(folder.glob("*.jpg")):
            image = Image.open(path).convert("RGB")
            image.save(path.with_suffix(".webp"), "WEBP", quality=78, method=6)


def extract_form(filename: str, lang: str, ctx: Ctx) -> str:
    raw = (SRC / "forms" / filename).read_text(encoding="utf-8")
    raw = re.sub(r"<script[\s\S]*?</script>", "", raw, flags=re.I)
    raw = re.sub(r"<link[^>]*>", "", raw, flags=re.I)
    raw = re.sub(r'<div class="sample">[\s\S]*?</div>', "", raw)
    raw = re.sub(r"<header class=\"site\">[\s\S]*?</header>", "", raw)
    raw = re.sub(r"<footer class=\"site\">[\s\S]*?</footer>", "", raw)
    raw = re.sub(r'<nav class="crumbs"[\s\S]*?</nav>', "", raw)
    raw = re.sub(r'<a class="backhome"[\s\S]*?</a>', "", raw)
    raw = re.sub(r'<div id="toast"[\s\S]*?</div>', "", raw)
    match = re.search(r'<div class="wrap">([\s\S]*)</div>\s*</body>', raw)
    inner = match.group(1) if match else raw
    inner = re.sub(r"<h1 class=\"title\">[\s\S]*?</h1>", "", inner, count=1)
    inner = re.sub(r'\s+onsubmit="return false"', "", inner)
    mapping = content.FORM_LINKS[lang]
    if filename == "membership-plan.html":
        inner = inner.replace('data-next="thanks.html"', f'data-next="{ctx.a("/visit/forms/membership/done/")}"')
    def repl_href(match: re.Match) -> str:
        href = match.group(1)
        if href in mapping:
            return f'href="{ctx.a(mapping[href])}"'
        if href.startswith("http") or href.startswith("#"):
            return match.group(0)
        return f'href="{href}"'
    inner = re.sub(r'href="([^"]+)"', repl_href, inner)
    def repl_next(match: re.Match) -> str:
        target = match.group(1)
        if target in mapping:
            return f'data-next="{ctx.a(mapping[target])}"'
        return match.group(0)
    inner = re.sub(r'data-next="([^"]+)"', repl_next, inner)
    replacements = {
        "You're all set!": "Please bring this with you",
        "Thank you. We'll have everything ready before your visit, and we'll know your family by name.": content.UI["en"]["coming_form"],
        "Our front desk reviews your forms today. If we have a question, a real person will call you back.": "Nothing you type here is saved or sent to the office.",
        "SAMPLE confirmation page. Nothing was sent.": content.UI["en"]["coming_form"],
        "SAMPLE: this is a design preview. Nothing you type is saved or sent.": content.UI["en"]["coming_form"] + " Nothing you type is saved or sent.",
        "¡Todo listo!": "Traiga este formulario",
        "Gracias. Tendremos todo listo antes de su visita, y conoceremos a su familia por su nombre.": content.UI["es"]["coming_form"],
        "Nuestra recepción revisa sus formularios hoy. Si tenemos una pregunta, una persona real le devolverá la llamada.": "Lo que escriba aquí no se guarda ni se envía a la oficina.",
        "Página de confirmación de MUESTRA. No se envió nada.": content.UI["es"]["coming_form"],
    }
    for old, new in replacements.items():
        inner = inner.replace(old, new)
    banner = content.UI[lang]["coming_form"]
    return f'<div class="paper"><p class="coming">{esc(banner)}</p>{inner}</div>'


def hours_table(ctx: Ctx, office_id: str | None = None) -> str:
    if office_id:
        rows = content.hours_rows(office_id, ctx.lang)
        body = "".join(f"<tr><th scope=\"row\">{esc(day)}</th><td>{esc(hours)}</td></tr>" for day, hours in rows)
        return f'<table class="hours"><caption class="sr">{esc(ctx.t("hours_heading"))}</caption>{body}</table>'
    return content.hours_glance(ctx)


def call_links(ctx: Ctx) -> str:
    parts = []
    for office in content.OFFICES:
        parts.append(
            f'<a class="btn" data-office-id="{content.office_form_id(office)}" href="tel:{office["tel"]}">{esc(office["name"])} {esc(office["phone"])}</a>'
        )
    return f'<div class="ctas">{"".join(parts)}</div>'


def placeholder(ctx: Ctx, office_name: str) -> str:
    return f'<div class="leaf-panel office-hero" role="img" aria-label="{esc(office_name)}"></div>'


def figure(ctx: Ctx, key: str, sizes: str, eager: bool = False) -> str:
    caption = esc(content.ALTS[key][ctx.lang])
    return (
        f'<figure class="photo">{ctx.img(key, sizes, eager=eager)}'
        f'<figcaption aria-hidden="true">{caption}</figcaption></figure>'
    )


def render_nav_links(ctx: Ctx, page: dict, lang: str) -> str:
    seq = {"n": 0}
    caret = (
        '<svg viewBox="0 0 12 8" aria-hidden="true" focusable="false">'
        '<path d="M1 1.5 6 6.5 11 1.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>'
        "</svg>"
    )

    def one(node: dict, depth: int = 0) -> str:
        seq["n"] += 1
        label = node["en"] if lang == "en" else node["es"]
        if node.get("action") == "chat":
            topic = node.get("topic") or "account"
            return (
                f'<div class="nav-item"><button type="button" class="nav-action" '
                f'data-open-chat data-chat-topic="{esc(topic)}">{esc(label)}</button></div>'
            )
        if node.get("action") == "office-chat":
            return (
                f'<div class="nav-item"><button type="button" class="nav-action" '
                f'data-open-office-chat>{esc(label)}</button></div>'
            )
        if node.get("action") == "message":
            if node.get("emma") == "question":
                text = "I have a question." if lang == "en" else "Tengo una pregunta."
            else:
                _title, text = content.emma_task(ctx, node["emma"])
            return (
                f'<div class="nav-item"><button type="button" class="nav-action" '
                f'data-open-message data-emma-text="{esc(text)}">{esc(label)}</button></div>'
            )
        url = node["en_url"] if lang == "en" else node["es_url"]
        children = node.get("children") or []
        classes = []
        attrs = ""
        if url == page[lang]:
            attrs = ' aria-current="page"'
            classes.append("is-current")
        else:
            sections = node.get("sections") or ([node["section"]] if node.get("section") else [])
            if page.get("section") in sections:
                classes.append("is-section")
        class_attr = f' class="{" ".join(classes)}"' if classes else ""
        if not children:
            link = f'<a href="{ctx.a(url)}"{class_attr}{attrs}>{esc(label)}</a>'
            return f'<div class="nav-item">{link}</div>'
        sid = f"nav-sub-{seq['n']}"
        nested = "".join(one(child, depth + 1) for child in children)
        submenu = f'<div class="submenu" id="{sid}" role="group" aria-label="{esc(label)}">{nested}</div>'
        # The menu-bar control is one button. Label, padding, gap, and caret all toggle
        # the submenu. The hub page stays linked from the footer, breadcrumbs, and the
        # section stepper, so removing this label link does not orphan it.
        if depth == 0:
            toggle_classes = " ".join(["nav-sub-toggle", *classes])
            return (
                f'<div class="nav-item has-sub">'
                f'<button class="{toggle_classes}" type="button" aria-expanded="false" aria-controls="{sid}"{attrs}>'
                f'<span class="nav-sub-label">{esc(label)}</span>{caret}</button>'
                f"{submenu}</div>"
            )
        link = f'<a href="{ctx.a(url)}"{class_attr}{attrs}>{esc(label)}</a>'
        show = "Show menu" if lang == "en" else "Mostrar menú"
        return (
            f'<div class="nav-item has-sub">{link}'
            f'<button class="nav-sub-toggle" type="button" aria-expanded="false" aria-controls="{sid}" '
            f'aria-label="{esc(show)}: {esc(label)}">{caret}</button>'
            f"{submenu}</div>"
        )

    return "".join(one(node) for node in content.NAV)


def postal_address(office: dict) -> dict:
    locality, rest = [part.strip() for part in office["city"].split(",", 1)]
    region_zip = rest.split()
    address = {
        "@type": "PostalAddress",
        "streetAddress": office["street"],
        "addressLocality": locality,
        "addressRegion": region_zip[0] if region_zip else "UT",
        "addressCountry": "US",
    }
    if len(region_zip) > 1:
        address["postalCode"] = region_zip[1]
    return address


def office_schema(office: dict, lang: str) -> dict:
    path = f'/contact/{office["id"]}/' if lang == "en" else f'/es/contacto/{office["id"]}/'
    url = SITE_ORIGIN + path
    image = SITE_ORIGIN + "/assets/og.jpg"
    if office["id"] == "spanish-fork":
        image = SITE_ORIGIN + "/assets/photos/spanish-fork/spanish-fork-lobby-01.jpg"
    return {
        "@type": ["Dentist", "MedicalBusiness"],
        "@id": url + "#dentist",
        "name": f"Cascade Family Dental {office['name']}",
        "url": url,
        "image": image,
        "telephone": office["phone"],
        **({"faxNumber": office["fax"]} if office.get("fax") else {}),
        "address": postal_address(office),
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": office["lat"],
            "longitude": office["lng"],
        },
        "openingHoursSpecification": opening_hours(office),
    }


def opening_hours(office: dict) -> list:
    def spec(days, opens, closes):
        day = days[0] if len(days) == 1 else days
        return {"@type": "OpeningHoursSpecification", "dayOfWeek": day, "opens": opens, "closes": closes}
    if office["id"] == "spanish-fork":
        return [
            spec(["Monday"], "08:00", "17:00"),
            spec(["Tuesday", "Wednesday"], "08:00", "19:00"),
            spec(["Thursday"], "07:00", "17:00"),
            spec(["Friday"], "07:00", "14:00"),
        ]
    return [
        spec(["Monday"], "08:00", "17:00"),
        spec(["Tuesday", "Wednesday", "Thursday"], "07:00", "19:00"),
        spec(["Friday"], "07:00", "14:00"),
    ]


def breadcrumb_schema(page: dict, lang: str) -> dict:
    home = "/" if lang == "en" else "/es/"
    home_name = "Home" if lang == "en" else "Inicio"
    page_path = page[lang]
    page_url = SITE_ORIGIN + ("/" if page_path == "/" else page_path)
    items = [{
        "@type": "ListItem",
        "position": 1,
        "name": home_name,
        "item": SITE_ORIGIN + ("/" if home == "/" else home),
    }]
    for index, (label, url) in enumerate(page["crumbs"][lang], start=2):
        items.append({
            "@type": "ListItem",
            "position": index,
            "name": label,
            "item": SITE_ORIGIN + url,
        })
    if page_path != home:
        items.append({
            "@type": "ListItem",
            "position": len(items) + 1,
            "name": page["title"][lang],
            "item": page_url,
        })
    return {
        "@type": "BreadcrumbList",
        "@id": page_url + "#breadcrumb",
        "itemListElement": items,
    }


def structured_data(page: dict, lang: str) -> str:
    page_path = page[lang]
    page_url = SITE_ORIGIN + ("/" if page_path == "/" else page_path)
    graph = [breadcrumb_schema(page, lang)]
    if page["en"] == "/":
        graph.insert(0, {
            "@type": ["Dentist", "MedicalBusiness"],
            "@id": SITE_ORIGIN + "/#practice",
            "name": "Cascade Family Dental",
            "url": SITE_ORIGIN + "/",
            "image": SITE_ORIGIN + "/assets/og.jpg",
            "sameAs": [
                "https://www.facebook.com/CascadeFamily",
                "https://www.instagram.com/cascadefamily/",
            ],
        })
        graph.extend(office_schema(office, lang) for office in content.OFFICES)
    else:
        office = next((item for item in content.OFFICES if page["en"] == f'/contact/{item["id"]}/'), None)
        if office:
            graph.insert(0, office_schema(office, lang))
        else:
            graph.insert(0, {
                "@type": "WebPage",
                "@id": page_url + "#webpage",
                "url": page_url,
                "name": page["title"][lang],
                "description": page["desc"][lang],
                "isPartOf": {"@id": SITE_ORIGIN + "/#practice"},
            })
    payload = {"@context": "https://schema.org", "@graph": graph}
    return f'<script type="application/ld+json">{html.escape(json.dumps(payload), quote=False)}</script>'


def account_chat(lang: str) -> str:
    es = lang == "es"
    title = "Preguntas sobre mi expediente o cuenta" if es else "Questions about my chart or account"
    privacy = (
        "Para proteger su privacidad, primero verificamos que sea usted. Elija cómo le contactamos: Texto o Correo."
        if es else
        "To protect your privacy, we'll verify it's you first. Choose how we reach you: Text or Email"
    )
    text_l, email_l = ("Texto", "Correo") if es else ("Text", "Email")
    first_l, last_l = ("Nombre", "Apellido") if es else ("First name", "Last name")
    optional = "opcional" if es else "optional"
    message_l = "Su mensaje" if es else "Your message"
    send = "Enviar" if es else "Send"
    talk = "¿Prefiere hablar?" if es else "Prefer to talk"
    close = "Cerrar" if es else "Close"
    notice = (
        "Solo preguntas generales."
        if es else
        "General questions only."
    )
    offline = (
        "El chat en vivo no está disponible en este momento."
        if es else
        "Live chat is offline right now."
    )
    call = "Llamar a la oficina" if es else "Call the office"
    return f'''<dialog id="account-chat" class="account-chat" aria-labelledby="account-chat-title">
  <button type="button" class="dialog-x" data-account-close aria-label="{esc(close)}"><span aria-hidden="true">×</span></button>
  <h2 id="account-chat-title">{esc(title)}</h2>
  <p class="chat-notice">{esc(notice)}</p>
  <div class="chat-offline" data-chat-offline role="status">
    <p>{esc(offline)}</p>
    <p><button type="button" class="btn secondary" data-open-call>{esc(call)}</button></p>
  </div>
  <form data-account-chat data-chat-composer hidden>
  <p class="account-privacy">{esc(privacy)}</p>
    <fieldset class="account-choice">
      <legend class="sr">{esc(text_l)} / {esc(email_l)}</legend>
      <label><input type="radio" name="verify_method" value="sms" checked> {esc(text_l)}</label>
      <label><input type="radio" name="verify_method" value="email"> {esc(email_l)}</label>
    </fieldset>
    <div class="ask-names">
      <label>{esc(first_l)} <span class="account-optional">({esc(optional)})</span><input name="first_name" autocomplete="given-name"></label>
      <label>{esc(last_l)} <span class="account-optional">({esc(optional)})</span><input name="last_name" autocomplete="family-name"></label>
    </div>
    <div class="account-log" role="log" aria-live="polite"></div>
    <div class="chat-composer">
    <label class="account-message chat-composer-field"><span class="sr">{esc(message_l)}</span><textarea name="message" rows="1" enterkeyhint="send" placeholder="{esc(message_l)}"></textarea></label>
    {content.chat_actions(not es, send, "account-speech-note")}
    </div>
    <p><button type="button" class="text-link" data-open-call>{esc(talk)}</button></p>
  </form>
</dialog>'''


def office_chat(lang: str) -> str:
    es = lang == "es"
    title = "Chatea con nuestra oficina" if es else "Chat with our office"
    close = "Cerrar" if es else "Close"
    greeting = (
        "¡Hola! Gracias por comunicarse con Cascade Family Dental. ¿En qué le podemos ayudar?"
        if es else
        "Hi! Thanks for reaching out to Cascade Family Dental. How can we help?"
    )
    first_l, last_l = ("Nombre", "Apellido") if es else ("First name", "Last name")
    message_l = "Su mensaje" if es else "Your message"
    send = "Enviar" if es else "Send"
    notice = (
        "Solo preguntas generales."
        if es else
        "General questions only."
    )
    return f'''<dialog id="office-chat" class="account-chat" aria-labelledby="office-chat-title" data-emma-greeting="{esc(greeting)}">
  <button type="button" class="dialog-x" data-office-close aria-label="{esc(close)}"><span aria-hidden="true">×</span></button>
  <h2 id="office-chat-title">{esc(title)}</h2>
  <p class="chat-notice">{esc(notice)}</p>
  <div class="account-log" data-office-log role="log" aria-live="polite"></div>
  <form id="office-chat-form" data-office-chat>
    <div class="ask-names">
      <label>{esc(first_l)}<input name="first_name" autocomplete="given-name" required></label>
      <label>{esc(last_l)}<input name="last_name" autocomplete="family-name" required></label>
    </div>
    <div class="chat-composer">
    <label class="account-message chat-composer-field"><span class="sr">{esc(message_l)}</span><textarea name="message" rows="1" required enterkeyhint="send" placeholder="{esc(message_l)}"></textarea></label>
    {content.chat_actions(not es, send, "office-speech-note")}
    </div>
  </form>
</dialog>'''


def chrome(page: dict, lang: str, body: str, outfile: str) -> str:
    ctx = Ctx(lang, outfile)
    ui = content.UI[lang]
    other = "es" if lang == "en" else "en"
    pair = page[other]
    title = page["title"][lang]
    desc = page["desc"][lang]
    brand = "Cascade Family Dental"
    full_title = title if brand.lower() in title.lower() else f"{title} · {brand}"
    if lang == "es" and page["title"]["en"].strip().lower() == title.strip().lower():
        full_title = f"{full_title} (español)"

    def nav_link(label: str, url: str, section: str | None = None, extra_class: str = "") -> str:
        current = url == page[lang]
        classes = extra_class
        attrs = ""
        if current:
            attrs = ' aria-current="page"'
            classes = (classes + " is-current").strip()
        elif section and section == page["section"]:
            classes = (classes + " is-section").strip()
        class_attr = f' class="{classes}"' if classes else ""
        return f'<a href="{ctx.a(url)}"{class_attr}{attrs}>{esc(label)}</a>'

    en_current = ' aria-current="true"' if lang == "en" else ""
    es_current = ' aria-current="true"' if lang == "es" else ""
    if page.get("noindex"):
        lang_pill = (
            f'<a href="{ctx.a(page["en"])}" lang="en"{en_current}>EN</a>'
            f'<a href="{ctx.a(page["es"])}" lang="es"{es_current}>ES</a>'
        )
    else:
        lang_pill = (
            f'<a href="{ctx.a(page["en"])}" lang="en" hreflang="en"{en_current}>EN</a>'
            f'<a href="{ctx.a(page["es"])}" lang="es" hreflang="es"{es_current}>ES</a>'
        )
    main_html = f'<div class="nav-links">{render_nav_links(ctx, page, lang)}</div>'
    book_url = "/visit/chat/book/" if lang == "en" else "/es/visita/chat/reservar/"
    book = nav_link(ui["book"], book_url, None, "btn gold")
    crumbs = page["crumbs"][lang]
    crumb_html = ""
    if page["en"] != "/":
        home_url = "/" if lang == "en" else "/es/"
        items = [f'<li><a href="{ctx.a(home_url)}">{esc(ui["home"])}</a></li>']
        for label, url in crumbs:
            items.append(f'<li><a href="{ctx.a(url)}">{esc(label)}</a></li>')
        items.append(f'<li><span aria-current="page">{esc(title)}</span></li>')
        crumb_html = f'<nav class="crumbs" aria-label="Breadcrumb"><div class="wrap"><ol>{"".join(items)}</ol></div></nav>'
    offices_footer = []
    for office in content.OFFICES:
        office_url = f'/contact/{office["id"]}/' if lang == "en" else f'/es/contacto/{office["id"]}/'
        hour_rows = "".join(
            f'<tr><th scope="row">{esc(day)}</th><td>{esc(when)}</td></tr>'
            for day, when in content.hours_compact(office["id"], lang)
        )
        offices_footer.append(
            f'<div class="foot-office" data-office-id="{content.office_form_id(office)}">'
            f'<p class="foot-name"><a href="{ctx.a(office_url)}">{esc(office["name"])}</a></p>'
            f'<p class="foot-address">{esc(office["street"])}<br>{esc(office["city"])}</p>'
            f'<p class="foot-phone"><a href="tel:{office["tel"]}">{esc(office["phone"])}</a></p>'
            f'<table class="foot-hours"><tbody>{hour_rows}</tbody></table>'
            f'</div>'
        )
    patient_links = [
        ("Patient tools" if lang == "en" else "Herramientas para pacientes", "/tools/" if lang == "en" else "/es/herramientas/"),
        (ui["emergency"], page_url("emergency", lang)),
        (content.LINK_LABELS[lang]["forms"], "/visit/forms/new-patient/" if lang == "en" else "/es/visita/formularios/paciente-nuevo/"),
        (ui["pay"], page_url("pay", lang)),
        (ui["cost"], page_url("cost", lang)),
        (ui["privacy"], "/privacy/" if lang == "en" else "/es/privacidad/"),
        ("Privacy Policy" if lang == "en" else "Política de privacidad", "/privacy-policy/" if lang == "en" else "/es/politica-de-privacidad/"),
        ("SMS Terms" if lang == "en" else "Términos de SMS", "/sms-terms/" if lang == "en" else "/es/terminos-sms/"),
        ("SMS opt-in" if lang == "en" else "Alta de SMS", "/sms-opt-in/" if lang == "en" else "/es/sms-opt-in/"),
    ]
    learn_links = [
        (ui["learn"], page_url("learn", lang)),
        (content.LINK_LABELS[lang]["after"], "/learn/after-your-visit/" if lang == "en" else "/es/aprender/despues-de-su-visita/"),
        (content.LINK_LABELS[lang]["faq"], "/learn/faq/" if lang == "en" else "/es/aprender/preguntas/"),
    ]
    about_links = [
        (ui["about"], page_url("about", lang)),
        (content.LINK_LABELS[lang]["team"], "/about/team/" if lang == "en" else "/es/nosotros/equipo/"),
        (content.LINK_LABELS[lang]["giving"], "/about/giving-back/" if lang == "en" else "/es/nosotros/comunidad/"),
        ("Reviews" if lang == "en" else "Reseñas", "/about/reviews/" if lang == "en" else "/es/nosotros/resenas/"),
        ("How we are different" if lang == "en" else "Qué nos hace diferentes", "/visit/comfort/" if lang == "en" else "/es/visita/comodidad/"),
        ("Our promise" if lang == "en" else "Nuestra promesa", "/about/our-promise/" if lang == "en" else "/es/nosotros/nuestra-promesa/"),
    ]
    def footer_list(links):
        return "".join(f'<a href="{ctx.a(url)}">{esc(label)}</a>' for label, url in links)
    translate = ""
    css_forms = f'<link rel="stylesheet" href="{versioned(ctx, "/assets/css/forms.css")}">' if page.get("forms") else ""
    if page.get("prototype"):
        css_forms += f'<link rel="stylesheet" href="{versioned(ctx, "/assets/css/np-prototype.css")}">'
    payment_js = f'<script src="{versioned(ctx, "/assets/js/payment.js")}"></script>' if page.get("payment") else ""
    if page.get("prototype"):
        payment_js += f'<script src="{versioned(ctx, "/assets/js/np-prototype.js")}" defer></script>'
    call_buttons = "".join(
        f'<a class="btn" data-office-id="{content.office_form_id(office)}" href="tel:{office["tel"]}">{esc(office["name"])} · {esc(office["phone"])}</a>'
        for office in content.OFFICES
    )
    if lang == "en":
        office_lead, office_pattern, office_change = "Choose office", "{name} office – ", "change"
        office_aria, office_aria_named = "Choose office", "Change office, {name}"
        office_clear = "Clear"
    else:
        office_lead, office_pattern, office_change = "Elegir oficina", "Oficina de {name} – ", "cambiar"
        office_aria, office_aria_named = "Elegir oficina", "Cambiar de oficina, {name}"
        office_clear = "Limpiar"
    office_choices = "".join(
        f'<button type="button" data-office-choice="{content.office_form_id(office)}">{esc(office["name"])}</button>'
        for office in content.OFFICES
    )
    office_switch = (
        f'<div class="office-switch is-unselected" data-office-switch>'
        f'<span class="office-switch-lead" data-office-lead data-lead-pattern="{esc(office_pattern)}" hidden></span>'
        f'<button type="button" class="office-switch-change" data-office-change '
        f'data-choose-label="{esc(office_lead)}" data-change-word="{esc(office_change)}" '
        f'data-change-label="{esc(office_aria)}" data-change-named="{esc(office_aria_named)}" '
        f'aria-haspopup="true" aria-expanded="false" aria-controls="office-switch-menu" '
        f'aria-label="{esc(office_aria)}">'
        f'<em>{esc(office_lead)}</em>'
        f'</button>'
        f'<div class="office-switch-menu" id="office-switch-menu" hidden>{office_choices}'
        f'<button type="button" data-office-clear hidden>{esc(office_clear)}</button></div>'
        f'</div>'
    )
    close_x = (
        f'<button type="button" class="dialog-x" data-close-message aria-label="{esc(ui["close"])}">'
        f'<span aria-hidden="true">×</span></button>'
    )
    message_block = "" if page["en"] == "/visit/book/" else (
        f'<dialog id="message-emma" aria-labelledby="message-title">{close_x}<div class="sheet">'
        f'<h2 id="message-title">{esc("Your question" if lang == "en" else "Su pregunta")}</h2>'
        f'{content.message_form(ctx)}'
        f'<button class="btn secondary" type="button" data-close-message>{esc(ui["close"])}</button></div></dialog>'
    )
    ask_js = (
        f'<script src="{versioned(ctx, "/assets/js/form-preview-map.js")}" defer></script>'
        f'<script src="{versioned(ctx, "/assets/js/form-guide.js")}" defer></script>'
    ) if page.get("forms") else ""
    if page.get("ask"):
        ask_js = f'<script src="{versioned(ctx, "/assets/js/ask.js")}" defer></script>'
    json_ld = structured_data(page, lang)
    hero_preload = ""
    if page["en"] == "/":
        hero_preload = (
            f'<link rel="preload" as="image" href="{ctx.a("/assets/hero-640.webp")}" '
            f'imagesrcset="{ctx.a("/assets/hero-640.webp")} 640w, {ctx.a("/assets/hero-960.webp")} 960w, {ctx.a("/assets/hero-1400.webp")} 1400w" '
            f'imagesizes="(max-width: 900px) 100vw, 50vw" type="image/webp" fetchpriority="high">'
        )
    page_cta = ""
    if page["en"] != "/":
        cta_h = "We'd love to meet your family." if lang == "en" else "Nos encantaría conocer a su familia."
        about = ""
        moved = page.get("title", {}).get("en") == "This page has moved"
        if (
            not moved
            and page.get("section") in ("care", "learn")
            and page["en"] not in ("/care/", "/learn/", "/learn/faq/")
            and "/after-your-visit/" not in page["en"]
        ):
            about = page["title"][lang]
        page_cta = (
            f'<section class="cta-band"><div class="wrap"><h2>{esc(cta_h)}</h2>'
            f'<p class="ctas"><a class="btn ink" href="{content.book_href(ctx, about=about or None)}">{esc("Request an appointment" if lang == "en" else "Pedir cita")}</a>'
            f'<button class="btn secondary" type="button" data-open-call>{esc(ui["call"])}</button></p></div></section>'
        )
    privacy_url = "/privacy/" if lang == "en" else "/es/privacidad/"
    privacy_policy_url = "/privacy-policy/" if lang == "en" else "/es/politica-de-privacidad/"
    sms_terms_url = "/sms-terms/" if lang == "en" else "/es/terminos-sms/"
    sms_opt_in_url = "/sms-opt-in/" if lang == "en" else "/es/sms-opt-in/"
    privacy_policy_label = "Privacy Policy" if lang == "en" else "Política de privacidad"
    sms_terms_label = "SMS Terms" if lang == "en" else "Términos de SMS"
    sms_opt_in_label = "SMS opt-in" if lang == "en" else "Alta de SMS"
    title_en = page.get("title", {}).get("en", "") if isinstance(page.get("title"), dict) else ""
    office_lead = ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="google-site-verification" content="8HqHola7sBNgBSqKlV7BMYnjMN-J8_hpSbUEmyL5XXM">
<!-- Google tag (gtag.js) -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-DQTJQY9B9G');
  (function(){{
    var loaded = false;
    function loadGtag(){{
      if (loaded) return;
      loaded = true;
      var s = document.createElement("script");
      s.src = "https://www.googletagmanager.com/gtag/js?id=G-DQTJQY9B9G";
      s.async = true;
      document.head.appendChild(s);
    }}
    function schedule(){{
      if ("requestIdleCallback" in window) requestIdleCallback(loadGtag, {{timeout: 4000}});
      else setTimeout(loadGtag, 2500);
    }}
    ["pointerdown", "keydown", "touchstart", "scroll"].forEach(function(evt){{
      window.addEventListener(evt, loadGtag, {{once: true, passive: true}});
    }});
    if (document.readyState === "complete") schedule();
    else window.addEventListener("load", schedule);
  }})();
</script>
{('<meta name="robots" content="noindex">' if page.get("noindex") else "")}
<link rel="canonical" href="{SITE_ORIGIN + ("/" if page[lang] == "/" else page[lang])}">
<meta name="theme-color" content="#2E2B28">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE_ORIGIN + ("/" if page[lang] == "/" else page[lang])}">
<meta property="og:image" content="{SITE_ORIGIN}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{hero_preload}
<link rel="preload" href="{ctx.a("/assets/fonts/ebgaramond-latin.woff2")}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{ctx.a("/assets/fonts/figtree-latin.woff2")}" as="font" type="font/woff2" media="(max-width: 899px)" crossorigin>
<link rel="preload" href="{ctx.a("/assets/fonts/kontora-light.woff2")}" as="font" type="font/woff2" media="(min-width: 900px)" crossorigin>
<link rel="preload" href="{ctx.a("/assets/fonts/kontora-regular.woff2")}" as="font" type="font/woff2" media="(min-width: 900px)" crossorigin>
<link rel="icon" href="{ctx.a("/assets/favicon.png")}" type="image/png">
<script>(function(){{var m=document.cookie.match(/(?:^|; )cascade_office=([^;]+)/);var id=m?decodeURIComponent(m[1]):"";if(id==="payson"||id==="springville"||id==="spanish_fork")document.documentElement.setAttribute("data-office",id);}})();</script>
<script>(function(){{try{{if(localStorage.getItem("cascade_theme")==="light")document.documentElement.setAttribute("data-theme","light");}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{versioned(ctx, "/assets/css/site.css")}">
{css_forms}
{("" if page.get("noindex") else f'<link rel="alternate" hreflang="en" href="{SITE_ORIGIN + ("/" if page["en"] == "/" else page["en"])}">' + chr(10) + f'<link rel="alternate" hreflang="es" href="{SITE_ORIGIN + ("/" if page["es"] == "/" else page["es"])}">' + chr(10) + f'<link rel="alternate" hreflang="x-default" href="{SITE_ORIGIN + ("/" if page["en"] == "/" else page["en"])}">')}
{json_ld}
</head>
<body class="{" ".join(part for part in ["is-home" if page["en"] == "/" else "", "is-book" if page["en"] == "/visit/book/" else "", "is-contact" if page["en"] == "/contact/" else ""] if part)}">
<a class="skip" href="#main">{esc(ui["skip"])}</a>
<header class="site-header">
  <div class="bar wrap">
    <a class="logo" href="{ctx.a("/" if lang == "en" else "/es/")}"><img class="logo-on-dark" src="{ctx.a("/assets/logo.png")}" alt="Cascade Family Dental" width="220" height="114"><img class="logo-on-light" src="{ctx.a("/assets/logo-light.png")}" alt="Cascade Family Dental" width="220" height="114"></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="{esc(ui["menu"])}"><span>{esc(ui["menu"])}</span></button>
    <div class="nav-panel" id="site-nav">
      <nav class="main-nav" aria-label="{esc(ui["main_nav"])}">{main_html}
        <div class="nav-mobile-actions">
          <a class="btn" href="{ctx.a(book_url)}">{esc("Request an appointment" if lang == "en" else "Pedir cita")}</a>
          <button class="btn secondary" type="button" data-open-call>{esc(ui["call"])}</button>
          <a class="btn secondary" href="{ctx.a("/emergency/" if lang == "en" else "/es/emergencia/")}">{esc(ui["emergency"])}</a>
        </div>
      </nav>
    </div>
    <div class="header-tools">
      <button class="btn secondary desktop-only" type="button" data-open-call>{esc(ui["call"])}</button>
      <div class="header-locale">
        {office_switch}
        <div class="lang-pill" aria-label="Language">{lang_pill}</div>
      </div>
      <button type="button" class="theme-switch" data-theme-switch aria-pressed="false" data-label-light="{esc("Switch to light view" if lang == "en" else "Cambiar a vista clara")}" data-label-dark="{esc("Switch to dark view" if lang == "en" else "Cambiar a vista oscura")}" aria-label="{esc("Switch to light view" if lang == "en" else "Cambiar a vista clara")}" title="{esc("Switch to light view" if lang == "en" else "Cambiar a vista clara")}">
        <svg class="theme-icon theme-icon-light" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M12 3.2v1.8M12 19v1.8M3.2 12h1.8M19 12h1.8M5.6 5.6l1.3 1.3M17.1 17.1l1.3 1.3M18.4 5.6l-1.3 1.3M6.9 17.1l-1.3 1.3" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>
        <svg class="theme-icon theme-icon-dark" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M15.2 4.4A7.6 7.6 0 1 0 19.6 15 6.2 6.2 0 0 1 15.2 4.4z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>
      </button>
    </div>
  </div>
</header>
{crumb_html}
<main id="main">
{office_lead}
{translate}
{body}
{content.section_stepper(lang, page[lang], ctx.a)}
{page_cta}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-brand"><img class="logo-on-dark" src="{ctx.a("/assets/logo.png")}" alt="" width="180" height="94"><img class="logo-on-light" src="{ctx.a("/assets/logo-light.png")}" alt="" width="180" height="94"><p>{esc(ui["motto"])}</p></div>
    <div class="foot-main">
      <div class="foot-offices">{"".join(offices_footer)}</div>
      <div class="foot-grid">
        <div><h2>{esc(ui["patients"])}</h2>{footer_list(patient_links)}</div>
        <div><h2>{esc(ui["learn"])}</h2>{footer_list(learn_links)}</div>
        <div><h2>{esc(ui["about"])}</h2>{footer_list(about_links)}</div>
      </div>
    </div>
    <p class="social-row"><a href="https://www.facebook.com/CascadeFamily" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M14 9h3V6h-3c-2.2 0-4 1.8-4 4v2H8v3h2v7h3v-7h2.6l.4-3H13v-2c0-.6.4-1 1-1z"/></svg></a><a href="https://www.instagram.com/cascadefamily/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor"/></svg></a></p>
    <p class="fine">© 2026 {esc(ui["rights"])} <a href="{ctx.a(privacy_url)}">{esc(ui["privacy"])}</a> <a href="{ctx.a(privacy_policy_url)}">{esc(privacy_policy_label)}</a> <a href="{ctx.a(sms_terms_url)}">{esc(sms_terms_label)}</a> <a href="{ctx.a(sms_opt_in_url)}">{esc(sms_opt_in_label)}</a></p>
    <div class="lang-pill" aria-label="Language">{lang_pill}</div>
  </div>
</footer>
<nav class="action-bar" aria-label="{esc("Actions" if lang == "en" else "Acciones")}">
  <button class="btn secondary" type="button" data-open-call>{esc(ui["call"])}</button>
  <a class="btn" href="{ctx.a(book_url)}">{esc("Request an appointment" if lang == "en" else "Pedir cita")}</a>
  <a class="btn secondary" href="{ctx.a("/chat/" if lang == "en" else "/es/chat/")}">{esc("Ask a question" if lang == "en" else "Hacer una pregunta")}</a>
</nav>
<a class="message-fab" href="{ctx.a("/chat/" if lang == "en" else "/es/chat/")}">{esc("Ask a question" if lang == "en" else "Hacer una pregunta")}</a>
{message_block}
{account_chat(lang)}
<dialog class="call-dialog" id="call-chooser" aria-labelledby="call-title">
  <button type="button" class="dialog-x" data-close-call aria-label="{esc(ui["close"])}"><span aria-hidden="true">×</span></button>
  <h2 id="call-title">{esc(ui["call_title"])}</h2>
  <div class="ctas" style="flex-direction:column">{call_buttons}</div>
  <button class="btn" type="button" data-close-call>{esc(ui["close"])}</button>
</dialog>
<script src="{versioned(ctx, "/assets/js/office-hours.js")}" defer></script>
<script src="{versioned(ctx, "/assets/js/chat-config.js")}" defer></script>
<script src="{versioned(ctx, "/assets/js/site.js")}" defer></script>
{ask_js}
{payment_js}
</body>
</html>
"""


SECTION_URLS = {
    "emergency": {"en": "/emergency/", "es": "/es/emergencia/"},
    "contact": {"en": "/contact/", "es": "/es/contacto/"},
    "pay": {"en": "/pay/", "es": "/es/pagar/"},
    "visit": {"en": "/visit/", "es": "/es/visita/"},
    "care": {"en": "/care/", "es": "/es/cuidado/"},
    "learn": {"en": "/learn/", "es": "/es/aprender/"},
    "cost": {"en": "/cost/", "es": "/es/costos-y-seguros/"},
    "about": {"en": "/about/", "es": "/es/nosotros/"},
}


def page_url(section: str, lang: str) -> str:
    return SECTION_URLS[section][lang]


def render_all() -> list[dict]:
    pages = content.build_pages()
    seen = set()
    for page in pages:
        for lang in ("en", "es"):
            outfile = url_to_file(page[lang])
            if outfile in seen:
                raise SystemExit(f"Duplicate output {outfile}")
            seen.add(outfile)
            ctx = Ctx(lang, outfile)
            form_file = (page.get("form_file") or {}).get(lang)
            if form_file:
                body = extract_form(form_file, lang, ctx)
            else:
                body = page["render"](ctx)
            html_out = chrome(page, lang, body, outfile)
            if page["en"] == "/visit/chat/book/":
                # Robert approved removing SMS consent fine print from the appointment page.
                # Hidden fields record no consent; other pages keep their optional consent boxes.
                html_out, removed = re.subn(
                    r'<label class="agree sms-consent"><input type="checkbox" name="sms_consent" value="yes"><span>.*?</span></label>',
                    '<input type="hidden" name="sms_consent" value="no" data-appointment-no-sms>',
                    html_out, flags=re.S,
                )
            dest = SITE / outfile
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(html_out, encoding="utf-8")
    # 404 uses English chrome and points Español at the Spanish home.
    not_found = content.not_found_page()
    outfile = "404.html"
    ctx = Ctx("en", outfile)
    html_out = chrome(not_found, "en", not_found["render"](ctx), outfile)
    (SITE / outfile).write_text(html_out, encoding="utf-8")
    write_redirects(pages)
    write_sitemap(pages)
    return pages


def restore_diag() -> None:
    src = ROOT / "src" / "forms" / "formsubmit-diag.html"
    if not src.is_file():
        return
    dest = SITE / "visit" / "forms" / "_diag" / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, dest)


def write_redirects(pages: list[dict]) -> None:
    lines = []
    live = {url_to_file(p["en"]) for p in pages} | {url_to_file(p["es"]) for p in pages} | {"404.html"}
    for old, new in content.REDIRECTS:
        lines.append(f"{old} {new} 301")
        # Static HTML fallback so GitHub Pages, which ignores _redirects, still moves the old URL.
        if old.endswith("/"):
            outfile = old[1:] + "index.html"
        elif old.endswith(".html"):
            outfile = old[1:]
        else:
            continue
        if outfile in live:
            continue
        dest = SITE / outfile
        page = {
            "en": "/contact/",
            "es": "/es/contacto/",
            "section": "contact",
            "title": {"en": "This page has moved", "es": "Esta página se movió"},
            "desc": {"en": "This Cascade Family Dental page has moved.", "es": "Esta página se movió."},
            "crumbs": {"en": [], "es": []},
            "render": None,
        }
        dest_page = next((p for p in pages if p["en"] == new or p["es"] == new), None)
        if dest_page:
            page["es"] = dest_page["es"]
            page["en"] = dest_page["en"]
            page["section"] = dest_page["section"]
            page["title"] = {"en": "This page has moved", "es": dest_page["title"]["es"]}
        ctx = Ctx("en", outfile)
        target = ctx.a(new)
        body = (
            f'<section class="section"><div class="wrap prose">'
            f'<h1>This page has moved</h1>'
            f'<p>The page you asked for now lives here: <a href="{target}">{esc(new)}</a>.</p>'
            f'<p><a class="btn gold" href="{target}">Continue</a></p>'
            f'</div></section>'
        )
        html_out = chrome(page, "en", body, outfile)
        html_out = html_out.replace(
            "<meta charset=\"utf-8\">",
            f'<meta charset="utf-8">\n<meta http-equiv="refresh" content="0;url={target}">',
            1,
        )
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html_out, encoding="utf-8")
    (SITE / "_redirects").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (SITE / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: " + SITE_ORIGIN + "/sitemap.xml\n",
        encoding="utf-8",
    )


def write_sitemap(pages: list[dict]) -> None:
    locs = []
    seen = set()
    for page in pages:
        if page.get("noindex"):
            continue
        for lang in ("en", "es"):
            path = page[lang]
            loc = SITE_ORIGIN + "/" if path == "/" else SITE_ORIGIN + path
            if loc not in seen:
                seen.add(loc)
                locs.append(loc)
    body = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    body.extend(f"<url><loc>{html.escape(loc)}</loc></url>" for loc in locs)
    body.append("</urlset>")
    (SITE / "sitemap.xml").write_text("\n".join(body) + "\n", encoding="utf-8")


def _menu_entries(lang: str, outfile: str) -> list[tuple]:
    """Visible items in each header menu, in menu order.

    The homepage boxes must render this same sequence. Nested submenu items
    follow their parent, which is the order the header walks them.
    """
    en = lang == "en"
    columns = []

    def walk(nodes, items):
        for item in nodes:
            label = item["en"] if en else item["es"]
            action = item.get("action")
            if action == "chat":
                items.append(("chat", item.get("topic") or "account", label))
            elif action == "office-chat":
                items.append(("office-chat", label))
            elif action == "message":
                if item.get("emma") == "question":
                    text = "I have a question." if en else "Tengo una pregunta."
                else:
                    _title, text = content.emma_task(type("Ctx", (), {"lang": lang})(), item["emma"])
                items.append(("message", text, label))
            else:
                url = item["en_url"] if en else item["es_url"]
                items.append(("link", rel_url(outfile, url), label))
                children = item.get("children") or []
                if children:
                    walk(children, items)

    for node in content.NAV:
        heading = node["en"] if en else node["es"]
        items = []
        walk(node.get("children") or [], items)
        columns.append((heading, items))
    return columns


class _HomeMenuParser(HTMLParser):
    """Collect header submenu items and homepage box items from one built page."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.menus = []
        self.boxes = []
        self.see_all = False
        self._stack = []

    def handle_starttag(self, tag, attrs):
        self._push(tag, attrs)

    def handle_startendtag(self, tag, attrs):
        self._push(tag, attrs)
        self._pop(tag)

    def _push(self, tag, attrs):
        attr = {key: value for key, value in attrs}
        classes = set((attr.get("class") or "").split())
        if "home-see-all" in classes:
            self.see_all = True
        frame = {
            "tag": tag,
            "class": classes,
            "href": attr.get("href") or "",
            "chat": "data-open-chat" in attr,
            "office": "data-open-office-chat" in attr,
            "message": "data-open-message" in attr,
            "topic": attr.get("data-chat-topic") or "",
            "emma": attr.get("data-emma-text") or "",
            "label": attr.get("aria-label") or "",
            "text": [],
        }
        self._stack.append(frame)
        submenu_depth = sum(1 for item in self._stack if "submenu" in item["class"])
        if tag == "div" and "submenu" in classes and submenu_depth == 1:
            self.menus.append({"label": frame["label"], "items": []})
        if tag == "div" and "home-link-box" in classes:
            self.boxes.append({"label": "", "items": []})

    def handle_endtag(self, tag):
        self._pop(tag)

    def _pop(self, tag):
        index = None
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i]["tag"] == tag:
                index = i
                break
        if index is None:
            return
        frame = self._stack[index]
        del self._stack[index:]
        self._record(frame)

    def handle_data(self, data):
        if self._stack:
            self._stack[-1]["text"].append(data)

    def _record(self, frame):
        text = re.sub(r"\s+", " ", "".join(frame["text"])).strip()
        tag = frame["tag"]
        in_submenu = any("submenu" in item["class"] for item in self._stack)
        in_box = any("home-link-box" in item["class"] for item in self._stack)
        in_item = any(item["tag"] == "li" for item in self._stack)
        if in_submenu and self.menus and tag in ("a", "button"):
            entry = self._entry(frame, text)
            if entry is not None:
                self.menus[-1]["items"].append(entry)
        if in_box and self.boxes:
            if tag == "h2" and not self.boxes[-1]["label"]:
                self.boxes[-1]["label"] = text
            elif tag in ("a", "button") and in_item:
                entry = self._entry(frame, text)
                if entry is not None:
                    self.boxes[-1]["items"].append(entry)

    def _entry(self, frame, text):
        tag = frame["tag"]
        if tag == "button" and "nav-sub-toggle" in frame["class"]:
            return None
        if tag == "a":
            if any(item["tag"] == "button" for item in self._stack):
                return None
            return ("link", frame["href"], text)
        if frame["office"]:
            return ("office-chat", text)
        if frame["chat"]:
            return ("chat", frame["topic"] or "account", text)
        if frame["message"]:
            return ("message", frame["emma"], text)
        if "nav-action" in frame["class"]:
            return ("button", text)
        if tag == "button":
            return ("button", text)
        return None


def check_home_menu_symmetry() -> None:
    """Fail the build when a homepage box drifts from its header menu."""
    problems = []
    for lang, rel in (("en", "index.html"), ("es", "es/index.html")):
        raw = (SITE / rel).read_text(encoding="utf-8")
        cleaned = re.sub(r"<svg\b[^>]*>.*?</svg>", "", raw, flags=re.DOTALL | re.IGNORECASE)
        parser = _HomeMenuParser()
        parser.feed(cleaned)
        parser.close()
        if parser.see_all or "home-see-all" in raw:
            problems.append(f"{rel} still has a homepage See all link")
        expected = _menu_entries(lang, rel)
        found_menus = [(menu["label"], menu["items"]) for menu in parser.menus]
        found_boxes = [(box["label"], box["items"]) for box in parser.boxes]
        if found_menus != expected:
            problems.append(f"{rel} header menus are not the shared menu list")
            problems.append(f"  expected {expected}")
            problems.append(f"  header   {found_menus}")
        if found_boxes != expected:
            problems.append(f"{rel} homepage boxes are not the shared menu list")
            problems.append(f"  expected {expected}")
            problems.append(f"  boxes    {found_boxes}")
    if problems:
        print("\n".join(problems))
        raise SystemExit(f"{len(problems)} homepage menu symmetry problems")


def check_links(pages: list[dict]) -> None:
    hrefs = re.compile(r'(?:href|src|srcset)="([^"]+)"')
    missing = []
    files = {str(p.relative_to(SITE)).replace("\\", "/") for p in SITE.rglob("*") if p.is_file()}
    for path in SITE.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE)).replace("\\", "/")
        frozen = rel == "visit/forms/_diag/index.html"
        if not frozen and ('class="skip"' not in text or 'id="site-nav"' not in text or 'class="site-footer"' not in text):
            missing.append(f"{rel} missing shared chrome")
        if not frozen and rel != "index.html" and rel != "es/index.html" and 'class="crumbs"' not in text and "404.html" not in rel:
            if "This page has moved" not in text and 'class="crumbs"' not in text:
                missing.append(f"{rel} missing breadcrumbs")
        for match in hrefs.finditer(text):
            raw = match.group(1)
            for part in raw.split(","):
                url = part.strip().split(" ")[0].split("#")[0].split("?")[0]
                if not url or url.startswith(("http://", "https://", "tel:", "mailto:", "data:")):
                    continue
                if url.endswith(".jpg") and " " in part:
                    url = part.strip().split(" ")[0]
                target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), url))
                if target.endswith("/"):
                    target += "index.html"
                if not target.endswith(".html") and "." not in posixpath.basename(target):
                    candidate = target + "/index.html"
                    if candidate in files or (SITE / candidate).exists():
                        continue
                if target not in files and not (SITE / target).exists():
                    missing.append(f"{rel} -> {url} ({target})")
    # Editor notes, earlier-site talk, and the internal handbook must not be published.
    banned_public = (
        "handbook",
        "manual del equipo",
        "principio del manual",
        "traducción en revisión",
        "earlier website",
        "old website",
        "sitio anterior",
        "right cosmetic",
        "cascade humanitarian fund",
        "adjective services",
        "$100,000",
        "photos coming soon",
        "fotos próximamente",
        "coming soon",
        "call after surgery",
        "calls you after surgery",
        "llamada después de la cirugía",
        "llama después de una cirugía",
    )
    for path in SITE.rglob("*.html"):
        lowered = path.read_text(encoding="utf-8").lower()
        for phrase in banned_public:
            if phrase in lowered:
                missing.append(f"{path.relative_to(SITE)} still publishes {phrase}")
    # Hero is eager; other content photos are lazy.
    home = (SITE / "index.html").read_text(encoding="utf-8")
    fluoride_pdf = SITE / "images" / "WaterFluoridationLevelsUtah.pdf"
    if not fluoride_pdf.is_file() or not fluoride_pdf.read_bytes().startswith(b"%PDF"):
        missing.append("Utah water fluoridation PDF missing or not a PDF")
    fluoride_en = (SITE / "learn/prevention-kids/fluoride/index.html").read_text(encoding="utf-8")
    fluoride_es = (SITE / "es/aprender/prevencion-y-ninos/fluor/index.html").read_text(encoding="utf-8")
    if "WaterFluoridationLevelsUtah.pdf" not in fluoride_en:
        missing.append("English fluoride page missing the Utah water PDF link")
    if "WaterFluoridationLevelsUtah.pdf" not in fluoride_es:
        missing.append("Spanish fluoride page missing the Utah water PDF link")
    if "hero-photo" not in home or "hero-1400.webp" not in home or "hero-watermark" in home or "lobby-03" in home:
        missing.append("Home hero missing")
    if not (SITE / "assets/hero-mother-daughter.jpg").is_file():
        missing.append("Home hero photo missing")
    # The 2012 Springville photos (springville-lobby-01, springville-reception-01, springville-signage-*) stay unpublished.
    # The current Springville Google photos are named springville-lobby, springville-reception, and springville-operatory.
    old_springville = re.compile(r"springville-(?:lobby-0|reception-0|signage)")
    if old_springville.search(home) or old_springville.search(" ".join(str(f) for f in files)):
        missing.append("Springville 2012 photo was published")
    es_home = (SITE / "es/index.html").read_text(encoding="utf-8")
    if "hero-photo" not in es_home or "hero-1400.webp" not in es_home or "hero-watermark" in es_home or "lobby-03" in es_home:
        missing.append("Spanish home missing logo hero")
    if "Un cuidado que conoce a su familia por su nombre" not in es_home:
        missing.append("Spanish home missing Spanish headline")
    if "Traducción en revisión." in es_home:
        missing.append("Spanish review note still published")
    if "home-trio" not in home or "home-trio" not in es_home:
        missing.append("Homepage three columns missing")
    if "assets/css/site.css?v=" not in home or "assets/js/chat-config.js?v=" not in home or "assets/js/site.js?v=" not in home:
        missing.append("Homepage assets missing cache-busting version")
    if "by video" in home or "por video" in es_home or "Doxy" in home or "Doxy" in es_home:
        missing.append("Homepage still describes the visit as video")
    if 'href="visit/forms/new-patient/index.html">New patient form</a>' not in home:
        missing.append("New patient form must link from the homepage Patient Tools box")
    tools_page = (SITE / "tools/index.html").read_text(encoding="utf-8")
    tools_es = (SITE / "es/herramientas/index.html").read_text(encoding="utf-8")
    en_tools = [
        "Chat with our office",
        "Request a new patient appointment",
        "Modify an appointment",
        "New patient form",
        "Membership plan",
        "Make a payment",
        "Start a teledental visit",
        "Emergency help",
    ]
    es_tools = [
        "Chatea con nuestra oficina",
        "Solicitar una cita de paciente nuevo",
        "Modificar una cita",
        "Formulario para pacientes nuevos",
        "Plan de membresía",
        "Hacer un pago",
        "Iniciar una visita teledental",
        "Ayuda de emergencia",
    ]

    def tools_order(text: str, labels: list[str], where: str) -> None:
        cursor = 0
        for label in labels:
            found = text.find(label, cursor)
            if found < 0:
                missing.append(f"{where} missing Patient Tools item: {label}")
                return
            cursor = found + len(label)

    en_tools_page = [
        "Request a new patient appointment",
        "New patient form",
        "Membership plan",
        "Modify an appointment",
        "Make a payment",
        "Chat with our office",
        "Start a teledental visit",
        "Emergency help",
    ]
    es_tools_page = [
        "Solicitar una cita de paciente nuevo",
        "Formulario para pacientes nuevos",
        "Plan de membresía",
        "Modificar una cita",
        "Hacer un pago",
        "Chatea con nuestra oficina",
        "Iniciar una visita teledental",
        "Ayuda de emergencia",
    ]
    home_box = home.split('id="patient-tools"', 1)[-1].split("</section>", 1)[0]
    es_box = es_home.split('id="patient-tools"', 1)[-1].split("</section>", 1)[0]
    tools_sheet = tools_page.split('class="about-nav"', 1)[-1].split("</nav>", 1)[0]
    tools_sheet_es = tools_es.split('class="about-nav"', 1)[-1].split("</nav>", 1)[0]
    tools_order(home_box, en_tools, "Homepage Patient Tools box")
    tools_order(es_box, es_tools, "Spanish homepage Patient Tools box")
    tools_order(tools_sheet, en_tools_page, "Patient Tools page")
    tools_order(tools_sheet_es, es_tools_page, "Spanish Patient Tools page")
    if "New patient form (preview)" in tools_page or "prototipo-paciente-nuevo" in tools_page:
        missing.append("New patient form preview is still listed in Patient Tools")
    if 'class="dialog-x"' not in home:
        missing.append("Question dialog missing close control")
    chat_config = (SITE / "assets/js/chat-config.js").read_text(encoding="utf-8")
    relay = "https://faas-sfo3-7872a1dd.doserverless.co/api/v1/web/fn-28576995-9554-46d3-b295-f26e06bcbfaf/chat/cbc"
    if f'var CHAT_ENDPOINT = "{relay}";' not in chat_config:
        missing.append("CHAT_ENDPOINT must be the live relay URL")
    slots = "https://faas-sfo3-7872a1dd.doserverless.co/api/v1/web/fn-28576995-9554-46d3-b295-f26e06bcbfaf/slots/open"
    if f'var SLOTS_ENDPOINT = "{slots}";' not in chat_config:
        missing.append("SLOTS_ENDPOINT must be the live openings URL")
    book_slots = (SITE / "visit/chat/book/index.html").read_text(encoding="utf-8")
    book_slots_es = (SITE / "es/visita/chat/reservar/index.html").read_text(encoding="utf-8")
    if "Live chat is offline right now." not in book_slots or "General questions only." not in book_slots:
        missing.append("English booking chat missing the offline fallback")
    if "El chat en vivo no está disponible en este momento." not in book_slots_es or "Solo preguntas generales." not in book_slots_es:
        missing.append("Spanish booking chat missing the offline fallback")
    if 'data-chat-composer hidden' not in book_slots:
        missing.append("Booking chat composer must stay hidden until the relay is healthy")
    if "Searching for next appointments" not in book_slots or "Open times will appear here soon." not in book_slots or 'data-slots' not in book_slots:
        missing.append("English booking page missing the open-times box")
    if "Buscando las próximas citas" not in book_slots_es or "Pronto verá aquí los horarios disponibles." not in book_slots_es or 'data-slots' not in book_slots_es:
        missing.append("Spanish booking page missing the open-times box")
    if "Apple or Google" in book_slots or "Apple o a Google" in book_slots_es:
        missing.append("Speech recording disclaimer is still published")
    slots_en = book_slots.split('data-slots', 1)[-1].split("</section>", 1)[0]
    slots_es = book_slots_es.split('data-slots', 1)[-1].split("</section>", 1)[0]
    if "Chat with our office to secure one of these appointments" not in slots_en:
        missing.append("English openings list missing the chat button")
    if "Chatea con nuestra oficina para asegurar una de estas citas" not in slots_es:
        missing.append("Spanish openings list missing the chat button")
    if "Tap a time to request it." not in slots_en:
        missing.append("English openings list missing the tap-a-time line")
    if "Toque una hora para pedirla." not in slots_es:
        missing.append("Spanish openings list missing the tap-a-time line")
    if "Next new patient appointment" not in slots_en or "Next open new patient cleanings" in slots_en:
        missing.append("English openings heading must be Next new patient appointment")
    if "Próxima cita para paciente nuevo" not in slots_es or "Próximas citas de limpieza para pacientes nuevos" in slots_es:
        missing.append("Spanish openings heading must be Próxima cita para paciente nuevo")
    if "Tell us which office and time you'd like." in slots_en or 'class="slots-tell"' in slots_en or 'class="slots-secure"' in slots_en:
        missing.append("English openings list still has the duplicate office/secure lines")
    if "Díganos qué oficina y horario prefiere." in slots_es or 'class="slots-tell"' in slots_es or 'class="slots-secure"' in slots_es:
        missing.append("Spanish openings list still has the duplicate office/secure lines")
    if "data-slots-viewport" in book_slots or "data-slots-viewport" in book_slots_es:
        missing.append("Openings list must be a static list, not a scrolling viewport")

    def _main_html(text: str) -> str:
        start = text.find("<main")
        end = text.find("</main>", start)
        return text[start:end] if start >= 0 and end > start else ""

    en_main = _main_html(book_slots)
    es_main = _main_html(book_slots_es)
    if "book-office-lead" in book_slots or "book-office-first" in book_slots:
        missing.append("English booking page still has the extra office chooser")
    if "book-office-lead" in book_slots_es or "book-office-first" in book_slots_es:
        missing.append("Spanish booking page still has the extra office chooser")
    if 'data-chat-office-pick' not in book_slots or "Choose the office" not in book_slots or ">Clear<" not in book_slots:
        missing.append("English booking page missing the office picker or Clear button")
    if 'data-chat-office-pick' not in book_slots_es or "Elija la oficina" not in book_slots_es or ">Limpiar<" not in book_slots_es:
        missing.append("Spanish booking page missing the office picker or Clear button")
    if 'name="office"' not in book_slots or 'name="office"' not in book_slots_es:
        missing.append("Booking form missing the office field")
    if en_main.find('class="hours-glance"') < 0 or en_main.find("data-slots") < en_main.find('class="hours-glance"'):
        missing.append("English openings list must follow office hours")
    if es_main.find('class="hours-glance"') < 0 or es_main.find("data-slots") < es_main.find('class="hours-glance"'):
        missing.append("Spanish openings list must follow office hours")

    def _openings_follow_hours(main: str, label: str) -> None:
        stack = main.find('class="book-stack"')
        hours = main.find('class="hours-glance"')
        slots = main.find("data-slots")
        form = main.find('class="request-compact"')
        if stack < 0 or not (stack < hours < slots < form):
            missing.append(
                f"{label} openings list must follow office hours inside the booking stack, before the request"
            )

    _openings_follow_hours(en_main, "English")
    _openings_follow_hours(es_main, "Spanish")
    for page_html, label in ((en_main, "English"), (es_main, "Spanish")):
        if "Payson" not in page_html or "Springville" not in page_html or "Spanish Fork" not in page_html:
            missing.append(f"{label} booking page must still name all three offices")
    if 'id="account-chat"' not in home or " open" in home.split('id="account-chat"', 1)[-1][:80]:
        missing.append("Account chat panel missing or open in the HTML")
    if 'id="office-chat"' in home or "data-open-office-chat" in home:
        missing.append("Homepage still opens Chat with our office as a modal")
    chat_page = (SITE / "chat/index.html").read_text(encoding="utf-8")
    chat_es = (SITE / "es/chat/index.html").read_text(encoding="utf-8")
    if "data-office-chat-page" not in chat_page or "enterkeyhint=\"send\"" not in chat_page:
        missing.append("English chat landing page missing the live chat workspace")
    if "data-office-chat-page" not in chat_es or "enterkeyhint=\"send\"" not in chat_es:
        missing.append("Spanish chat landing page missing the live chat workspace")
    book_heading = (SITE / "visit/chat/book/index.html").read_text(encoding="utf-8")
    book_heading_es = (SITE / "es/visita/chat/reservar/index.html").read_text(encoding="utf-8")
    if "Request a new patient appointment" not in book_heading:
        missing.append("English appointment page heading was not updated")
    if "Solicitar una cita de paciente nuevo" not in book_heading_es:
        missing.append("Spanish appointment page heading was not updated")
    ask_page = (SITE / "patients/ask/index.html").read_text(encoding="utf-8")
    if 'data-ask-phones' not in ask_page or 'tel:+18014654490' not in ask_page:
        missing.append("Ask page missing phone fallback")
    if 'id="book-chat-form"' not in book_slots:
        missing.append("Appointment request chat form was removed")
    emma_pages = {
        "visit/chat/book/index.html": ("NEW PATIENT", "request appointment", "NEW PATIENT"),
        "es/visita/chat/reservar/index.html": ("NEW PATIENT", "request appointment", "PACIENTE NUEVO"),
        "visit/chat/change/index.html": ("EXISTING PATIENT", "change", "EXISTING PATIENT"),
        "es/visita/chat/cambiar/index.html": ("EXISTING PATIENT", "change", "PACIENTE ACTUAL"),
        "visit/forms/index.html": ("NEW PATIENT", "new patient forms", "NEW PATIENT"),
        "es/visita/formularios/index.html": ("NEW PATIENT", "new patient forms", "PACIENTE NUEVO"),
        "patients/ask/index.html": ("BOTH", "ask us", "NEW PATIENT"),
        "es/pacientes/preguntar/index.html": ("BOTH", "ask us", "PACIENTE NUEVO"),
        "visit/forms/membership/index.html": ("NEW PATIENT", "membership plan", "NEW PATIENT"),
        "es/visita/formularios/membresia/index.html": ("NEW PATIENT", "membership plan", "PACIENTE NUEVO"),
    }
    for rel, (kind, context, visible) in emma_pages.items():
        text = (SITE / rel).read_text(encoding="utf-8")
        if kind == "BOTH":
            if 'data-patient-type="NEW PATIENT"' not in text or 'data-patient-type="EXISTING PATIENT"' not in text:
                missing.append(f"{rel} missing patient type handoff")
        elif f'data-patient-type="{kind}"' not in text:
            missing.append(f"{rel} missing patient type handoff")
        if visible not in text or f'data-context="{context}"' not in text:
            missing.append(f"{rel} missing Emma context")
        if "data-emma-chat hidden" not in text:
            missing.append(f"{rel} chat must stay hidden until CHAT_ENDPOINT is set")
        talk = "¿Prefiere hablar? Llamar" if rel.startswith("es/") else "Prefer to talk? Call"
        if talk not in text:
            missing.append(f"{rel} missing call link")
    change_page = (SITE / "visit/chat/change/index.html").read_text(encoding="utf-8")
    if "We verify your identity" not in change_page:
        missing.append("Change page missing identity note")
    if '<iframe' in (SITE / "pay/index.html").read_text(encoding="utf-8"):
        missing.append("Payment page must not embed the processor")
    if "secure.cpteller.com/terminal/portal/?op=1hR6iz21BJHF" not in (SITE / "pay/index.html").read_text(encoding="utf-8"):
        missing.append("Payment URL changed")
    careers = (SITE / "about/careers/index.html").read_text(encoding="utf-8")
    empleo = (SITE / "es/nosotros/empleo/index.html").read_text(encoding="utf-8")
    if 'name="robots" content="noindex"' not in careers or 'name="robots" content="noindex"' not in empleo:
        missing.append("Careers pages missing noindex")
    if "hreflang" in careers or "hreflang" in empleo:
        missing.append("Careers pages still publish hreflang")
    sitemap = (SITE / "sitemap.xml").read_text(encoding="utf-8")
    if "/about/careers/" in sitemap or "/nosotros/empleo/" in sitemap:
        missing.append("Careers pages still in sitemap")
    about_page = (SITE / "about/index.html").read_text(encoding="utf-8")
    about_es = (SITE / "es/nosotros/index.html").read_text(encoding="utf-8")
    about_main = about_page.split("<main", 1)[1].split("</main>", 1)[0]
    about_main_es = about_es.split("<main", 1)[1].split("</main>", 1)[0]
    if "careers/" not in about_main or "Join our team" not in about_main:
        missing.append("About page missing Join our team")
    if "empleo/" not in about_main_es or "Únase a nuestro equipo" not in about_main_es:
        missing.append("Spanish About page missing Join our team")
    for rel, label in (("index.html", "Join our team"), ("es/index.html", "Únase a nuestro equipo")):
        page_html = (SITE / rel).read_text(encoding="utf-8")
        nav = page_html.split('<nav class="main-nav"', 1)[1].split("</nav>", 1)[0]
        box = page_html.split('class="home-link-list"', 1)[1].split("</ul>", 1)[0]
        if label in nav or "careers/" in nav or "empleo/" in nav:
            missing.append(f"{rel} header still links to careers")
        if label in box or "careers/" in box or "empleo/" in box:
            missing.append(f"{rel} homepage About box still links to careers")
    difference = (SITE / "visit/comfort/index.html").read_text(encoding="utf-8")
    difference_es = (SITE / "es/visita/comodidad/index.html").read_text(encoding="utf-8")
    difference_main = difference.split("<main", 1)[-1].split("</main>", 1)[0]
    difference_main_es = difference_es.split("<main", 1)[-1].split("</main>", 1)[0]
    for phrase in (
        "Guaranteed on-time appointments",
        "affordable treatment options",
        "investing significantly in continuing education",
        "Full exam for every patient",
        "Digital x-rays at 1/10 the exposure",
        "DIAGNOdent laser cavity detection",
        "VELscope oral cancer screening",
        "3D treatment animations",
        "Intraoral camera",
        "Head-and-neck exams",
        "3D cone-beam x-rays",
        ">Comfort</h2>",
        ">Value</h2>",
        ">Excellence</h2>",
    ):
        if phrase not in difference:
            missing.append(f"How we are different missing {phrase}")
    if "These are the promises we make to every family." in difference_main or 'class="promise-grid"' in difference_main:
        missing.append("How we are different still includes Our promise")
    for phrase in (
        "Citas puntuales garantizadas",
        "opciones de tratamiento asequibles",
        "invirtiendo de manera significativa en educación continua",
        "Examen completo para cada paciente",
        "Radiografías digitales a 1/10 de la exposición",
        "DIAGNOdent",
        "VELscope",
        "Animaciones 3D del tratamiento",
        "Cámara intraoral",
        "Exámenes de cabeza y cuello",
        "Radiografías 3D de haz cónico",
        ">Comodidad</h2>",
        ">Valor</h2>",
        ">Excelencia</h2>",
    ):
        if phrase not in difference_es:
            missing.append(f"Spanish difference page missing {phrase}")
    if "Estas son las promesas que hacemos a cada familia." in difference_main_es or 'class="promise-grid"' in difference_main_es:
        missing.append("Spanish difference page still includes Nuestra promesa")
    promise_page = (SITE / "about/our-promise/index.html").read_text(encoding="utf-8")
    promise_es = (SITE / "es/nosotros/nuestra-promesa/index.html").read_text(encoding="utf-8")
    if "Our promise" not in promise_page or "These are the promises we make to every family." not in promise_page:
        missing.append("Our promise page is missing its heading or intro")
    if "Nuestra promesa" not in promise_es or "Estas son las promesas que hacemos a cada familia." not in promise_es:
        missing.append("Spanish promise page is missing its heading or intro")
    if (SITE / "about/approach/index.html").exists() or (SITE / "es/nosotros/enfoque/index.html").exists():
        approach_en = (SITE / "about/approach/index.html").read_text(encoding="utf-8") if (SITE / "about/approach/index.html").exists() else ""
        if "This page has moved" not in approach_en:
            missing.append("Our approach page is still published")
    contact_page = (SITE / "contact/index.html").read_text(encoding="utf-8")
    contact_es = (SITE / "es/contacto/index.html").read_text(encoding="utf-8")
    if 'class="hours-glance"' in contact_page.split("<main", 1)[-1]:
        missing.append("English locations page still has the separate office hours box")
    if 'class="hours-glance"' in contact_es.split("<main", 1)[-1]:
        missing.append("Spanish locations page still has the separate office hours box")
    reviews_page = (SITE / "about/reviews/index.html").read_text(encoding="utf-8")
    reviews_es = (SITE / "es/nosotros/resenas/index.html").read_text(encoding="utf-8")
    if "These are our most recent reviews." not in reviews_page:
        missing.append("English reviews page missing recency line")
    if "Estas son nuestras reseñas más recientes." not in reviews_es:
        missing.append("Spanish reviews page missing recency line")
    if 'data-reviews-live hidden' not in reviews_page or 'aria-label="Live data"' not in reviews_page:
        missing.append("English reviews page missing the hidden Live pill for stored reviews")
    if 'data-reviews-live hidden' not in reviews_es or 'aria-label="Live data"' not in reviews_es:
        missing.append("Spanish reviews page missing the hidden Live pill for stored reviews")
    baird = (SITE / "about/team/robert-baird/index.html").read_text(encoding="utf-8")
    baird_es = (SITE / "es/nosotros/equipo/robert-baird/index.html").read_text(encoding="utf-8")
    if "loves working with children (he has 4)" not in baird or "takes referrals from other dentists and invested in specialist equipment" not in baird:
        missing.append("Dr. Baird bio missing restored lines")
    if "trabajar con niños (tiene 4)" not in baird_es or "referencias de otros dentistas" not in baird_es:
        missing.append("Spanish Dr. Baird bio missing restored lines")
    for rel in ("contact/index.html", "contact/payson/index.html", "contact/springville/index.html"):
        if "Next to Walmart, Starbucks." not in (SITE / rel).read_text(encoding="utf-8"):
            missing.append(f"{rel} missing Walmart, Starbucks landmark")
    for rel in ("es/contacto/index.html", "es/contacto/payson/index.html", "es/contacto/springville/index.html"):
        if "Junto a Walmart y Starbucks." not in (SITE / rel).read_text(encoding="utf-8"):
            missing.append(f"{rel} missing Spanish Walmart y Starbucks landmark")
    spanish_fork = (SITE / "contact/spanish-fork/index.html").read_text(encoding="utf-8")
    spanish_fork_es = (SITE / "es/contacto/spanish-fork/index.html").read_text(encoding="utf-8")
    if "Friday</th><td>7:00 a.m. – 2:00 p.m.</td>" not in spanish_fork:
        missing.append("Spanish Fork Friday hours are not 7:00 a.m. – 2:00 p.m.")
    if "Viernes</th><td>7:00 – 14:00</td>" not in spanish_fork_es:
        missing.append("Spanish Fork Spanish Friday hours are not 7:00 – 14:00")
    if '"dayOfWeek": "Friday", "opens": "07:00", "closes": "14:00"' not in spanish_fork:
        missing.append("Spanish Fork schema Friday hours drifted")
    privacy_policy = (SITE / "privacy-policy/index.html").read_text(encoding="utf-8")
    sms_terms = (SITE / "sms-terms/index.html").read_text(encoding="utf-8")
    for phrase in (
        "Mobile numbers and SMS opt-in consent are not shared, sold, or rented to third parties or affiliates for marketing or promotional purposes.",
        "Text messaging originator opt-in data and consent will not be shared with any third parties.",
        "Patient health information is handled under HIPAA.",
        "How we protect your information",
        "administrative, technical, and physical safeguards",
        "Access is limited to authorized staff",
        "encrypted in transit",
        "Contact us",
        "Cascade Family Dental",
        "(801) 465-4490",
        "cascade@cascadefamily.com",
        'href="../contact/index.html"',
        "822 Turf Farm Way, Suite 1",
        "1265 N. Canyon Creek Parkway",
        "1795 W. 500 S., Suite B2",
        "Office addresses:",
    ):
        if phrase not in privacy_policy:
            missing.append(f"Privacy policy missing: {phrase}")
    for phrase in (
        "Cascade Family Dental Patient Messages",
        "Appointment reminders and confirmations",
        "Patient verification and intake links",
        "Care and treatment follow-up messages",
        "Account and billing notifications",
        "Secure sign-in links for our own dentists and staff",
        "No marketing messages are sent.",
        "Message frequency varies.",
        "Message and data rates may apply.",
        "Reply STOP to opt out, HELP for help.",
        "Reply START to resubscribe.",
        "Carriers are not liable for delayed or undelivered messages.",
        'href="../privacy-policy/index.html"',
        "(801) 465-4490",
        "payson@cascadefamily.com",
    ):
        if phrase not in sms_terms:
            missing.append(f"SMS terms missing: {phrase}")
    home = (SITE / "index.html").read_text(encoding="utf-8")
    if 'href="privacy-policy/index.html"' not in home or 'href="sms-terms/index.html"' not in home:
        missing.append("Homepage footer missing privacy policy or SMS terms")
    new_patient = (SITE / "visit/forms/new-patient/index.html").read_text(encoding="utf-8")
    if 'name="sms_consent"' not in new_patient or " required" in new_patient.split('name="sms_consent"', 1)[-1][:80]:
        missing.append("New patient form missing optional SMS consent checkbox")
    if 'name="sms_consent"' in new_patient and 'checked' in new_patient.split('name="sms_consent"', 1)[0][-80:]:
        missing.append("New patient SMS consent checkbox is pre-checked")
    request_page = (SITE / "visit/chat/book/index.html").read_text(encoding="utf-8")
    if 'class="agree sms-consent"' in request_page or 'name="sms_consent" value="no" data-appointment-no-sms' not in request_page:
        missing.append("Appointment page must omit SMS consent text and record no consent")
    consent = "I agree to receive text messages from Cascade Family Dental, including appointment reminders, verification links, care follow-ups and account notifications."
    if consent not in new_patient:
        missing.append("SMS consent wording drifted")
    if "Consent is not a condition of any purchase or service." not in new_patient:
        missing.append("SMS consent missing purchase-or-service line")
    if "Message and data rates may apply." not in new_patient or "Msg &amp; data rates may apply." in new_patient:
        missing.append("SMS consent still uses the short rates line")
    opt_in = (SITE / "sms-opt-in/index.html").read_text(encoding="utf-8")
    if 'id="sms-opt-in-form"' not in opt_in or "formsubmit.co/" not in opt_in:
        missing.append("SMS opt-in page missing the working form")
    if 'name="sms_consent"' not in opt_in or 'name="phone"' not in opt_in or 'name="name"' not in opt_in:
        missing.append("SMS opt-in form missing name, phone, or consent")
    if "Message and data rates may apply." not in opt_in:
        missing.append("SMS opt-in form missing consent wording")
    if 'href="../sms-terms/index.html"' not in opt_in or 'href="../privacy-policy/index.html"' not in opt_in:
        missing.append("SMS opt-in page missing terms or privacy links")
    if 'href="sms-opt-in/index.html"' not in home:
        missing.append("Homepage footer missing SMS opt-in")
    if 'href="../sms-opt-in/index.html"' not in sms_terms:
        missing.append("SMS terms missing opt-in page link")
    site_js = (SITE / "assets/js/site.js").read_text(encoding="utf-8")
    for phrase in ('gtag("event"', "click_to_call", "booking_click", "form_name", "link_url", "page_location"):
        if phrase not in site_js:
            missing.append(f"site.js missing GA4 tracking: {phrase}")
    if missing:
        print("\n".join(missing[:40]))
        raise SystemExit(f"{len(missing)} problems")
    print(f"OK {len(list(SITE.rglob('*.html')))} html files, links resolved")


def check_header() -> None:
    """The shared header drops the leaf and the desktop appointment button."""
    samples = (
        ("index.html", "Choose office", "{name} office – ", "Clear"),
        ("es/index.html", "Elegir oficina", "Oficina de {name} – ", "Limpiar"),
        ("contact/payson/index.html", "Choose office", "{name} office – ", "Clear"),
        ("es/contacto/payson/index.html", "Elegir oficina", "Oficina de {name} – ", "Limpiar"),
        ("care/missing-teeth/implants/index.html", "Choose office", "{name} office – ", "Clear"),
        ("es/cuidado/dientes-ausentes/implantes/index.html", "Elegir oficina", "Oficina de {name} – ", "Limpiar"),
        ("services/implants.html", "Choose office", "{name} office – ", "Clear"),
    )
    problems = []
    for rel, lead, pattern, clear_word in samples:
        text = (SITE / rel).read_text(encoding="utf-8")
        header = text.split('<header class="site-header">', 1)[-1].split("</header>", 1)[0]
        if "office-switch-pic" in header or "data-office-pic" in header:
            problems.append(f"{rel} header still has the leaf control")
        expected = (
            '<span class="office-switch-lead" data-office-lead data-lead-pattern="'
            + pattern
            + '" hidden></span>'
        )
        if expected not in header:
            problems.append(f"{rel} header is missing the unselected office lead")
        if f"<em>{lead}</em>" not in header:
            problems.append(f"{rel} header is missing {lead!r}")
        if "Payson office" in header or "Oficina de Payson" in header:
            problems.append(f"{rel} header still defaults to Payson")
        if f'data-office-clear hidden>{clear_word}</button>' not in header:
            problems.append(f"{rel} header is missing {clear_word}")
        if 'class="btn desktop-only"' in header:
            problems.append(f"{rel} header still has the desktop appointment link")
        if 'class="header-locale"' not in header:
            problems.append(f"{rel} header locale group is missing")
    if problems:
        print("\n".join(problems))
        raise SystemExit(f"{len(problems)} header problems")


def main() -> None:
    if content.PAYMENT_URL != PAYMENT_PORTAL_URL:
        raise SystemExit("PAYMENT_PORTAL_URL and content.PAYMENT_URL drifted")
    if len(content.CARE_LIST) != 18:
        raise SystemExit("Care list must be exactly 18 items")
    for office_id, number in AFTER_HOURS_NUMBERS.items():
        if number:
            raise SystemExit(f"Do not publish an after-hours number for {office_id}")
    prepare_assets()
    pages = render_all()
    check_home_menu_symmetry()
    check_header()
    check_links(pages)
    print(f"Wrote {SITE}")


if __name__ == "__main__":
    main()
