#!/usr/bin/env python3
"""Refresh office reviews from the Places API (New).

Google returns at most five reviews per place, and it chooses those five
by relevance, not as a complete newest-first list. This script keeps the
five-star reviews that have text and sorts them by publishTime, newest
first. The site shows the first three.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "_data" / "google_reviews.json"
OFFICES = ("payson", "spanish_fork", "springville")


def display_name(full: str) -> str:
    parts = [part for part in full.split() if part]
    if not parts:
        return "Google user"
    if len(parts) == 1:
        return parts[0]
    return f"{parts[0]} {parts[-1][0]}."


def fetch_place(place_id: str, key: str) -> dict:
    request = urllib.request.Request(
        f"https://places.googleapis.com/v1/places/{place_id}",
        headers={
            "X-Goog-Api-Key": key,
            "X-Goog-FieldMask": "reviews,googleMapsUri",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode())


def main() -> int:
    key = os.environ.get("GOOGLE_PLACES_API_KEY", "").strip()
    if not key:
        print("GOOGLE_PLACES_API_KEY is not set. The reviews file was not changed.")
        print("Robert needs a Google Cloud project, Places API (New) enabled,")
        print("an API key restricted to that API, and the repo secret GOOGLE_PLACES_API_KEY.")
        return 0
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for office_id in OFFICES:
        office = data[office_id]
        try:
            payload = fetch_place(office["place_id"], key)
        except urllib.error.HTTPError as exc:
            print(f"{office_id}: HTTP {exc.code}")
            return 1
        except urllib.error.URLError as exc:
            print(f"{office_id}: {exc.reason}")
            return 1
        kept = []
        for item in payload.get("reviews") or []:
            rating = int(item.get("rating") or 0)
            text = ((item.get("text") or {}).get("text") or "").strip()
            if rating != 5 or not text:
                continue
            author = item.get("authorAttribution") or {}
            shown = author.get("displayName") or "Google user"
            published = item.get("publishTime") or ""
            kept.append({
                "reviewer_name_as_shown": shown,
                "display_name": display_name(shown),
                "rating": 5,
                "date": published[:10],
                "date_label": published[:10],
                "text": text,
                "author_url": author.get("uri") or "",
                "source": "Google Places API (New)",
            })
        kept.sort(key=lambda review: review["date"], reverse=True)
        office["reviews"] = kept[:5]
        maps = payload.get("googleMapsUri")
        if maps:
            office["google_maps_url"] = maps
        print(f"{office_id}: kept {len(office['reviews'])} five-star reviews")
    data["generated"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    # Keep each office's stored rating, review_count, and review_count_read.
    data["notes"] = (
        "Places API (New) returns at most 5 reviews per place. Google chooses "
        "those five by relevance, not as every newest review. This file keeps "
        "the five-star reviews that include text, sorted by publishTime, newest "
        "first. The office pages show the first three. Rating, review_count, "
        "and review_count_read stay as last read from each office's Google Maps listing."
    )
    DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
