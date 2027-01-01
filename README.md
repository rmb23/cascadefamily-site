# Cascade Family Dental

Static website for Cascade Family Dental (Payson, Spanish Fork, and Springville, Utah). The design follows the approved Dark Concept C: charcoal `#434343`, khaki gold `#ADA679`, a white wordmark, and a quiet, personal tone. Care is what the offices do. Learn is where a family can read before they decide.

Build the site, from the repository root:

```bash
CASCADE_MATERIALS=/path/to/materials python3 build.py
```

`CASCADE_MATERIALS` is the folder that holds the fonts, logos, and the sheets the site still publishes.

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

Web JPEGs are resized again at build time (480, 768, 1100, 1600, and the original width). EXIF was already stripped in the supplied files. Springville’s 2012 photos are not copied into the site. Office cards and office pages now use Google listing photos for Payson and Springville, so no office slot is a leaf mark.

| Photo | English | Spanish | Where |
|---|---|---|---|
| logo wordmark and leaf | `/` | `/es/` | Homepage hero. The fireplace lobby photo is not the homepage. |
| spanish-fork-lobby-01 (sofa, windows) | `/contact/spanish-fork/` | `/es/contacto/spanish-fork/` | Office-page hero. Loads immediately. Also the Spanish Fork card on Contact and on the homepage office row (lazy). |
| spanish-fork-lobby-02 | both Spanish Fork pages | both | Gallery, “Inside the office.” |
| spanish-fork-reception-01 | both Spanish Fork pages | both | Gallery. |
| spanish-fork-operatory-01 | both Spanish Fork pages, and `/about/` | matching Spanish pages | Gallery, and the About page accent. |
| spanish-fork-hallway-01 | both Spanish Fork pages | both | Gallery. |
| payson-lobby | `/about/giving-back/`, homepage and Contact office cards, both Payson pages | `/es/nosotros/comunidad/`, Spanish homepage and Contact, both Spanish Payson pages | Giving back gallery, Payson card, and the Payson office-page hero. Owner-posted Payson Google photo. |
| payson-playroom | `/about/giving-back/`, both Payson pages | matching Spanish pages | Giving back gallery, and the Payson “Inside the office” gallery. Owner-posted Payson Google photo. |
| payson-hallway | both Payson pages | both | Payson “Inside the office” gallery. Owner-posted Payson Google photo. |
| springville-reception | `/about/giving-back/`, both Springville pages | matching Spanish pages | Giving back gallery and the Springville “Inside the office” gallery. Springville reception desk; it was first published as a Payson photo. |
| springville-lobby | homepage and Contact office cards, both Springville pages | matching Spanish pages | Springville card, and the Springville office-page hero. Springville Google photo. |
| springville-operatory | both Springville pages | both | Springville “Inside the office” gallery. Springville Google photo. |
| general-detail-pendants-01 | `/care/` | `/es/cuidado/` | Accent beside the Care introduction. |
| general-detail-mirror-01 | unused after Our approach was removed | | The empty approach page is redirected to About us. |

## Assumptions

- Hours confirmed December 15, 2026. Payson and Springville: Monday 8–5, Tuesday–Thursday 7–7, Friday 7–2. Spanish Fork: Monday 8–5, Tuesday 8–7, Wednesday 8–7, Thursday 7–5, Friday 7–2. Closed Saturday and Sunday. Older public pages that said Friday 7–4, or Spanish Fork Friday 8–12, are not used. No lunch hour or holiday calendar was published, so none is invented.
- Payson is 822 Turf Farm Way, Suite 1 (the address Robert gave). The fax numbers for Payson and Springville are the ones on the current public locations page. Spanish Fork has no fax in the materials, so none is shown.
- Email addresses are payson@, spanish@, and springville@cascadefamily.com. Careers mail goes to cascade@cascadefamily.com, the address on the current “join our team” page.
- Doctors are the December 15, 2026 roster. Payson: Robert Baird, DMD; Joshua Bateman, DDS; Cameron Black, DDS; Joe Winward, DMD; Donny Allred, DDS. Spanish Fork: Kenny Dorner, DMD; Joe Winward, DMD; Donny Allred, DDS. Springville: Renn Flinders, DMD; Matt Clark, DDS; Mark Jensen, DMD. Winward and Allred appear at both Payson and Spanish Fork. Baird, Bateman, Winward, Clark, Flinders, and Jensen have photos in the repo. The other cards use initials. Dr. Jensen’s team card uses his headshot; his biography page also shows the family photo. No other doctors, and no one is listed at an HQ clinic.
- The first patient date (January 2, 2008, Payson) and the Springville opening (2010) are stated. The year Spanish Fork opened is not stated. Dr. Joe Winward’s biography closes by naming Spanish Fork.
- How we are different (`/visit/comfort/` and `/es/visita/comodidad/`) has Comfort, Value, and Excellence columns. Comfort keeps the waterfall, tree house, massage chairs, headphones, warm towel, changing table, happy visits around ages 2 to 4, and evening hours Tuesday–Thursday. Value includes “Guaranteed on-time appointments” and “affordable treatment options.” Excellence lists the full exam, digital x-rays at 1/10 the exposure, DIAGNOdent, VELscope, 3D treatment animations, the intraoral camera, head-and-neck exams, and 3D cone-beam x-rays, and says the staff is investing significantly in continuing education. Saturday hours, round-the-clock emergency care, a percentage off, and product discounts are not claimed. Payson and Springville say “Next to Walmart, Starbucks.” Dr. Baird’s biography says he loves working with children (he has 4) and that he takes referrals from other dentists and invested in specialist equipment.
- Membership and Medicare pages tell people to call for current terms. They do not list exam or x-ray prices, and those plan PDFs are not published.
- The on-screen new-patient forms are the ones to use. The printable new-patient PDFs are not published, because the English file promises a free replacement and the Spanish file names a braces brand. The Utah water fluoridation PDF is hosted at `/images/WaterFluoridationLevelsUtah.pdf`. The first pages list community water fluoride levels from the Utah Division of Drinking Water (updated August 25, 2025), with four fallback entries from the Utah Dental Association (April 16, 2025). The last page is the ADA fluoride supplement dosage table. The English and Spanish fluoride pages link to that PDF.
- Fluoride copy says water naturally contains fluoride, and that toothpaste and varnish are used. It does not discuss a ban or a controversy.
- Fillings copy compares tooth-colored composite and silver amalgam as materials. It does not discuss composition or toxicity.
- The English and Spanish on-screen new-patient forms are the supplied phone designs. They do not match each other line for line (for example the late-cancel window and the collection percentage). Both are reproduced as designed, not reconciled. Nothing typed into them is submitted.
- The team handbook is not published. The Giving Back page names local causes, humanitarian trips, and $387,273 in service for the last year as of December 2026. Our promise is its own page. Our approach was removed because the page had no copy.
- Sedation instruction sheets are not published. The 2011 oral surgery packet is not published. The English extraction sheet that mentioned a personal cell phone is not published. Post-op topics without a finished sheet ask the family to call and do not include draft instructions.
- There is no single practice phone number. Call opens a dialog with the three office numbers. The mobile header and the sticky bar do the same.
- Online booking and online form submission are not connected to any server. The book page is a list of phone numbers.
- Google review and old survey links were not republished. They were incomplete and out of date.
- No map is embedded. Each office links to a Google Maps search so the page does not load a third-party frame.
- This repository is not connected to a Cloudflare Pages project, and no Cloudflare token is available here. `.github/workflows/pages.yml` deploys `site/` with `actions/deploy-pages` on every push to `main`. The workflow is on `main`, but GitHub returned “Resource not accessible by integration” when the action tried to create the Pages site, and this environment’s token gets the same 403 from the Pages API. Someone with admin access on the repository has to turn on Pages (source: GitHub Actions) before a public URL exists. DNS and `www.cascadefamily.com` were not changed.
- Old `/about/index.html` is the new About page, not a redirect, because a static host cannot serve `/about/` and also 301 `/about/index.html` somewhere else. The About page links on to How we are different and Our promise. Every other old HTML path in the inventory map has a `_redirects` rule and a small HTML refresh page.
- Spanish pages do not carry a “translation under review” banner.

## Placeholders still open

- Remaining doctor biographies and portraits.
- Open Dental payment portal URL.
- Online form submission and online booking.
- Post-op sheets that are not ready yet, including sedation instructions. Those pages ask families to call.
- A current Medicare sheet, and a Spanish edition of it.
- Public review links, including Spanish Fork.
- An office video library. The old Flash games and the empty “coming soon” service stubs are not republished.
- Confirmation that Botox is offered at a given office. The page tells people to ask, and it does not give after-care.
