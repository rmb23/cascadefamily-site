# -*- coding: utf-8 -*-
"""Before-and-after slots and the photos the old public site actually showed."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "_data" / "before_after.yml"


@lru_cache(maxsize=1)
def load() -> dict:
    return yaml.safe_load(DATA.read_text(encoding="utf-8"))


def _labels(en: bool) -> tuple[str, str, str, str]:
    if en:
        return "Before", "After", "Photos coming soon", "Before and after"
    return "Antes", "Después", "Fotos próximamente", "Antes y después"


def _pair(ctx, e, item: dict, service: str) -> str:
    en = ctx.lang == "en"
    before_l, after_l, soon, both = _labels(en)
    before = (item.get("before") or "").strip()
    after = (item.get("after") or "").strip()
    if not before and not after:
        return (
            f'<figure class="ba ba-slot">'
            f'<div class="ba-ph"><p>{e(soon)}</p></div>'
            f'<div class="ba-ph"><p>{e(soon)}</p></div>'
            f'<figcaption><span>{e(before_l)}</span><span>{e(after_l)}</span></figcaption>'
            f'</figure>'
        )
    def img(name: str, side: str) -> str:
        alt = f"{service}, {side}" if service else side
        return (
            f'<img src="{ctx.a("/assets/gallery/" + name)}" alt="{e(alt)}" '
            f'width="500" height="281" loading="lazy" decoding="async">'
        )
    if before and after:
        return (
            f'<figure class="ba ba-archive">'
            f'{img(before, before_l)}{img(after, after_l)}'
            f'<figcaption><span>{e(before_l)}</span><span>{e(after_l)}</span></figcaption>'
            f'</figure>'
        )
    label = both if item.get("single") == "both" else before_l
    return (
        f'<figure class="ba ba-archive ba-single">'
        f'{img(before or after, label)}'
        f'<figcaption><span>{e(label)}</span></figcaption>'
        f'</figure>'
    )


def _group(ctx, e, title: str, figures: list[str]) -> str:
    return (
        f'<div class="ba-group"><h3>{e(title)}</h3>'
        f'<div class="ba-grid">{"".join(figures)}</div></div>'
    )


def render_slots(ctx, e) -> str:
    en = ctx.lang == "en"
    blocks = []
    for group in load().get("slots") or []:
        title = group["doctor"] if en else group.get("doctor_es") or group["doctor"]
        figures = [_pair(ctx, e, pair, "") for pair in group.get("pairs") or []]
        blocks.append(_group(ctx, e, title, figures))
    return "".join(blocks)


def archived_groups(ctx, e, page: str) -> str:
    en = ctx.lang == "en"
    grouped: list[tuple[str, list[str]]] = []
    index: dict[str, int] = {}
    for item in load().get("archived") or []:
        if page not in (item.get("pages") or []):
            continue
        service = item["service"] if en else item.get("service_es") or item["service"]
        if service not in index:
            index[service] = len(grouped)
            grouped.append((service, []))
        grouped[index[service]][1].append(_pair(ctx, e, item, service))
    return "".join(_group(ctx, e, title, figures) for title, figures in grouped)


def render_archived(ctx, e, page: str) -> str:
    body = archived_groups(ctx, e, page)
    if not body:
        return ""
    en = ctx.lang == "en"
    heading = "Before and after" if en else "Antes y después"
    return f'<section class="section"><div class="wrap"><h2>{e(heading)}</h2>{body}</div></section>'


def render_cosmetic(ctx, e) -> str:
    en = ctx.lang == "en"
    heading = "Before and after" if en else "Antes y después"
    return (
        f'<section class="section"><div class="wrap"><h2>{e(heading)}</h2>'
        f'{render_slots(ctx, e)}{archived_groups(ctx, e, "/cosmetic/")}'
        f'</div></section>'
    )
