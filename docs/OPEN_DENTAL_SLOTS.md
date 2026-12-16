# Open Dental slots for new-patient cleanings

The booking pages (`/visit/chat/book/` and `/es/visita/chat/reservar/`) show a display-only box of the next open new-patient cleaning times. The box does not select a time. The visitor tells Emma which office and time they want in chat.

There is no chat-flow document besides this one. The book-page chat contract is here.

## What the page does

On page load the site calls `SLOTS_ENDPOINT` **once**, for every patient-facing office. There is no timer, no scheduled poll, and no second fetch when the office picker changes.

Until that response arrives, the box shows an animated loader: gently pulsing skeleton rows for each office, animated dots, and the line `Looking for next available appointment times` / `Buscando los próximos horarios disponibles`. If the visitor prefers reduced motion, the skeletons and dots stay still. The loader is only for this one page-load lookup. There is no polling.

Then the box lists **Payson, Springville, and Spanish Fork**. Each office has two plain-text lines, `Adults` / `Kids` (`Adultos` / `Niños`), with that audience’s next openings (up to four, date and time in America/Denver). The three offices match. Times are text, not buttons, and nothing in the box can be clicked.

The office picker in the form still chooses where the request goes. Until an office is chosen, the box shows all three. Choosing an office filters the already-loaded list to that office’s Adults and Kids lines. Changing the picker filters again. Clearing the picker shows all three again. None of that starts a new fetch.

The box sits on the right, below the form. On a narrow screen it stacks under the form. Under the times: `Tell Emma which office and time you'd like.` / `Dígale a Emma qué oficina y horario prefiere.`

If `SLOTS_ENDPOINT` is empty, the request fails, or it does not return within about 10 seconds, the box shows only:

- English: `Open times will appear here soon. Begin a chat and we'll find a time that works for you.`
- Spanish: `Pronto verá aquí los horarios disponibles. Inicie un chat y le buscaremos un horario que le convenga.`

The site never invents example times. `SLOTS_ENDPOINT` stays `""` in `src/js/chat-config.js` until the function URL exists.

## Emma's first question

On this page Emma's **first** chat message, before she offers times, is:

- English: `Is this for you or for a child?`
- Spanish: `¿Es para usted o para un niño?`

New-patient cleaning length and which providers can see the patient differ for a child and an adult. The lookup must tag every slot so Emma can offer the matching ones after that answer.

The on-page box shows both audiences, as the Adults and Kids lines under each office. It does not hide one audience. Emma still uses the tag after the visitor answers, so she offers only the matching times.

## Offices

Look up and display only these three patient offices:

| Office | Id the site uses |
|---|---|
| Payson | `payson` |
| Springville | `springville` |
| Spanish Fork | `spanish_fork` |

Headquarters is administrative only. It does not book patients. Exclude HQ from the lookup, from the slots box, and from this feed.

## Response

JSON array. Each item is only:

| Field | Meaning |
|---|---|
| `office` | `payson`, `springville`, or `spanish_fork` |
| `date` | Calendar date of the opening |
| `time` | Clock time of the opening |
| `start` | ISO-8601 start instant |
| `minutes` | Length of that opening |
| `type` | Always `new_patient_cleaning` |
| `audience` | `adult` or `child` |

No patient names, ids, phones, chart numbers, or other patient details.

## Server

Ned's DigitalOcean Functions namespace `cascade-chat` (`sfo3`) owns this. The site only reads it.

- Read-only. The function calls Open Dental `GET /appointments/Slots` for appointment type **new patient cleaning**, for the next ~14 days.
- Filter by that office's clinic, providers, and operatories. Child and adult slots can differ in length and in which providers are eligible. Tag each returned slot with `audience`.
- One call from the page covers all three offices. A short server cache (1–2 minutes) may absorb repeat loads of the same page. Do not schedule a poll.
- CORS limited to `cascadefamily.com`.
- Open Dental keys live in the function environment, never in the site, the repo, or this document.

## Still open

- New-patient cleaning length for an adult, and for a child.
- Which providers and operatories belong to each of the three offices, for adult visits and for child visits.
