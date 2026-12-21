# Reviews log

Each run records what the review strips show. Review sentences are copied from the file. They are not rewritten.

## 2026-12-16

Source: `_data/google_reviews.json`, generated 2026-12-15. The notes in that file say the sentences were captured verbatim from Birdeye’s public mirror of Google reviews. This run did not call the Places API. `GOOGLE_PLACES_API_KEY` is not set in this environment. Place IDs are already in the JSON: Payson `ChIJ7eL47CikTYcRk7wlKfJYB4M`, Springville `ChIJrSl1EWC9TYcR5XanmXfIPBI`, Spanish Fork `ChIJef3beuW9TYcRo2yIi5GM348`. A live refresh needs the repo secret `GOOGLE_PLACES_API_KEY` for Places API (New). `scripts/fetch_google_reviews.py` already keeps only 5-star reviews that include text. The Monday workflow `.github/workflows/google-reviews.yml` runs that script.

No stored review was below 5 stars, so none were removed from the file and no sentence was edited.

| Office | Stored 5-star with text | Shown on office pages before | Shown on office pages now | Homepage before | Homepage now |
|---|---:|---:|---:|---:|---:|
| Payson | 1 | 1 | 1 | 0 | 1 |
| Springville | 5 | 3 | 3 | 3 hand-picked | 3 newest stored |
| Spanish Fork | 3 | 3 | 3 | 3 | 3 |

Homepage previously named six 5-star reviews and skipped Payson. It now uses the same rule as the office pages: up to three stored 5-star reviews with text, so Payson’s Jessica W. review is included and Springville shows Mike U., Whitney S., and Nicole D. instead of the older hand-picked three. Payson still has a usable 5-star review, so the rating-and-link fallback is not what the page shows. The fallback remains in the code if that review is ever absent.

Buttons on the homepage strip and each office page are “Read all” and “Leave us a review” (`Leer todas` and `Déjenos una reseña`). They use each office’s stored Google review URLs. Payson’s “Read all” link stays the Maps search, because its place id is marked unconfirmed in the file.

## 2026-12-21

Source: newest reviews read 2026-12-21 from each office’s official Google Maps listing, sorted by Newest. Text, reviewer name, and relative date label were stored exactly as given. Only 5-star reviews with text were kept. HQ was out of scope. Place IDs, ratings, and button URLs were left unchanged. `generated` is 2026-12-21. The site shows the first three stored reviews for each office.

| Office | Shown | Changed |
|---|---:|---|
| Payson | 3 | 3. The previous Jessica W. card is gone. The three shown cards are Aspen Allred, Dorothy Chatwin, and Strider V. Payson now has usable 5-star reviews, so the page shows review cards rather than the rating-and-link fallback. |
| Springville | 3 | 3. The three shown cards are Bri Halls, Meg H, and Nancy Torres. The previous Mike U., Whitney S., and Nicole D. cards are no longer shown. |
| Spanish Fork | 3 | 3. The three shown cards are Kylee Nelson, Nancy Stuart, and Cory Cozzens. Nancy Stuart’s sentence is the same, but the name is no longer abbreviated and the date label is now “2 weeks ago”. Cathryn B. and Michael B. are no longer shown. |

No office was unchanged.
