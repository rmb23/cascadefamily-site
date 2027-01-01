# Content decisions

Settled wording for the Cascade Family Dental site. Future edits should follow this file.

## Fillings

Silver amalgam and tooth-colored composite may be compared as materials. Do not mention mercury. Do not call either material poisonous, toxic, or safe in a way that argues about toxicity.

## Fluoride

Water naturally contains fluoride. Fluoride toothpaste and fluoride varnish are fine to mention. Do not mention a Utah ban, a date in May 2025, or a fluoride controversy. The patient PDF at `/images/WaterFluoridationLevelsUtah.pdf` lists Utah community water fluoride levels from the Utah Division of Drinking Water (updated August 25, 2025), with four fallback entries from the Utah Dental Association (April 16, 2025), followed by the ADA fluoride supplement dosage table on the last page. The English and Spanish fluoride pages link to that PDF.

## Aligner braces

Say “aligner braces” in English and “frenos con alineadores” in Spanish. Do not name a brand, and do not claim a certification.

## Implants

Do not name implant brands.

## Home-care products

Do not name powered toothbrush or water-flosser brands, and do not offer a product discount.

## Care list

The Care page is one alphabetical list of 18 services, sorted by the language of the page. It includes Teledental and emergency care. It does not include gum surgery, gum grafts, a gum lift, or a sinus lift. Bone grafts stay with implants.

## Teledental

Cascade Teledental is for urgent dental concerns that cannot wait for an in-person visit. It is not for routine checkups or general questions. The room opens at https://cascade.doxy.me/cascade during headquarters hours. The public page stays /visit/video-visits/.

## Botox and fillers

The service page is one or two sentences. Do not publish a Botox after-care sheet.

## After hours

Do not publish an after-hours phone number. The public line is: “For after-hours emergencies, call your office; the recorded message will direct you to the on-call doctor.” The Spanish line is: “Para emergencias fuera de horario, llame a su oficina; el mensaje grabado le indicará al doctor de turno.”

## After a visit

Extractions: “Eat softer foods for the first day. After that, listen to your body.”

Lower wisdom teeth: also avoid hard chewing and anything that could hit the jaw for 4 to 6 weeks.

Implants and bone grafts: take it easy the first day, then avoid chewing on that area for about a week while the gums heal.

Do not promise a free replacement after a filling. The English extraction sheet that mentioned a personal cell phone is not published. The 2011 oral surgery packet is not published.

## New patient form

The guided preview at /forms/new-patient-prototype/ is English only and does not send or store answers. Sex (Male / Female) was added at Robert's request on December 15, 2026, in Patient Information immediately after Birth date. The paper form has no sex field. It is used only to hide Health History question 4 when Male is chosen. The two paper signature blocks are one step in the preview; that one signature is shown in both spots on the thumbnail.

## New patient form (production)

Version 3 adds optional `insurance_card_front` and `insurance_card_back` file inputs (photo, HEIC, or PDF, 10 MB total) on a multipart post. `payload_json` records `insurance_card_front_filename` and `insurance_card_back_filename`. Office is required and is only `payson`, `springville`, or `spanish_fork`. The existing `insurance_primary_*` and `insurance_secondary_*` names stay the same.

## Privacy policy and text messages

`/sms-opt-in/` is the public text-message opt-in form. It posts to the same FormSubmit inbox as the other website forms and records `sms_consent` as yes or no. `/privacy-policy/` is the public privacy policy. `/sms-terms/` is the Text Messaging Terms page for the program Cascade Family Dental Patient Messages. Both are linked in the footer. The privacy policy includes Contact us and How we protect your information. SMS terms list every message type and state that no marketing messages are sent. Forms that collect a patient phone number include an optional, unchecked SMS consent checkbox. Consent is stored with the submission when the form is sent. The checkbox is not required to submit. Consent is not a condition of any purchase or service.

## Online forms and payment

The homepage Make a payment tile links to the secure card page. Patient forms are emailed to the office when they are sent. Message Emma and the membership form are version 2. The sports mouth-guard form was removed. Office on every form is required and is only `payson`, `springville`, or `spanish_fork`. The new-patient form stays version 3.

## Doctors

The December 15, 2026 roster is the only one to list. Payson: Robert Baird, DMD; Joshua Bateman, DDS; Cameron Black, DDS; Joe Winward, DMD; Donny Allred, DDS. Spanish Fork: Kenny Dorner, DMD; Joe Winward; Donny Allred. Springville: Renn Flinders, DMD; Matt Clark, DDS; Mark Jensen, DMD. A doctor who sees patients at two offices is listed on both. Dave Hadley is not on the site. No doctor is listed at an HQ clinic.

## Prices

Do not publish “at no charge” exams or x-rays, a percentage off, a coupon, or round-the-clock care. Membership and Medicare pages tell people to call for current terms.

## December 15, 2026 call

Do not add a CNAME or point a custom domain until Robert says DNS points at GitHub Pages.

Do not market “family-owned in Utah County,” and do not sell the practice as three offices. Each office is the patient’s home office. Office pages and the office picker stay.

Do not call the question panel a virtual assistant, an automated assistant, or a bot on the public pages. Do not say a team member confirms every appointment, and do not say the team will contact the patient to confirm a time. Patients chat with the office to secure an appointment. Do not claim a form books the visit by itself.

Homepage jobs are get to know us, learn, and patient tools. The question tasks are request an appointment, modify an appointment, and new patient form. Do not use the words cancel or cancelar for an appointment. Make a payment goes to the existing payment page.

Marketing may say: we don’t sell, we educate; no nickel-and-diming; nothing new after the numbing shot; we help maximize insurance benefits, and we accept most insurance, including Medicaid; if we run late, we track the exact times of every visit from start to finish, and we have several things in place to take care of you (Si nos atrasamos, registramos los horarios exactos de cada visita de principio a fin, y tenemos varias medidas para atenderle bien); if work fails from a technique or material error we replace it at no cost while six-month visits continue; payment plans of 4 and 12 months, some at 0% interest on approved credit; 3D cone-beam imaging; operatories like a classy family room with a waterfall, instruments out of sight, and massage chairs. Do not market the economic engine, Saturday hours, ratings, or the missed-appointment fee.

Hours confirmed December 15, 2026. Payson and Springville: Monday 8–5, Tuesday–Thursday 7–7, Friday 7–2. Spanish Fork: Monday 8–5, Tuesday 8–7, Wednesday 8–7, Thursday 7–5, Friday 7–2. Closed Saturday and Sunday. No after-hours phone number. Older public pages that said Friday 7–4, or Spanish Fork Friday 8–12, are not used. Spanish Fork Friday is 7:00 a.m.–2:00 p.m. everywhere it is shown.

## Our promise

`/about/our-promise/` and `/es/nosotros/nuestra-promesa/` are the Our promise page. How we are different stays on `/visit/comfort/` and does not repeat the promise cards.

## How we are different

`/visit/comfort/` and `/es/visita/comodidad/` are the How we are different page, in English and Spanish. Three columns sit side by side: Comfort, Value, and Excellence (Comodidad, Valor, Excelencia).

Comfort keeps the waterfall, kids’ room, massage chairs, movie, warm towel, changing table, happy visits, and evening hours.

Value includes the lines “Guaranteed on-time appointments” and “affordable treatment options,” plus convenient hours and a location next to Walmart, Starbucks, and other retail outlets. It does not restore a percentage-off membership, round-the-clock emergency care, or a product discount, and it does not name powered toothbrush or water-flosser brands.

Excellence says the staff is investing significantly in continuing education. The technology list is a full exam for every patient, digital x-rays at 1/10 the exposure, DIAGNOdent laser cavity detection, VELscope oral cancer screening, 3D treatment animations, an intraoral camera, head-and-neck exams, and 3D cone-beam x-rays.

Payson and Springville landmarks say “Next to Walmart, Starbucks.” Spanish: “Junto a Walmart y Starbucks.” Spanish Fork stays “Across the street from Walmart.”

Dr. Baird’s biography says he loves working with children (he has 4) and that he takes referrals from other dentists and invested in specialist equipment. Spanish: “Le encanta trabajar con niños (tiene 4).” and “Recibe referencias de otros dentistas e invirtió en equipo de especialista.”

## Giving back

`/about/giving-back/` and `/es/nosotros/comunidad/` keep the existing intro, then list local causes under “Local Causes Include” / “Las causas locales incluyen”. The list includes Give Kids a Smile, Utah Food Bank, Recovery Support Services (RSS) through Wasatch Behavioral Health, Utah’s Targeted Adult Medicaid dental benefit (Project FLOSS), local residential homes, and the earlier causes already on the page: local HOSA clubs, local FFA, Tintic High School sports, Payson city events, Santaquin parks and recreation, and the Payson chamber. The page states that Cascade Family Dental is the only office certified and endorsed by the VA. Humanitarian trips stay text only: staff go multiple times a year to Vietnam, Bhutan, Guatemala, Africa, and Mexico. As of December 2026, the page states $387,273 in service for the last year. Office photos from the Google Maps listings sit in the existing gallery pattern, in one row of three: the Payson lobby, the Payson kids play room, and the Springville reception desk with the stone front and pendant lights. The front storefront sign photo of Payson was removed at Robert’s request. The reception desk with the stone front and pendant lights is Springville, not Payson, and is labeled that way. The homepage office cards, the Contact office cards, and the Payson and Springville office pages use photos from each office’s own Google listing, matching the Spanish Fork layout. Do not add humanitarian-trip placeholders, HIPAA disclaimers, or a monthly Open Dental updater until that refresh is set up.
