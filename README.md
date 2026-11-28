# Cascade Family Dental

Static website for Cascade Family Dental (Payson, Spanish Fork, and Springville, Utah). The design follows the approved Dark Concept C: charcoal `#434343`, khaki gold `#ADA679`, a white wordmark, and a quiet, personal tone. Care is what the offices do. Learn is where a family can read before they decide.

Build the site, from the repository root:

```bash
python3 build.py
```

The finished site is written to `site/`. Open `site/index.html` or serve that folder. Internal links are relative, so the same files work at the root of a host or under a project path such as `*.pages.dev` or `rmb23.github.io/cascadefamily-site`.

Settled wording Robert has already decided is in [CONTENT_DECISIONS.md](CONTENT_DECISIONS.md). Check it before adding clinical copy.

## Swap the payment link

Online bill pay still uses the CPTeller page from the current public site. Open Dental’s payment portal URL does not exist yet. Change one constant and rebuild:

```python
# build.py
PAYMENT_PORTAL_URL = "https://secure.cpteller.com/terminal/portal/?op=1hR6iz21BJHF"
```

The build copies that value into `site/assets/js/payment.js` as `PAYMENT_PORTAL_URL` and into the Pay a bill button. `content.py` keeps the same URL; the build stops if the two copies drift.

## Photos

Web JPEGs are resized again at build time (480, 768, 1100, 1600, and the original width). EXIF was already stripped in the supplied files. Springville’s 2012 photos are not copied into the site. Payson has no approved photo, so those slots are a leaf mark and the words “Photograph coming soon.”

| Photo | English | Spanish | Where |
|---|---|---|---|
| spanish-fork-lobby-03 (fireplace) | `/` | `/es/` | Homepage hero. Loads immediately. |
| spanish-fork-lobby-01 (sofa, windows) | `/contact/spanish-fork/` | `/es/contacto/spanish-fork/` | Office-page hero. Loads immediately. Also the Spanish Fork card on Contact and on the homepage office row (lazy). |
| spanish-fork-lobby-02 | both Spanish Fork pages | both | Gallery, “Inside the office.” |
| spanish-fork-reception-01 | both Spanish Fork pages | both | Gallery. |
| spanish-fork-operatory-01 | both Spanish Fork pages, and `/about/` | matching Spanish pages | Gallery, and the About page accent. |
| spanish-fork-hallway-01 | both Spanish Fork pages | both | Gallery. |
| general-detail-pendants-01 | `/care/` | `/es/cuidado/` | Accent beside the Care introduction. |
| general-detail-mirror-01 | `/about/approach/` | `/es/nosotros/enfoque/` | Accent beside the approach introduction. |

## Assumptions

- All three offices share one schedule, as Robert stated: Monday 8–5, Tuesday–Thursday 7–7, Friday 7–2, Saturday and Sunday closed. No lunch hour or holiday calendar was published, so none is invented.
- Payson is 822 Turf Farm Way, Suite 1 (the address Robert gave). The fax numbers for Payson and Springville are the ones on the current public locations page. Spanish Fork has no fax in the materials, so none is shown.
- Email addresses are payson@, spanish@, and springville@cascadefamily.com. Careers mail goes to cascade@cascadefamily.com, the address on the current “join our team” page.
- Doctors are name cards only. The roster is the one Robert gave: Cameron Black in Payson; Joseph Winward, Donnie Allred, and Kenny Dorner in Spanish Fork; Ren Flinders, Matthew Clark, and Mark Jensen in Springville. Robert Baird is listed as founder and is not assigned to a chair. No degrees, biographies, or portraits were written or borrowed. Older website biographies were not reused, because the office assignments have changed.
- “Dentist” is used as the role. No DMD, DDS, or other credential is added.
- The first patient date (January 2, 2008, Payson) and the Springville opening (2010) come from the team handbook history. The year Spanish Fork opened was not in the materials, so it is not stated.
- Comfort items (waterfall, tree house, massage chairs, headphones, warm towel, changing table, happy visits around ages 2 to 4, evening hours Tuesday–Thursday) are the ones already on the public site. These are not claimed: Saturday hours, a guarantee of running on time, 24/7 emergency care, a post-op phone call from the doctor, Diagnodent, VELscope, Invisalign certification, Nobel Biocare, “no referrals,” 40% off membership, or 50% off Sonicare or Waterpik.
- Membership prices and the 30% discount are copied from the Membership Discount Plan PDF dated 7/15/2022, and the page says to call to confirm they are current. The Medicare sheet is the file in hand, labeled Version 10/23/2019, not a 2017 reprint. There is no Spanish Medicare PDF.
- The English new-patient PDF is the working file from `www.cascadefamily.com/tools/NewPatientForm.pdf`. The Spanish new-patient PDF and the other clinical sheets are the new-logo files supplied for this site. The old fluoride PDFs are not hosted.
- Fluoride copy states that Utah stopped adding fluoride to public water in May 2025, and points families to fluoride toothpaste and in-office varnish, consistent with American Dental Association guidance. It does not cite a specific ADA URL that might go stale.
- Fillings copy compares tooth-colored composite and silver amalgam in neutral terms and does not repeat the old page’s mercury claims.
- The English and Spanish on-screen new-patient forms are the supplied phone designs. They do not match each other line for line (for example the late-cancel window and the collection percentage). Both are reproduced as designed, not reconciled. Nothing typed into them is submitted.
- “We don’t sell, we educate,” the mission, the motto, the concierge principle, and Giving Back are quoted in full from the handbook capture, including original spelling. The Giving Back capture itself was a condensed paragraph of a longer handbook page, and it names internal assistance programs (including a church discount, a job-loss arrangement, and care for foster children). It is published because the brief required the verbatim principle. Families are told to call rather than assume a discount. The public Giving Back page also retells the community list from the current website and labels the “over $100,000” figure as a historical note from that site.
- Sedation instruction sheets were not in the form set (the portal copies were scans and were not included). The oral surgery packet is linked instead. Post-op topics without a finished sheet say “Coming soon. Call us with any questions.” and do not include draft instructions.
- There is no single practice phone number. Call opens a dialog with the three office numbers. The mobile header and the sticky bar do the same.
- Online booking and online form submission are not connected to any server. The book page is a list of phone numbers.
- Google review and old survey links were not republished. They were incomplete and out of date.
- No map is embedded. Each office links to a Google Maps search so the page does not load a third-party frame.
- This repository is not connected to a Cloudflare Pages project, and no Cloudflare token is available here. `.github/workflows/pages.yml` deploys `site/` with `actions/deploy-pages` on every push to `main`. The workflow is on `main`, but GitHub returned “Resource not accessible by integration” when the action tried to create the Pages site, and this environment’s token gets the same 403 from the Pages API. Someone with admin access on the repository has to turn on Pages (source: GitHub Actions) before a public URL exists. DNS and `www.cascadefamily.com` were not changed.
- Old `/about/index.html` is the new About page, not a redirect, because a static host cannot serve `/about/` and also 301 `/about/index.html` somewhere else. The About page links on to Our approach. Every other old HTML path in the inventory map has a `_redirects` rule and a small HTML refresh page.
- Spanish pages carry the note “Traducción en revisión.” Handbook quotations stay in English on those pages so the official wording is not shortened.

## Placeholders still open

- Payson and Springville photography.
- Doctor biographies and portraits.
- Open Dental payment portal URL.
- Online form submission and online booking.
- Post-op sheets marked “Coming soon,” including sedation instructions.
- A current Medicare sheet, and a Spanish edition of it.
- Public review links, including Spanish Fork.
- An office video library. The old Flash games and the empty “coming soon” service stubs are not republished.
- Confirmation that Botox is offered at a given office. The page tells people to ask, and it does not give after-care.
