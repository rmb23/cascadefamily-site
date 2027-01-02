# -*- coding: utf-8 -*-
"""Page copy for the Cascade Family Dental site. English and Spanish."""
from __future__ import annotations

import html
import json
import unicodedata
from pathlib import Path
from urllib.parse import quote

import before_after
import intake_forms

GOOGLE_REVIEWS = json.loads(
    (Path(__file__).resolve().parent / "_data" / "google_reviews.json").read_text(encoding="utf-8")
)
# Payson's place id is unconfirmed, so its "read" button uses a Maps search instead of the snapshot URL.
PAYSON_READ_REVIEWS = "https://www.google.com/maps/search/?api=1&query=Cascade+Family+Dental+822+Turf+Farm+Rd+Payson+UT"
LINE_ICON = (
    '<svg class="line-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path d="M12 3.5c1.8 2.6 5.2 3.6 5.2 8.1a5.2 5.2 0 0 1-10.4 0c0-4.5 3.4-5.5 5.2-8.1z" '
    'fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
)
GOOGLE_G = (
    '<svg class="google-g" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.4h6.5c-.3 1.5-1.1 2.7-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.7z"/>'
    '<path fill="#34A853" d="M12 24c3.2 0 5.9-1.1 7.9-2.9l-3.9-3c-1.1.7-2.4 1.2-4 1.2-3.1 0-5.7-2.1-6.6-4.9H1.4v3.1C3.4 21.3 7.4 24 12 24z"/>'
    '<path fill="#FBBC05" d="M5.4 14.4c-.2-.7-.4-1.5-.4-2.4s.1-1.6.4-2.4V6.5H1.4C.5 8.2 0 10.1 0 12s.5 3.8 1.4 5.5l4-3.1z"/>'
    '<path fill="#EA4335" d="M12 4.8c1.8 0 3.3.6 4.6 1.8l3.4-3.4C17.9 1.2 15.2 0 12 0 7.4 0 3.4 2.7 1.4 6.5l4 3.1C6.3 6.8 8.9 4.8 12 4.8z"/>'
    "</svg>"
)
CHAT_MIC_ICON = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M12 14a3 3 0 0 0 3-3V6a3 3 0 0 0-6 0v5a3 3 0 0 0 3 3zm5-3a5 5 0 0 1-10 0H5a7 7 0 0 0 6 6.9V21h2v-3.1A7 7 0 0 0 19 11h-2z"/>'
    "</svg>"
)
CHAT_SPEAK_ICON = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M4 9v6h4l5 4V5L8 9H4zm12.5 3a3.5 3.5 0 0 0-1.8-3.1v6.2A3.5 3.5 0 0 0 16.5 12zM14 4.2v2.1a6 6 0 0 1 0 11.4v2.1a8 8 0 0 0 0-15.6z"/>'
    "</svg>"
)
CHAT_SEND_ICON = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M3.4 20.6 21 12 3.4 3.4 3 10.2 15 12 3 13.8z"/>'
    "</svg>"
)
UI = {
    "en": {
        "skip": "Skip to content",
        "home": "Home",
        "visit": "Your Visit",
        "care": "Care",
        "learn": "Learn",
        "cost": "Cost & insurance",
        "about": "About us",
        "book": "Request an appointment",
        "call": "Call",
        "menu": "Menu",
        "emergency": "Emergency help",
        "contact": "Contact & hours",
        "pay": "Make a payment",
        "lang": "Español",
        "helpful": "Helpful links",
        "main_nav": "Main",
        "motto": "Consistently serving the highest in Value, Care, Excellence, & Integrity.",
        "offices": "Offices",
        "patients": "Patients",
        "hours_short": "Mon 8–5, Tue–Thu 7–7, Fri 7–2. Sat–Sun closed.",
        "rights": "Cascade Family Dental. Payson, Spanish Fork, and Springville, Utah.",
        "privacy": "Privacy",
        "call_title": "Call an office",
        "close": "Close",
        "coming_form": "This form is sent online to the office. You can also call us.",
        "hours_heading": "Hours",
        "redflag_label": "Red flag",
        "redflag": "Call 911 or go to the ER for trouble breathing or swallowing, uncontrolled bleeding, or major facial injury.",
        "learn": "Learn",
        "about_nav": "About us",
    },
    "es": {
        "skip": "Saltar al contenido",
        "home": "Inicio",
        "visit": "Su visita",
        "care": "Cuidado",
        "learn": "Aprender",
        "cost": "Costos y seguros",
        "about": "Sobre nosotros",
        "book": "Pedir cita",
        "call": "Llamar",
        "menu": "Menú",
        "emergency": "Ayuda de emergencia",
        "contact": "Contacto y horarios",
        "pay": "Hacer un pago",
        "lang": "English",
        "helpful": "Enlaces útiles",
        "main_nav": "Principal",
        "motto": "Servimos con constancia lo más alto en Valor, Cuidado, Excelencia e Integridad.",
        "offices": "Oficinas",
        "patients": "Pacientes",
        "hours_short": "Lun 8–17, mar–jue 7–19, vie 7–14. Sáb–dom cerrado.",
        "rights": "Cascade Family Dental. Payson, Spanish Fork y Springville, Utah.",
        "privacy": "Privacidad",
        "call_title": "Llamar a una oficina",
        "close": "Cerrar",
        "coming_form": "Este formulario se envía en línea a la oficina. También puede llamarnos.",
        "hours_heading": "Horario",
        "redflag_label": "Señal de alarma",
        "redflag": "Llame al 911 o vaya a urgencias si hay dificultad para respirar o tragar, sangrado que no se controla, o una lesión grave en la cara.",
        "learn": "Aprender",
        "about_nav": "Sobre nosotros",
    },
}

LINK_LABELS = {
    "en": {
        "forms": "New patient form",
        "after": "Aftercare",
        "faq": "Common questions",
        "team": "Our doctors",
        "giving": "Giving back",
        "careers": "Join our team",
    },
    "es": {
        "forms": "Formulario para pacientes nuevos",
        "after": "Cuidados posteriores",
        "faq": "Preguntas frecuentes",
        "team": "Nuestros doctores",
        "giving": "Comunidad",
        "careers": "Empleo",
    },
}

HOURS = {
    "standard": {
        "en": [
            ("Monday", "8:00 a.m. – 5:00 p.m."),
            ("Tuesday", "7:00 a.m. – 7:00 p.m."),
            ("Wednesday", "7:00 a.m. – 7:00 p.m."),
            ("Thursday", "7:00 a.m. – 7:00 p.m."),
            ("Friday", "7:00 a.m. – 2:00 p.m."),
            ("Saturday", "Closed"),
            ("Sunday", "Closed"),
        ],
        "es": [
            ("Lunes", "8:00 – 17:00"),
            ("Martes", "7:00 – 19:00"),
            ("Miércoles", "7:00 – 19:00"),
            ("Jueves", "7:00 – 19:00"),
            ("Viernes", "7:00 – 14:00"),
            ("Sábado", "Cerrado"),
            ("Domingo", "Cerrado"),
        ],
        "short": {
            "en": "Mon 8–5, Tue–Thu 7–7, Fri 7–2. Sat–Sun closed.",
            "es": "Lun 8–17, mar–jue 7–19, vie 7–14. Sáb–dom cerrado.",
        },
    },
    "spanish-fork": {
        "en": [
            ("Monday", "8:00 a.m. – 5:00 p.m."),
            ("Tuesday", "8:00 a.m. – 7:00 p.m."),
            ("Wednesday", "8:00 a.m. – 7:00 p.m."),
            ("Thursday", "7:00 a.m. – 5:00 p.m."),
            ("Friday", "7:00 a.m. – 2:00 p.m."),
            ("Saturday", "Closed"),
            ("Sunday", "Closed"),
        ],
        "es": [
            ("Lunes", "8:00 – 17:00"),
            ("Martes", "8:00 – 19:00"),
            ("Miércoles", "8:00 – 19:00"),
            ("Jueves", "7:00 – 17:00"),
            ("Viernes", "7:00 – 14:00"),
            ("Sábado", "Cerrado"),
            ("Domingo", "Cerrado"),
        ],
        "short": {
            "en": "Mon 8–5, Tue–Wed 8–7, Thu 7–5, Fri 7–2. Sat–Sun closed.",
            "es": "Lun 8–17, mar–mié 8–19, jue 7–17, vie 7–14. Sáb–dom cerrado.",
        },
    },
}


def hours_key(office_id: str | None) -> str:
    return "spanish-fork" if office_id == "spanish-fork" else "standard"


def hours_windows() -> dict:
    """Minute-of-day windows parsed from the English HOURS strings. One source for the tables and the status dot."""
    import re
    day_key = {
        "Monday": "Mon", "Tuesday": "Tue", "Wednesday": "Wed", "Thursday": "Thu",
        "Friday": "Fri", "Saturday": "Sat", "Sunday": "Sun",
    }

    def to_minutes(hour: str, minute: str, meridiem: str) -> int:
        value = int(hour)
        if meridiem == "p.m." and value != 12:
            value += 12
        if meridiem == "a.m." and value == 12:
            value = 0
        return value * 60 + int(minute)

    windows = {}
    for key, block in HOURS.items():
        office = {}
        for day, hours in block["en"]:
            if hours == "Closed":
                continue
            parts = re.findall(r"(\d{1,2}):(\d{2})\s*(a\.m\.|p\.m\.)", hours)
            if len(parts) != 2:
                raise ValueError(f"Cannot read hours for {key} {day}: {hours}")
            office[day_key[day]] = [to_minutes(*parts[0]), to_minutes(*parts[1])]
        windows[key] = office
    return windows


def teledental_status(lang: str) -> str:
    online = "Online" if lang == "en" else "En línea"
    offline = "Offline" if lang == "en" else "Fuera de línea"
    hours = "Mon–Thu 8–5, Fri 8–2" if lang == "en" else "lun–jue 8–5, vie 8–2"
    return (
        f'<span class="teledental-status">'
        f'<span class="hours-chip status-live" role="status" data-teledental-status '
        f'data-online="{e(online)}" data-offline="{e(offline)}">'
        f'<span class="status-dot" aria-hidden="true"></span>'
        f'<span class="status-word"></span></span>'
        f'<span class="teledental-hours">{e(hours)}</span></span>'
    )


def hours_rows(office_id: str | None, lang: str):
    return HOURS[hours_key(office_id)][lang]


def hours_short(office_id: str | None, lang: str) -> str:
    return HOURS[hours_key(office_id)]["short"][lang]


_DAY_SHORT = {
    "en": {
        "Monday": "Mon", "Tuesday": "Tue", "Wednesday": "Wed", "Thursday": "Thu",
        "Friday": "Fri", "Saturday": "Sat", "Sunday": "Sun",
    },
    "es": {
        "Lunes": "Lun", "Martes": "Mar", "Miércoles": "Mié", "Jueves": "Jue",
        "Viernes": "Vie", "Sábado": "Sáb", "Domingo": "Dom",
    },
}


def _compact_clock(hours: str) -> str:
    if hours in ("Closed", "Cerrado"):
        return hours
    numbers = []
    token = ""
    for ch in hours:
        if ch.isdigit():
            token += ch
        elif token:
            numbers.append(int(token))
            token = ""
    if token:
        numbers.append(int(token))
    # "8:00 a.m. – 5:00 p.m." and "8:00 – 17:00" both start with hour, minutes, hour.
    if len(numbers) >= 3:
        return f"{numbers[0]}–{numbers[2]}"
    return hours


def hours_compact(office_id: str | None, lang: str) -> list[tuple[str, str]]:
    """Group only consecutive days that share the exact same hours string."""
    groups: list[list] = []
    for day, hours in hours_rows(office_id, lang):
        short = _DAY_SHORT[lang][day]
        if groups and groups[-1][1] == hours:
            groups[-1][0].append(short)
        else:
            groups.append([[short], hours])
    rows = []
    for days, hours in groups:
        label = days[0] if len(days) == 1 else f"{days[0]}–{days[-1]}"
        rows.append((label, _compact_clock(hours)))
    return rows


def office_form_id(office) -> str:
    """Form and cookie value. spanish-fork in the page data is spanish_fork on forms."""
    return office["id"].replace("-", "_")


def hours_glance(ctx) -> str:
    """One table for all three offices, grouped from HOURS so it matches the footer."""
    en = ctx.lang == "en"
    lang = ctx.lang
    office_days = [hours_rows(office["id"], lang) for office in OFFICES]
    weekdays = [name.lower() for name in _DAY_SHORT["en"]]
    grouped = []
    for index in range(len(office_days[0])):
        day_name = office_days[0][index][0]
        clocks = tuple(_compact_clock(rows[index][1]) for rows in office_days)
        short = _DAY_SHORT[lang][day_name]
        if grouped and grouped[-1]["clocks"] == clocks:
            grouped[-1]["shorts"].append(short)
            grouped[-1]["weekdays"].append(weekdays[index])
        else:
            grouped.append({
                "shorts": [short],
                "weekdays": [weekdays[index]],
                "clocks": clocks,
            })
    body = []
    for group in grouped:
        days = group["shorts"]
        label = days[0] if len(days) == 1 else f"{days[0]}–{days[-1]}"
        cells = []
        for office, clock in zip(OFFICES, group["clocks"]):
            closed = clock in ("Closed", "Cerrado")
            cls = ' class="is-closed"' if closed else ""
            cells.append(f'<td data-office-id="{office_form_id(office)}"{cls}>{e(clock)}</td>')
        body.append(
            f'<tr data-days="{" ".join(group["weekdays"])}">'
            f'<th scope="row">{e(label)}</th>{"".join(cells)}</tr>'
        )
    cols = "".join(
        f'<col class="glance-office" data-office-id="{office_form_id(office)}">' for office in OFFICES
    )
    heads = "".join(
        f'<th scope="col" data-office-id="{office_form_id(office)}">{e(office["name"])}</th>'
        for office in OFFICES
    )
    one_heads = "".join(
        f'<span class="hours-one" data-office-id="{office_form_id(office)}">{e(office["name"])}</span>'
        for office in OFFICES
    )
    directions = "Directions" if en else "Cómo llegar"
    links = []
    for office in OFFICES:
        links.append(
            f'<td data-office-id="{office_form_id(office)}"><p class="glance-links">'
            f'<a href="tel:{office["tel"]}">{e(office["phone"])}</a>'
            f'<a href="{e(office["map"])}" target="_blank" rel="noopener">{e(directions)}</a>'
            f'</p></td>'
        )
    eyebrow = "Office hours" if en else "Horario"
    title = "All three offices at a glance" if en else "Las tres oficinas de un vistazo"
    today = "Today" if en else "Hoy"
    live_word = "Live" if en else "En vivo"
    note = (
        "Opening times a.m., closing times p.m."
        if en else
        "Apertura y cierre en horario de 24 horas."
    )
    return (
        f'<article class="hours-glance" data-hours-glance data-today-label="{e(today)}">'
        f'<p class="eyebrow">{e(eyebrow)}</p>'
        f'<h2><span class="hours-all">{e(title)}</span>{one_heads}</h2>'
        f'<p class="slots-live hours-live" data-hours-live hidden>{live_pill(live_word)}</p>'
        f'<table>'
        f'<colgroup><col class="glance-day">{cols}</colgroup>'
        f'<thead><tr><th scope="col"><span class="sr">{e("Day" if en else "Día")}</span></th>{heads}</tr></thead>'
        f'<tbody>{"".join(body)}</tbody>'
        f'<tfoot><tr><th scope="row"><span class="sr">{e("Phone" if en else "Teléfono")}</span></th>{"".join(links)}</tr></tfoot>'
        f'</table>'
        f'<p class="glance-note">{e(note)}</p>'
        f'</article>'
    )


OFFICES = [
    {
        "id": "payson",
        "name": "Payson",
        "street": "822 Turf Farm Way, Suite 1",
        "city": "Payson, UT 84651",
        "phone": "(801) 465-4490",
        "tel": "+18014654490",
        "email": "payson@cascadefamily.com",
        "fax": "(801) 465-4259",
        "near_en": "Next to Walmart, Starbucks.",
        "near_es": "Junto a Walmart y Starbucks.",
        "map": "https://www.google.com/maps/search/?api=1&query=822+Turf+Farm+Way+Suite+1+Payson+UT+84651",
        "lat": 40.0293534,
        "lng": -111.7565430,
        "doctors": ["robert-baird", "joshua-bateman", "cameron-black", "joseph-winward", "donnie-allred"],
    },
    {
        "id": "spanish-fork",
        "name": "Spanish Fork",
        "street": "1265 N. Canyon Creek Parkway",
        "city": "Spanish Fork, UT 84660",
        "phone": "(801) 794-5428",
        "tel": "+18017945428",
        "email": "spanish@cascadefamily.com",
        "fax": "",
        "near_en": "Across the street from Walmart.",
        "near_es": "Al otro lado de la calle de Walmart.",
        "map": "https://www.google.com/maps/search/?api=1&query=1265+N+Canyon+Creek+Parkway+Spanish+Fork+UT+84660",
        "lat": 40.1262905,
        "lng": -111.6408129,
        "doctors": ["kenny-dorner", "joseph-winward", "donnie-allred"],
    },
    {
        "id": "springville",
        "name": "Springville",
        "street": "1795 W. 500 S., Suite B2",
        "city": "Springville, UT 84663",
        "phone": "(801) 491-6920",
        "tel": "+18014916920",
        "email": "springville@cascadefamily.com",
        "fax": "(801) 491-6921",
        "near_en": "Next to Walmart, Starbucks.",
        "near_es": "Junto a Walmart y Starbucks.",
        "map": "https://www.google.com/maps/search/?api=1&query=1795+W+500+S+Suite+B2+Springville+UT+84663",
        "lat": 40.1601461,
        "lng": -111.6421220,
        "doctors": ["ren-flinders", "matthew-clark", "mark-jensen"],
    },
]

DOCTORS = [
    {
        "slug": "robert-baird",
        "name": "Dr. Robert Baird, DMD",
        "role_en": "Payson",
        "role_es": "Payson",
        "offices": ["payson"],
        "initials": "RB",
        "photo": "baird.jpg",
        "card_en": "Dr. Baird studied at BYU and earned his DMD at Temple University, along with degrees in healthcare business. He opened Cascade so families here could have a dentist they truly trust.",
        "card_es": "El Dr. Baird estudió en BYU y obtuvo su DMD en Temple University, junto con títulos en administración de la salud. Abrió Cascade para que las familias de aquí tuvieran un dentista en quien de verdad confiar.",
        "bio_en": [
            "Dr. Baird loves serving people and being a part of the community. He grew up in Utah and attended Brigham Young University. After BYU, Dr. Baird moved his family to Philadelphia, Pennsylvania so he could attend Temple University.",
            "While in Pennsylvania, he earned his DMD in General Dentistry, an MBA in Healthcare Administration, and an MS in Healthcare Finance.",
            "After returning to Utah, Dr. Baird worked for Dr. Pincock and then for Dr. Woodbury. He truly enjoyed this time to refine his skills and glean what he could from two very good dentists.",
            "Meanwhile, he settled his family in Payson and began working toward opening his own practice in Payson. After over a year of working on the project, he finally opened.",
            "Dr. Baird was very excited to begin a new practice in which he was able to take all that he had learned over the years and combine it with the latest advances in the dental field to create a truly unique dental experience.",
            "It is his goal to offer the best service available to you and become a dentist you truly trust and love.",
            "He loves working with children (he has 4).",
            "He takes referrals from other dentists and invested in specialist equipment.",
        ],
        "bio_es": [
            "Al Dr. Baird le encanta servir a las personas y ser parte de la comunidad. Creció en Utah y estudió en Brigham Young University. Después de BYU, el Dr. Baird se mudó con su familia a Filadelfia, Pensilvania, para asistir a Temple University.",
            "Mientras estuvo en Pensilvania, obtuvo su DMD en Odontología General, un MBA en Administración de Servicios de Salud y un MS en Finanzas de la Salud.",
            "Al regresar a Utah, el Dr. Baird trabajó con el Dr. Pincock y luego con el Dr. Woodbury. Disfrutó mucho ese tiempo para perfeccionar sus habilidades y aprender lo que pudo de dos muy buenos dentistas.",
            "Mientras tanto, estableció a su familia en Payson y empezó a trabajar para abrir su propia práctica en Payson. Después de más de un año de trabajo en el proyecto, por fin la abrió.",
            "Al Dr. Baird le entusiasmaba comenzar una práctica nueva en la que pudiera reunir todo lo que había aprendido a lo largo de los años y combinarlo con los avances más recientes de la odontología para crear una experiencia dental verdaderamente única.",
            "Su meta es ofrecerle el mejor servicio posible y ser un dentista en quien usted realmente confíe y a quien aprecie.",
            "Le encanta trabajar con niños (tiene 4).",
            "Recibe referencias de otros dentistas e invirtió en equipo de especialista.",
        ],
        "memberships": [
            "American Academy of Cosmetic Dentistry",
            "Academy of General Dentistry",
            "American Dental Association",
            "Utah Dental Association",
            "Academy of LDS Dentists",
            "Payson Chamber of Commerce",
            "Payson Community Emergency Response Team",
        ],
    },
    {
        "slug": "joshua-bateman",
        "name": "Dr. Joshua Bateman, DDS",
        "role_en": "Payson",
        "role_es": "Payson",
        "offices": ["payson"],
        "initials": "JB",
        "photo": "bateman.jpg",
        "photo_alt": "Dr. Joshua Bateman and his wife",
        "card_en": "Dr. Bateman is a general dentist caring for patients of all ages at our Payson office.",
        "card_es": "El Dr. Bateman es un dentista general que atiende a pacientes de todas las edades en nuestra oficina de Payson.",
    },
    {
        "slug": "cameron-black",
        "name": "Dr. Cameron Black, DDS",
        "role_en": "Payson",
        "role_es": "Payson",
        "offices": ["payson"],
        "initials": "CB",
        "card_en": "Dr. Black is a general dentist caring for patients of all ages at our Payson office.",
        "card_es": "El Dr. Black es un dentista general que atiende a pacientes de todas las edades en nuestra oficina de Payson.",
    },
    {
        "slug": "joseph-winward",
        "name": "Dr. Joe Winward, DMD",
        "role_en": "Payson and Spanish Fork",
        "role_es": "Payson y Spanish Fork",
        "offices": ["payson", "spanish-fork"],
        "initials": "JW",
        "photo": "winward.jpg",
        "instagram": {"url": "https://www.instagram.com/drjosephwinward/", "handle": "drjosephwinward"},
        "card_en": "Dr. Winward earned his DMD at UNLV, completed a residency year at Nellis Air Force Base and served as an Air Force dentist. He's glad to be home caring for families in Utah County.",
        "card_es": "El Dr. Winward obtuvo su DMD en UNLV, completó un año de residencia en la base Nellis de la Fuerza Aérea y sirvió como dentista de la Fuerza Aérea. Le alegra estar de vuelta cuidando a las familias del condado de Utah.",
        "bio_en": [
            "Dr. Winward is excited to be living in Utah and serving the people in this community. He grew up in Utah and attended Utah State University where he met and married the love of his life. After graduating he moved with his family to Las Vegas (UNLV) to pursue his dental education.",
            "While in Las Vegas, he earned his DMD in General Dentistry and was awarded a highly competitive scholarship through the Air Force. He was also named top clinical dentist in his team during school. After graduating from UNLV he did an additional year of residency training to be able to have experience in all aspects of general dentistry. He was named the top resident during his time at Nellis Air Force base and was awarded his number 1 choice of bases to be stationed at following his residency.",
            "Following his residency he served as a dentist in the United States Air Force in Georgia. While there he was exposed again to all aspects of dental care while serving the men and women on active duty.",
            "Once his time in the Air Force was complete he made his way back to Utah and was fortunate enough to find a great fit with Cascade Family Dental.",
            "Dr. Winward plans on using all the skills and knowledge gained in his experiences to better serve the people of Payson, Spanish Fork, and the surrounding areas.",
        ],
        "bio_es": [
            "Al Dr. Winward le entusiasma vivir en Utah y servir a las personas de esta comunidad. Creció en Utah y estudió en Utah State University, donde conoció y se casó con el amor de su vida. Después de graduarse, se mudó con su familia a Las Vegas (UNLV) para estudiar odontología.",
            "En Las Vegas obtuvo su DMD en Odontología General y recibió una beca muy competitiva de la Fuerza Aérea. También fue nombrado el mejor dentista clínico de su equipo durante la escuela. Después de graduarse de UNLV hizo un año adicional de residencia para tener experiencia en todos los aspectos de la odontología general. Fue nombrado el mejor residente durante su tiempo en la base Nellis de la Fuerza Aérea y recibió su primera opción de base para destinarse después de la residencia.",
            "Después de la residencia sirvió como dentista en la Fuerza Aérea de los Estados Unidos, en Georgia. Allí volvió a atender todos los aspectos del cuidado dental mientras servía a los hombres y mujeres en servicio activo.",
            "Cuando terminó su tiempo en la Fuerza Aérea, regresó a Utah y tuvo la fortuna de encontrar un lugar muy adecuado en Cascade Family Dental.",
            "El Dr. Winward piensa usar todas las habilidades y el conocimiento de sus experiencias para servir mejor a las personas de Payson, Spanish Fork y de las áreas cercanas.",
        ],
        "memberships": [
            "Academy of General Dentistry",
            "American Dental Association",
            "Utah Dental Association",
            "Academy of LDS Dentists",
        ],
    },
    {
        "slug": "donnie-allred",
        "name": "Dr. Donny Allred, DDS",
        "role_en": "Payson and Spanish Fork",
        "role_es": "Payson y Spanish Fork",
        "offices": ["payson", "spanish-fork"],
        "initials": "DA",
        "card_en": "Dr. Allred is a general dentist caring for patients of all ages at our Payson and Spanish Fork offices.",
        "card_es": "El Dr. Allred es un dentista general que atiende a pacientes de todas las edades en nuestras oficinas de Payson y Spanish Fork.",
    },
    {
        "slug": "kenny-dorner",
        "name": "Dr. Kenny Dorner, DMD",
        "role_en": "Spanish Fork",
        "role_es": "Spanish Fork",
        "offices": ["spanish-fork"],
        "initials": "KD",
        "card_en": "Dr. Dorner joined our Spanish Fork team in 2022 and cares for patients of all ages.",
        "card_es": "El Dr. Dorner se unió a nuestro equipo de Spanish Fork en 2022 y atiende a pacientes de todas las edades.",
    },
    {
        "slug": "ren-flinders",
        "name": "Dr. Renn Flinders, DMD",
        "role_en": "Springville",
        "role_es": "Springville",
        "offices": ["springville"],
        "initials": "RF",
        "photo": "flinders.jpg",
        "photo_alt": "Dr. Renn Flinders",
        "card_en": "Dr. Flinders is a general dentist caring for families at our Springville office.",
        "card_es": "El Dr. Flinders es un dentista general que cuida a las familias en nuestra oficina de Springville.",
    },
    {
        "slug": "matthew-clark",
        "name": "Dr. Matt Clark, DDS",
        "role_en": "Springville",
        "role_es": "Springville",
        "offices": ["springville"],
        "initials": "MC",
        "photo": "clark.jpg",
        "photo_alt": "Dr. Matthew Clark",
        "instagram": {"url": "https://www.instagram.com/drmatthewclarkdds/", "handle": "drmatthewclarkdds"},
        "card_en": "Dr. Clark is a general dentist caring for families at our Springville office.",
        "card_es": "El Dr. Clark es un dentista general que cuida a las familias en nuestra oficina de Springville.",
    },
    {
        "slug": "mark-jensen",
        "name": "Dr. Mark Jensen, DMD",
        "role_en": "Springville",
        "role_es": "Springville",
        "offices": ["springville"],
        "initials": "MJ",
        "photo": "jensen.jpg",
        "photo_alt": "Dr. Mark Jensen",
        "feature_photo": "jensen-family.jpg",
        "feature_alt_en": "Dr. Mark Jensen with his family",
        "feature_alt_es": "El Dr. Mark Jensen con su familia",
        "card_en": "Dr. Jensen joined our Springville team in 2025 and cares for patients of all ages.",
        "card_es": "El Dr. Jensen se unió a nuestro equipo de Springville en 2025 y atiende a pacientes de todas las edades.",
    },
]

ALTS = {
    "lobby-03": {
        "en": "Spanish Fork lobby with a stone fireplace and soft seating",
        "es": "Sala de Spanish Fork con chimenea de piedra y asientos",
    },
    "lobby-01": {
        "en": "Spanish Fork lobby with a leather sofa, a navy wall, and tall windows",
        "es": "Sala de espera de Spanish Fork con sofá de cuero, pared azul marino y ventanales",
    },
    "lobby-02": {
        "en": "Striped armchairs, brass side tables, and flowers in the Spanish Fork lobby",
        "es": "Sillones a rayas, mesas de latón y flores en la sala de Spanish Fork",
    },
    "reception-01": {
        "en": "Reception window at Spanish Fork, with a stone half-wall and brass pendant lights",
        "es": "Ventanilla de recepción en Spanish Fork, con media pared de piedra y lámparas de latón",
    },
    "operatory-01": {
        "en": "Treatment room at Spanish Fork with a dental chair, navy wall, stone water feature, and round mirror",
        "es": "Sala de tratamiento en Spanish Fork con sillón dental, pared azul marino, fuente de piedra y espejo redondo",
    },
    "hallway-01": {
        "en": "Hallway at Spanish Fork with brass sconces and a tray ceiling",
        "es": "Pasillo de Spanish Fork con apliques de latón y techo con molduras",
    },
    "pendants": {
        "en": "Brass pendant lights and framed art in a Cascade treatment area",
        "es": "Lámparas colgantes de latón y arte enmarcado en un área de tratamiento de Cascade",
    },
    "mirror": {
        "en": "Brass-framed mirror, a vase, and a sink in a Cascade treatment room",
        "es": "Espejo con marco de latón, un florero y un lavamanos en una sala de tratamiento de Cascade",
    },
    "payson-lobby": {
        "en": "Payson lobby with the Cascade Family Dental sign, a stone fireplace, and blue sofas",
        "es": "Sala de Payson con el letrero de Cascade Family Dental, una chimenea de piedra y sofás azules",
    },
    "payson-hallway": {
        "en": "Payson hallway with a stone wall, a console table, and brass sconces",
        "es": "Pasillo de Payson con una pared de piedra, una consola y apliques de latón",
    },
    "springville-lobby": {
        "en": "Springville reception desk with a stacked-stone front and pendant lights, beside the kids play area",
        "es": "Mostrador de recepción de Springville con frente de piedra y lámparas colgantes, junto al área de juegos",
    },
    "springville-reception": {
        "en": "Springville reception desk with a stone front and pendant lights",
        "es": "Mostrador de recepción de Springville con frente de piedra y lámparas colgantes",
    },
    "springville-operatory": {
        "en": "Springville treatment room with a dental chair, a wall-mounted screen, and a round mirror",
        "es": "Sala de tratamiento de Springville con un sillón dental, una pantalla en la pared y un espejo redondo",
    },
    "payson-playroom": {
        "en": "Payson kids play room with a slide and playhouse",
        "es": "Sala de juegos de Payson con resbaladilla y casita",
    },
}

OFFICE_CARD_PHOTOS = {
    "payson": "payson-lobby",
    "spanish-fork": "lobby-01",
    "springville": "springville-lobby",
}

# Each office page: hero photo, then the "Inside the office" gallery.
OFFICE_PAGE_PHOTOS = {
    "payson": ("payson-lobby", ["payson-playroom", "payson-hallway"]),
    "spanish-fork": ("lobby-01", ["lobby-02", "reception-01", "operatory-01", "hallway-01"]),
    "springville": ("springville-lobby", ["springville-reception", "springville-operatory"]),
}

FORM_LINKS = {
    "en": {
        "new-patient-registration.html": "/visit/forms/new-patient/",
        "new-patient-agreements.html": "/visit/forms/new-patient/commitment/",
        "health-history.html": "/visit/forms/new-patient/health/",
        "thanks.html": "/visit/forms/new-patient/done/",
        "membership-plan.html": "/visit/forms/membership/",
        "forms-index.html": "/visit/forms/",
    },
    "es": {
        "es-registro.html": "/es/visita/formularios/paciente-nuevo/",
        "es-historia-de-salud.html": "/es/visita/formularios/paciente-nuevo/historia/",
        "gracias.html": "/es/visita/formularios/paciente-nuevo/listo/",
        "forms-index.html": "/es/visita/formularios/",
        "membership-plan.html": "/visit/forms/membership/",
        "new-patient-registration.html": "/visit/forms/new-patient/",
    },
}

REDIRECTS = [
    ("/education/index.html", "/learn/"),
    ("/education/fluoride.html", "/learn/prevention-kids/fluoride/"),
    ("/education/games.html", "/learn/prevention-kids/kids-corner/"),
    ("/education/video-animations.html", "/learn/prevention-kids/kids-corner/"),
    ("/services/whitening.html", "/care/cosmetic/whitening/"),
    ("/services/veneers.html", "/care/cosmetic/veneers/"),
    ("/services/bonding.html", "/care/cosmetic/bonding/"),
    ("/services/white-spots.html", "/care/cosmetic/white-spots/"),
    ("/services/gum-lift.html", "/care/gums/gum-lift/"),
    ("/services/cosmetic-dentistry.html", "/care/cosmetic-dentistry/"),
    ("/services/implants.html", "/care/missing-teeth/implants/"),
    ("/services/dentures.html", "/care/missing-teeth/dentures/"),
    ("/services/oral-surgery.html", "/care/missing-teeth/extractions/"),
    ("/services/tooth-colored-fillings.html", "/care/restorative/fillings/"),
    ("/services/chipped-teeth.html", "/care/restorative/chipped-teeth/"),
    ("/services/restorative-procedures.html", "/care/restorative-procedures/"),
    ("/services/endodontics.html", "/care/restorative/root-canals/"),
    ("/services/periodontic-care.html", "/care/gums/gum-disease/"),
    ("/services/orthodontics.html", "/learn/orthodontics/"),
    ("/services/invisilign.html", "/care/orthodontics/aligners/"),
    ("/services/adult-braces.html", "/care/adult-braces/"),
    ("/services/pediatric-dentistry.html", "/care/prevention-kids/children/"),
    ("/services/comprehensive-exam.html", "/care/prevention-kids/checkups/"),
    ("/services/migraine-prevention.html", "/care/migraine-tmj/"),
    ("/tools/patient-forms.html", "/visit/forms/"),
    ("/patients/forms/", "/visit/forms/"),
    ("/es/pacientes/formularios/", "/es/visita/formularios/"),
    ("/tools/payment.html", "/pay/"),
    ("/tools/schedule.html", "/visit/chat/book/"),
    ("/tools/compare-locations.html", "/contact/"),
    ("/feedback.html", "/about/reviews/"),
    ("/tools/PaysonSurvey.html", "/about/reviews/"),
    ("/tools/SpringvilleSurvey.html", "/about/reviews/"),
    ("/tools/comment.html", "/about/reviews/"),
    ("/es/nosotros/comentarios/", "/es/nosotros/resenas/"),
    ("/about/locations.html", "/contact/"),
    ("/about/staff.html", "/about/team/"),
    ("/about/difference.html", "/visit/comfort/"),
    ("/about/approach/", "/about/"),
    ("/es/nosotros/enfoque/", "/es/nosotros/"),
    ("/about/giving-back.html", "/about/giving-back/"),
    ("/about/franchise.html", "/about/"),
    ("/NewPatientForm.pdf", "/visit/forms/new-patient/"),
    ("/tools/NewPatientForm.pdf", "/visit/forms/new-patient/"),
    ("/tools/NewPatientFormSpanish.pdf", "/es/visita/formularios/paciente-nuevo/"),
    ("/tools/IndividualMembershipDiscountPlan.pdf", "/cost/membership/"),
    ("/tools/IndividualMembershipDiscountPlanSpanish.pdf", "/es/costos-y-seguros/membresia/"),
    ("/tools/MedicareDiscountPlan.pdf", "/cost/medicare/"),
    ("/tools/OralSurgeryPacket.pdf", "/learn/after-your-visit/wisdom-teeth/"),
    ("/images/fluoridation_facts_%20From_ADA.pdf", "/learn/prevention-kids/fluoride/"),
    ("/care/prevention-kids/", "/services/"),
    ("/care/gums/", "/services/"),
    ("/care/missing-teeth/", "/services/"),
    ("/care/orthodontics/", "/services/"),
    ("/care/cosmetic/", "/services/"),
    ("/care/restorative/", "/services/"),
    ("/es/cuidado/prevencion-y-ninos/", "/es/servicios/"),
    ("/es/cuidado/encias/", "/es/servicios/"),
    ("/es/cuidado/dientes-ausentes/", "/es/servicios/"),
    ("/es/cuidado/ortodoncia/", "/es/servicios/"),
    ("/es/cuidado/estetica/", "/es/servicios/"),
    ("/es/cuidado/restauracion/", "/es/servicios/"),
    ("/learn/after-your-visit/gum-surgery/", "/services/"),
    ("/es/aprender/despues-de-su-visita/cirugia-de-encias/", "/es/servicios/"),
    ("/care/", "/services/"),
    ("/es/cuidado/", "/es/servicios/"),
    ("/visit/", "/tools/"),
    ("/es/visita/", "/es/herramientas/"),
    ("/visit/book/", "/visit/chat/book/"),
    ("/es/visita/reservar/", "/es/visita/chat/reservar/"),
    ("/visit/new-patients/", "/visit/forms/"),
    ("/es/visita/pacientes-nuevos/", "/es/visita/formularios/"),
    ("/visit/forms/_diag/", "/visit/forms/"),
    ("/learn/after-your-visit/botox/", "/care/cosmetic/botox/"),
    ("/es/aprender/despues-de-su-visita/botox/", "/es/cuidado/estetica/botox/"),
]


# Header follows the current public site's menu order. Extra items are marked
# suggestion=True so the report can list them for Robert.
_RAW_NAV = [
    {"en": "Home", "es": "Inicio", "en_url": "/", "es_url": "/es/", "section": "home"},
    {"en": "About us", "es": "Nosotros", "en_url": "/about/", "es_url": "/es/nosotros/", "section": "about", "children": [
        {"en": "How we are different", "es": "Qué nos hace diferentes", "en_url": "/visit/comfort/", "es_url": "/es/visita/comodidad/"},
        {"en": "Our promise", "es": "Nuestra promesa", "en_url": "/about/our-promise/", "es_url": "/es/nosotros/nuestra-promesa/"},
        {"en": "Our locations", "es": "Nuestras oficinas", "en_url": "/contact/", "es_url": "/es/contacto/"},
        {"en": "Our doctors", "es": "Nuestros doctores", "en_url": "/about/team/", "es_url": "/es/nosotros/equipo/"},
        {"en": "Giving back", "es": "Comunidad", "en_url": "/about/giving-back/", "es_url": "/es/nosotros/comunidad/"},
    ]},
    {"en": "Services", "es": "Servicios", "en_url": "/care/", "es_url": "/es/cuidado/", "section": "care", "children": [
        {"en": "Comprehensive Exam", "es": "Examen completo", "en_url": "/care/prevention-kids/checkups/", "es_url": "/es/cuidado/prevencion-y-ninos/revisiones/"},
        {"en": "Cleanings", "es": "Limpiezas", "en_url": "/care/prevention-kids/cleanings/", "es_url": "/es/cuidado/prevencion-y-ninos/limpiezas/", "suggestion": True},
        {"en": "Cosmetic Dentistry", "es": "Odontología cosmética", "en_url": "/cosmetic/", "es_url": "/es/cosmetic/", "children": [
            {"en": "Whitening", "es": "Blanqueamiento", "en_url": "/care/cosmetic/whitening/", "es_url": "/es/cuidado/estetica/blanqueamiento/"},
            {"en": "Gum lift", "es": "Contorno de encía", "en_url": "/care/gums/gum-lift/", "es_url": "/es/cuidado/encias/contorno/", "conflict": True},
            {"en": "Bonding", "es": "Adhesión dental", "en_url": "/care/cosmetic/bonding/", "es_url": "/es/cuidado/estetica/adhesion/"},
            {"en": "Veneers", "es": "Carillas", "en_url": "/care/cosmetic/veneers/", "es_url": "/es/cuidado/estetica/carillas/"},
            {"en": "White Spots", "es": "Manchas blancas", "en_url": "/care/cosmetic/white-spots/", "es_url": "/es/cuidado/estetica/manchas-blancas/"},
            {"en": "Botox and fillers", "es": "Bótox y rellenos", "en_url": "/care/cosmetic/botox/", "es_url": "/es/cuidado/estetica/botox/", "suggestion": True},
        ]},
        {"en": "Dentures", "es": "Dentaduras", "en_url": "/care/missing-teeth/dentures/", "es_url": "/es/cuidado/dientes-ausentes/dentaduras/"},
        {"en": "Endodontics", "es": "Endodoncia", "en_url": "/care/restorative/root-canals/", "es_url": "/es/cuidado/restauracion/endodoncia/"},
        {"en": "Migraine Prevention", "es": "Prevención de migrañas", "en_url": "/care/migraine-tmj/", "es_url": "/es/cuidado/migranas-y-atm/"},
        {"en": "Orthodontics", "es": "Ortodoncia", "en_url": "/learn/orthodontics/", "es_url": "/es/aprender/ortodoncia/", "children": [
            {"en": "Adult 6 Month Braces", "es": "Frenos para adultos de 6 meses", "en_url": "/care/adult-braces/", "es_url": "/es/cuidado/frenos-adultos/"},
            {"en": "Aligner braces", "es": "Frenos con alineadores", "en_url": "/care/orthodontics/aligners/", "es_url": "/es/cuidado/ortodoncia/alineadores/", "suggestion": True},
            {"en": "Service Summary", "es": "Resumen de servicios", "en_url": "/care/", "es_url": "/es/cuidado/"},
        ]},
        {"en": "Oral Surgery", "es": "Cirugía oral", "en_url": "/care/missing-teeth/extractions/", "es_url": "/es/cuidado/dientes-ausentes/extracciones/", "children": [
            {"en": "Wisdom teeth removal", "es": "Extracción de muelas del juicio", "en_url": "/care/missing-teeth/wisdom-teeth/", "es_url": "/es/cuidado/dientes-ausentes/muelas-del-juicio/", "suggestion": True},
        ]},
        {"en": "Pediatric Dentistry", "es": "Odontología pediátrica", "en_url": "/care/prevention-kids/children/", "es_url": "/es/cuidado/prevencion-y-ninos/ninos/"},
        {"en": "Periodontal Care", "es": "Cuidado de las encías", "en_url": "/care/gums/gum-disease/", "es_url": "/es/cuidado/encias/enfermedad/"},
        {"en": "Restorative Procedures", "es": "Procedimientos restaurativos", "en_url": "/care/restorative-procedures/", "es_url": "/es/cuidado/procedimientos-restaurativos/", "children": [
            {"en": "Implants", "es": "Implantes", "en_url": "/care/missing-teeth/implants/", "es_url": "/es/cuidado/dientes-ausentes/implantes/"},
            {"en": "Tooth Colored Fillings", "es": "Empastes del color del diente", "en_url": "/care/restorative/fillings/", "es_url": "/es/cuidado/restauracion/empastes/"},
            {"en": "Chipped Teeth", "es": "Dientes astillados", "en_url": "/care/restorative/chipped-teeth/", "es_url": "/es/cuidado/restauracion/dientes-astillados/"},
            {"en": "Crowns", "es": "Coronas", "en_url": "/care/restorative/crowns/", "es_url": "/es/cuidado/restauracion/coronas/", "suggestion": True},
        ]},
        {"en": "Cascade Teledental", "es": "Cascade Teledental", "en_url": "/visit/video-visits/", "es_url": "/es/visita/consulta-por-video/", "suggestion": True},
        {"en": "Emergency help", "es": "Ayuda de emergencia", "en_url": "/emergency/", "es_url": "/es/emergencia/", "suggestion": True},
        {"en": "Laser treatments", "es": "Tratamientos con láser", "en_url": "/care/laser/", "es_url": "/es/cuidado/laser/", "suggestion": True},
        {"en": "Sleep apnea and sleep study", "es": "Apnea del sueño y estudio del sueño", "en_url": "/care/sleep-apnea/", "es_url": "/es/cuidado/apnea-del-sueno/", "suggestion": True},
    ]},
    {"en": "Education", "es": "Educación", "en_url": "/learn/", "es_url": "/es/aprender/", "section": "learn", "children": [
        {"en": "Fluoride Information", "es": "Información sobre el flúor", "en_url": "/learn/prevention-kids/fluoride/", "es_url": "/es/aprender/prevencion-y-ninos/fluor/"},
        {"en": "Video Animations", "es": "Animaciones", "en_url": "/learn/prevention-kids/kids-corner/", "es_url": "/es/aprender/prevencion-y-ninos/rincon-de-ninos/"},
        {"en": "Games", "es": "Juegos", "en_url": "/learn/prevention-kids/kids-corner/", "es_url": "/es/aprender/prevencion-y-ninos/rincon-de-ninos/"},
        {"en": "Aftercare", "es": "Cuidados posteriores", "en_url": "/learn/after-your-visit/", "es_url": "/es/aprender/despues-de-su-visita/", "suggestion": True},
        {"en": "Common questions", "es": "Preguntas frecuentes", "en_url": "/learn/faq/", "es_url": "/es/aprender/preguntas/", "suggestion": True},
    ]},
    {"en": "Tools", "es": "Herramientas", "en_url": "/tools/", "es_url": "/es/herramientas/", "section": "tools", "children": [
        {"en": "New patient form", "es": "Formulario para pacientes nuevos", "en_url": "/visit/forms/new-patient/", "es_url": "/es/visita/formularios/paciente-nuevo/"},
        {"en": "Make a payment", "es": "Hacer un pago", "en_url": "/pay/", "es_url": "/es/pagar/"},
        {"en": "Schedule an appointment", "es": "Programar una cita", "en_url": "/visit/chat/book/", "es_url": "/es/visita/chat/reservar/"},
        {"en": "Compare Locations", "es": "Comparar oficinas", "en_url": "/contact/", "es_url": "/es/contacto/"},
        {"en": "New patients", "es": "Pacientes nuevos", "en_url": "/visit/new-patients/", "es_url": "/es/visita/pacientes-nuevos/", "suggestion": True},
        {"en": "Cost & insurance", "es": "Costos y seguros", "en_url": "/cost/", "es_url": "/es/costos-y-seguros/", "suggestion": True},
    ]},
    {"en": "Reviews", "es": "Reseñas", "en_url": "/about/reviews/", "es_url": "/es/nosotros/resenas/", "section": "about"},
]


# Learn menu items. The header copies this list into NAV. The homepage Learn
# box lists that same NAV menu, so adding or removing an item here updates both.
# Services first, Kids Corner last. The aftercare URL stays /learn/after-your-visit/.
LEARN_LINKS = [
    {"en": "Services we provide", "es": "Servicios que ofrecemos", "en_url": "/services/", "es_url": "/es/servicios/"},
    {"en": "Aftercare", "es": "Cuidados posteriores", "en_url": "/learn/after-your-visit/", "es_url": "/es/aprender/despues-de-su-visita/"},
    {"en": "Common questions", "es": "Preguntas frecuentes", "en_url": "/learn/faq/", "es_url": "/es/aprender/preguntas/"},
    {"en": "Kids corner", "es": "Rincón de niños", "en_url": "/learn/prevention-kids/kids-corner/", "es_url": "/es/aprender/prevencion-y-ninos/rincon-de-ninos/"},
]

# Care stays published. It is not a top-nav item; the care hub still lists its own pages.
CARE_NAV = None


def _regroup_nav(items):
    global CARE_NAV
    about, services, learn, tools, reviews = items[1:]
    CARE_NAV = {**services, "en": "Care", "es": "Cuidado"}
    about = {
        **about,
        "en": "About us",
        "es": "Sobre nosotros",
        "children": about["children"] + [
            reviews,
        ],
    }
    learn = {
        **learn,
        "en": "Learn",
        "es": "Aprender",
        "en_url": "/learn/",
        "es_url": "/es/aprender/",
        "children": [dict(item) for item in LEARN_LINKS],
    }
    # Homepage Patient tools tiles, in the same order. Message items open the
    # question panel with the existing prefilled text. They are not new pages.
    tools = {
        **tools,
        "en": "Patient tools",
        "es": "Herramientas para pacientes",
        "children": [
            {"en": "Chat with our office", "es": "Chatea con nuestra oficina", "en_url": "/chat/", "es_url": "/es/chat/"},
            {"en": "Request a new patient appointment", "es": "Solicitar una cita de paciente nuevo", "en_url": "/visit/chat/book/", "es_url": "/es/visita/chat/reservar/"},
            {"en": "Modify an appointment", "es": "Modificar una cita", "en_url": "/visit/chat/change/", "es_url": "/es/visita/chat/cambiar/"},
            {"en": "New patient form", "es": "Formulario para pacientes nuevos", "en_url": "/visit/forms/new-patient/", "es_url": "/es/visita/formularios/paciente-nuevo/"},
            {"en": "Membership plan", "es": "Plan de membresía", "en_url": "/visit/forms/membership/", "es_url": "/es/visita/formularios/membresia/"},
            {"en": "Make a payment", "es": "Hacer un pago", "en_url": "/pay/", "es_url": "/es/pagar/"},
            {"en": "Start a teledental visit", "es": "Iniciar una visita teledental", "en_url": "/visit/video-visits/", "es_url": "/es/visita/consulta-por-video/"},
            {"en": "Emergency help", "es": "Ayuda de emergencia", "en_url": "/emergency/", "es_url": "/es/emergencia/"},
        ],
    }
    services = {
        "en": "Services we provide",
        "es": "Servicios que ofrecemos",
        "en_url": "/services/",
        "es_url": "/es/servicios/",
        "section": "services",
    }
    return [about, learn, tools]


NAV = _regroup_nav(_RAW_NAV)

# Careers stays on the About page and its tour. The header menu and the
# homepage About box omit it.
ABOUT_CAREERS = {
    "en": "Join our team",
    "es": "Únase a nuestro equipo",
    "en_url": "/about/careers/",
    "es_url": "/es/nosotros/empleo/",
}
ABOUT_TOUR = list(next(item["children"] for item in NAV if item["en"] == "About us")) + [ABOUT_CAREERS]


def section_stepper(lang: str, path: str, href) -> str:
    """Bottom tour for About us (hub plus seven pages) and Learn topic pages."""
    en = lang == "en"
    about_hub = "/about/" if en else "/es/nosotros/"
    learn_hub = "/learn/" if en else "/es/aprender/"
    about_steps = [(item["en_url"] if en else item["es_url"], item["en"] if en else item["es"]) for item in ABOUT_TOUR]
    learn_steps = [(item["en_url"] if en else item["es_url"], item["en"] if en else item["es"]) for item in LEARN_LINKS]
    if path == about_hub or any(url == path for url, _ in about_steps):
        steps, hub, hub_name = about_steps, about_hub, "About us" if en else "Sobre nosotros"
        group = hub_name
    elif any(url == path for url, _ in learn_steps):
        steps, hub, hub_name = learn_steps, learn_hub, "Learn" if en else "Aprender"
        group = hub_name
    else:
        return ""
    urls = [url for url, _ in steps]
    index = -1 if path == hub else urls.index(path)
    back_word = "Back" if en else "Anterior"
    next_word = "Next" if en else "Siguiente"
    if index < 0:
        prev, nxt = None, steps[0]
    else:
        prev = (hub, hub_name) if index == 0 else steps[index - 1]
        nxt = steps[index + 1] if index < len(steps) - 1 else None
    marks = []
    for i, (url, name) in enumerate(steps):
        current = ' aria-current="step"' if i == index else ""
        marks.append(f'<li><a href="{href(url)}"{current}>{html.escape(name)}</a></li>')
    moves = []
    if prev:
        moves.append(f'<a class="btn secondary section-step-btn" href="{href(prev[0])}">{html.escape(back_word)}</a>')
    if nxt:
        moves.append(
            f'<a class="btn secondary section-step-btn" href="{href(nxt[0])}">'
            f'{html.escape(next_word)} <span>{html.escape(nxt[1])}</span></a>'
        )
    label = "About us sections" if group == ("About us" if en else "Sobre nosotros") else ("Learn sections" if en else "Secciones de Aprender")
    return (
        f'<nav class="section-step" aria-label="{html.escape(label)}">'
        f'<ol class="section-step-dots">{"".join(marks)}</ol>'
        f'<div class="section-step-moves">{"".join(moves)}</div>'
        f'</nav>'
    )


def e(text: str) -> str:
    return html.escape(text, quote=False)


def _review_office(office_id: str) -> dict:
    key = "spanish_fork" if office_id == "spanish-fork" else office_id
    return GOOGLE_REVIEWS[key]


def request_ratings(ctx, office_id: str | None = None) -> str:
    """Compact Google scores. Homepage keeps the three offices in one row."""
    en = ctx.lang == "en"
    offices = [office_by_id(office_id)] if office_id else OFFICES
    links = []
    for office in offices:
        data = _review_office(office["id"])
        rating = data.get("rating")
        if rating is None:
            continue
        count = data.get("review_count")
        url = _office_read_url(office["id"], data)
        if isinstance(count, int):
            label = (
                f'{office["name"]} {rating} on Google ({count} reviews)'
                if en else
                f'{office["name"]} {rating} en Google ({count} reseñas)'
            )
        else:
            label = (
                f'{office["name"]} {rating} on Google'
                if en else
                f'{office["name"]} {rating} en Google'
            )
        links.append(
            f'<a class="request-rating" href="{e(url)}" target="_blank" rel="noopener" aria-label="{e(label)}">'
            f'{GOOGLE_G}<span class="rating-office">{e(office["name"])}</span>'
            f'<span class="rating-score">{e(str(rating))}</span></a>'
        )
    if not links:
        return ""
    heading = "Google rating" if en else "Calificación de Google"
    row = " home-ratings" if not office_id else ""
    live_word = "Live" if en else "En vivo"
    # Ratings are baked from stored Google JSON, not a live fetch.
    live = f'<span class="slots-live ratings-live" data-ratings-live hidden>{live_pill(live_word)}</span>'
    return f'<p class="request-ratings{row}"><span class="sr">{e(heading)}</span>{live}{"".join(links)}</p>'


def _stars(rating: int, en: bool = True) -> str:
    label = f"{rating} out of 5 stars" if en else f"{rating} de 5 estrellas"
    marks = "★" * rating + "☆" * (5 - rating)
    return f'<p class="review-stars" role="img" aria-label="{e(label)}"><span aria-hidden="true">{marks}</span></p>'


def _review_card(review: dict, office_name: str | None = None, read_url: str | None = None, en: bool = True) -> str:
    author = e(review["display_name"])
    author_url = review.get("author_url") or ""
    if author_url:
        author = f'<a href="{e(author_url)}" target="_blank" rel="noopener">{author}</a>'
    source = "Google"
    if read_url:
        source = f'<a href="{e(read_url)}" target="_blank" rel="noopener">Google</a>'
    on_source = "Review on" if en else "Reseña en"
    return (
        f'<article class="review-card">{_stars(int(review["rating"]), en)}'
        f'<p class="review-text">{e(review["text"])}</p>'
        f'<p class="review-by"><strong>{author}</strong> <span>{e(review["date_label"])}</span></p>'
        f'<p class="review-source">{on_source} {source}</p></article>'
    )


def _five_star_reviews(data: dict) -> list:
    kept = []
    for item in data.get("reviews") or []:
        if int(item.get("rating") or 0) != 5:
            continue
        if not (item.get("text") or "").strip():
            continue
        kept.append(item)
    return kept


def _review_actions(en: bool, read_url: str, write_url: str) -> str:
    read_label = "Read all" if en else "Leer todas"
    write_label = "Leave us a review" if en else "Déjenos una reseña"
    write = ""
    if write_url:
        write = f'<a class="btn" href="{e(write_url)}" target="_blank" rel="noopener">{e(write_label)}</a>'
    return (
        f'<p class="review-actions"><a class="btn gold" href="{e(read_url)}" target="_blank" rel="noopener">{e(read_label)}</a>'
        f'{write}</p>'
    )


def _office_read_url(office_id: str, data: dict) -> str:
    if office_id == "payson":
        return PAYSON_READ_REVIEWS
    return data.get("read_reviews_url") or PAYSON_READ_REVIEWS


def office_reviews(ctx, office, show_caption: bool = True) -> str:
    data = _review_office(office["id"])
    en = ctx.lang == "en"
    name = office["name"]
    heading = f"What patients say about {name}" if en else f"Lo que dicen los pacientes de {name}"
    read_url = _office_read_url(office["id"], data)
    shown = _five_star_reviews(data)[:3]
    if shown:
        cards = '<div class="review-list">' + "".join(_review_card(item, read_url=read_url, en=en) for item in shown) + "</div>"
    elif office["id"] == "payson" and data.get("rating"):
        note = (
            f'{name} is rated {data["rating"]} on Google.'
            if en else
            f'{name} tiene una calificación de {data["rating"]} en Google.'
        )
        cards = f'<p class="review-caption">{e(note)}</p>'
    else:
        cards = ""
    caption = (
        "These are our most recent reviews."
        if en else
        "Estas son nuestras reseñas más recientes."
    )
    caption_html = f'<p class="review-caption">{e(caption)}</p>' if show_caption else ""
    buttons = _review_actions(en, read_url, data.get("write_review_url") or "")
    return (
        f'<section class="google-reviews" data-office-id="{office_form_id(office)}" aria-labelledby="reviews-{office["id"]}">'
        f'<h2 id="reviews-{office["id"]}">{e(heading)}</h2>{cards}'
        f'{caption_html}{buttons}</section>'
    )


def home_videos(ctx) -> str:
    en = ctx.lang == "en"
    heading = "Meet our dentists" if en else "Conozca a nuestros dentistas"
    watch_ig = "Watch on Instagram" if en else "Ver en Instagram"
    watch_yt = "Watch on YouTube" if en else "Ver en YouTube"
    more = "See more smiles" if en else "Ver más sonrisas"
    more_url = "/cosmetic/" if en else "/es/cosmetic/"
    unmute = "Unmute" if en else "Activar sonido"
    play = "Play" if en else "Reproducir"
    pause = "Pause" if en else "Pausa"
    clark = "Dr. Matt Clark, cosmetic dentistry" if en else "Dr. Matt Clark, odontología estética"
    cards = [
        f'<article class="meet-clip">'
        f'<div class="clip-player">'
        f'<video class="clip-video" muted loop playsinline preload="none" tabindex="0" '
        f'poster="{ctx.a("/assets/img/dr-clark-poster.webp")}" width="720" height="1280" '
        f'data-src="{ctx.a("/assets/video/dr-clark.mp4")}" '
        f'data-play-label="{e(play)}" data-pause-label="{e(pause)}" aria-label="{e(play)}">'
        f'</video>'
        f'<button type="button" class="clip-sound" aria-label="{e(unmute)}" aria-pressed="false">'
        f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M4 9h3.2L12 5.2v13.6L7.2 15H4V9zm11.2 3a3.2 3.2 0 0 0-1.7-2.8v5.6a3.2 3.2 0 0 0 1.7-2.8z"/></svg>'
        f'</button>'
        f'<button type="button" class="clip-start">{e(play)}</button>'
        f'<div class="clip-progress" aria-hidden="true"><span></span></div>'
        f'</div>'
        f'<p>{e(clark)}</p>'
        f'</article>'
    ]
    clips = [
        ("https://www.instagram.com/reel/CzHk_y5yCRw/",
         "Dr. Joe Winward, chairside veneers" if en else "Dr. Joe Winward, carillas en el sillón",
         "ig"),
    ]
    for url, caption, _kind in clips:
        cards.append(
            f'<article class="meet-clip">'
            f'<a class="yt-play ig-play" href="{e(url)}" target="_blank" rel="noopener" aria-label="{e(watch_ig)}">'
            f'<picture><source type="image/webp" srcset="{ctx.a("/assets/video/winward-reel.webp")}">'
            f'<img src="{ctx.a("/assets/video/winward-reel.webp")}" alt="" width="360" height="640" loading="lazy" decoding="async" '
            f'data-poster-fallback="{ctx.a("/assets/video/winward-reel.jpg")}"></picture>'
            f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M9 7.5v9l8-4.5-8-4.5z"/></svg>'
            f'</a>'
            f'<p>{e(caption)}</p>'
            f'<a class="btn secondary" href="{e(url)}" target="_blank" rel="noopener">{e(watch_ig)}</a>'
            f'</article>'
        )
    play = "Play the Spanish Fork office opening" if en else "Reproducir la inauguración de la oficina de Spanish Fork"
    yt_caption = "Our Spanish Fork office opening" if en else "La inauguración de nuestra oficina de Spanish Fork"
    yt_page = "https://www.youtube.com/watch?v=NpMUQcGe2cg"
    cards.append(
        f'<article class="meet-clip">'
        f'<button type="button" class="yt-play" data-yt="NpMUQcGe2cg" aria-label="{e(play)}">'
        f'<picture><source type="image/webp" srcset="{ctx.a("/assets/video/spanish-fork-opening.webp")}">'
        f'<img src="{ctx.a("/assets/video/spanish-fork-opening.webp")}" alt="" width="480" height="360" loading="lazy" decoding="async" '
        f'data-poster-fallback="{ctx.a("/assets/video/spanish-fork-opening.jpg")}"></picture>'
        f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M9 7.5v9l8-4.5-8-4.5z"/></svg>'
        f'</button>'
        f'<p>{e(yt_caption)}</p>'
        f'<a class="btn secondary" href="{e(yt_page)}" target="_blank" rel="noopener">{e(watch_yt)}</a>'
        f'</article>'
    )
    portraits = "".join(
        doctor_card(ctx, item) for item in DOCTORS if item.get("photo")
    )
    team = "/about/team/" if en else "/es/nosotros/equipo/"
    team_label = "Our doctors" if en else "Nuestros doctores"
    return (
        '<section class="section" data-ig-gallery aria-labelledby="meet-heading"><div class="wrap">'
        f'<h2 id="meet-heading">{e(heading)}</h2>'
        f'<div class="doctor-grid">{portraits}</div>'
        f'<p><a href="{ctx.a(team)}">{e(team_label)}</a></p>'
        f'<div class="meet-row">{"".join(cards)}</div>'
        f'<p class="meet-more"><a href="{ctx.a(more_url)}">{e(more)}</a></p>'
        f'</div></section>{_home_media_script()}'
    )


def _home_media_script() -> str:
    return """
<script>
(function () {
  document.querySelectorAll("[data-yt]").forEach(function (button) {
    button.addEventListener("click", function () {
      var frame = document.createElement("iframe");
      frame.className = "yt-frame";
      frame.src = "https://www.youtube-nocookie.com/embed/" + button.getAttribute("data-yt") + "?autoplay=1";
      frame.title = button.getAttribute("aria-label") || "YouTube";
      frame.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
      frame.allowFullscreen = true;
      button.replaceWith(frame);
    });
  });
})();
</script>
"""


def live_pill(word: str) -> str:
    """Doctor App Live oval: Aspen Green dot, khaki outline, ivory word."""
    return (
        f'<span class="live-pill" aria-label="Live data">'
        f'<span class="live-pill-dot" aria-hidden="true"></span>'
        f'<span class="live-pill-word">{e(word)}</span>'
        f"</span>"
    )


def reviews_live_badge(en: bool) -> str:
    """Reviews come from stored Google JSON, not a live fetch. Keep the pill hidden."""
    word = "Live" if en else "En vivo"
    return (
        f'<p class="slots-live reviews-live" data-reviews-live hidden>'
        f"{live_pill(word)}</p>"
    )


def home_reviews(ctx) -> str:
    en = ctx.lang == "en"
    heading = "Loved by our patients" if en else "Nuestros pacientes nos quieren"
    recency = "These are our most recent reviews." if en else "Estas son nuestras reseñas más recientes."
    blocks = []
    for office in OFFICES:
        key = office["id"].replace("-", "_")
        data = GOOGLE_REVIEWS[key]
        read_url = _office_read_url(office["id"], data)
        shown = _five_star_reviews(data)[:3]
        if shown:
            body = '<div class="review-strip">' + "".join(
                _review_card(item, office["name"], read_url, en) for item in shown
            ) + "</div>"
        elif office["id"] == "payson" and data.get("rating"):
            note = (
                f'{office["name"]} is rated {data["rating"]} on Google.'
                if en else
                f'{office["name"]} tiene una calificación de {data["rating"]} en Google.'
            )
            body = f'<p class="review-caption">{e(note)}</p>'
        else:
            body = ""
        blocks.append(
            f'<div class="review-office" data-office-id="{office_form_id(office)}"><h3>{e(office["name"])}</h3>{body}'
            f'{_review_actions(en, read_url, data.get("write_review_url") or "")}</div>'
        )
    return (
        '<section class="section band-ivory" aria-labelledby="loved-heading"><div class="wrap">'
        f'<h2 id="loved-heading">{e(heading)}</h2>'
        f'<p class="review-caption">{e(recency)}</p>'
        f'{"".join(blocks)}'
        f'{reviews_live_badge(en)}'
        "</div></section>"
    )


def p(text: str) -> str:
    return f"<p>{e(text)}</p>"


def flag(ctx) -> str:
    return f'<p class="flag"><strong>{e(ctx.t("redflag_label"))}</strong> {e(ctx.t("redflag"))}</p>'


def after_hours_line(ctx) -> str:
    if ctx.lang == "en":
        text = "For after-hours emergencies, call your office; the recorded message will direct you to the on-call doctor."
    else:
        text = "Para emergencias fuera de horario, llame a su oficina; el mensaje grabado le indicará al doctor de turno."
    return p(text)


def office_picker(list_id: str, button: str, group_label: str) -> str:
    """Three office phone links. The button is hidden until JS collapses the list."""
    links = "".join(
        f'<a class="btn gold" data-office-id="{office_form_id(office)}" href="tel:{office["tel"]}">{e(office["name"] + " " + office["phone"])}</a>'
        for office in OFFICES
    )
    return (
        f'<div class="office-pick">'
        f'<button type="button" class="btn gold pick-toggle" hidden '
        f'aria-expanded="false" aria-controls="{e(list_id)}">{e(button)}</button>'
        f'<div class="office-list" id="{e(list_id)}" role="group" aria-label="{e(group_label)}">{links}</div>'
        f'</div>'
    )


def quick_access(ctx) -> str:
    """Six tiles under the homepage hero. Call tiles open the three office numbers."""
    en = ctx.lang == "en"
    forms = ctx.a("/visit/forms/new-patient/" if en else "/es/visita/formularios/paciente-nuevo/")
    book_url = ctx.a("/visit/chat/book/" if en else "/es/visita/chat/reservar/")
    places = ctx.a("/contact/" if en else "/es/contacto/")
    home = ctx.a("/" if en else "/es/")
    pay = ctx.a("/pay/" if en else "/es/pagar/")
    callback = home + "?emergency=yes#message-emma"
    done = "/message/done/" if en else "/es/mensaje/listo/"
    options = "".join(
        f'<option value="{html.escape(value, quote=True)}">{e(label)}</option>'
        for value, label in intake_forms.OFFICES
    )
    if en:
        heading = "How can we help?"
        tiles = {
            "message": "Chat with our office",
            "message_note": "The office answers during business hours.",
            "emergency": "Teledental for emergencies",
            "emergency_note": "Dental emergencies only.",
            "call_office": "Call an office",
            "callback": "Request a callback",
            "pay": "Make a payment",
            "pay_note": "Pay online on our secure card page.",
            "forms": "New patient form",
            "forms_note": "Health history and office forms.",
            "visit": "Request an appointment",
            "visit_link": "See appointment options",
            "directions": "Directions",
            "directions_note": "Payson, Spanish Fork, and Springville.",
            "summary": "Write your message",
            "first": "First name",
            "last": "Last name",
            "phone": "Phone",
            "email": "Email",
            "message_label": "Message",
            "office": "Office",
            "choose": "Choose an office",
            "send": "Chat with our office",
        }
    else:
        heading = "¿Cómo le ayudamos?"
        tiles = {
            "message": "Chatea con nuestra oficina",
            "message_note": "La oficina responde en el horario de atención.",
            "emergency": "Teledental para emergencias dentales",
            "emergency_note": "Solo emergencias dentales.",
            "call_office": "Llamar a una oficina",
            "callback": "Pedir que le llamemos",
            "pay": "Hacer un pago",
            "pay_note": "Pague en línea en nuestra página segura de tarjetas.",
            "forms": "Formulario para pacientes nuevos",
            "forms_note": "Historia de salud y formularios de la oficina.",
            "visit": "Pedir cita",
            "visit_link": "Ver opciones de cita",
            "directions": "Cómo llegar",
            "directions_note": "Payson, Spanish Fork y Springville.",
            "summary": "Escriba su mensaje",
            "first": "Nombre",
            "last": "Apellido",
            "phone": "Teléfono",
            "email": "Correo electrónico",
            "message_label": "Mensaje",
            "office": "Oficina",
            "choose": "Elija una oficina",
            "send": "Chatea con nuestra oficina",
        }
    t = {key: e(value) for key, value in tiles.items()}
    heading_e = e(heading)
    return f'''<section class="quick-access" aria-label="{heading_e}">
  <div class="wrap">
    <h2>{heading_e}</h2>
    <div class="quick-grid">
      <a class="quick-tile" href="#message-emma" data-open-message>
        <strong>{t["message"]}</strong>
        <p>{t["message_note"]}</p>
      </a>
      <div class="quick-tile" data-hours-tile>
        <strong>{t["emergency"]}</strong>
        <p>{t["emergency_note"]}</p>
        <div data-hours-call>{office_picker("emergency-offices", tiles["call_office"], tiles["choose"])}</div>
        <a class="btn gold" data-hours-callback data-open-message data-emergency href="{html.escape(callback, quote=True)}">{t["callback"]}</a>
      </div>
      <a class="quick-tile" href="{pay}">
        <strong>{t["pay"]}</strong>
        <p>{t["pay_note"]}</p>
      </a>
      <a class="quick-tile" href="{forms}">
        <strong>{t["forms"]}</strong>
        <p>{t["forms_note"]}</p>
      </a>
      <div class="quick-tile">
        <strong>{t["visit"]}</strong>
        {office_picker("visit-offices", tiles["call_office"], tiles["choose"])}
        <a href="{book_url}">{t["visit_link"]}</a>
      </div>
      <a class="quick-tile" href="{places}">
        <strong>{t["directions"]}</strong>
        <p>{t["directions_note"]}</p>
      </a>
    </div>
    <details class="message-panel" id="message-emma">
      <summary>{t["summary"]}</summary>
      <form id="message-form" method="POST" action="https://formsubmit.co/{intake_forms.EMAIL}" data-subject-base="Website Message">
        <input type="hidden" name="_subject" value="Website Message">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="true">
        <input type="hidden" name="_next" value="{intake_forms.ORIGIN}{done}">
        <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
        <input type="hidden" name="form_type" value="message">
        <input type="hidden" name="form_version" value="2">
        <input type="hidden" name="language" value="{ctx.lang}">
        <div class="message-grid">
          <label>{t["first"]}<input name="first_name" autocomplete="given-name"></label>
          <label>{t["last"]}<input name="last_name" autocomplete="family-name"></label>
          <label>{t["phone"]}<input name="phone" type="tel" autocomplete="tel"></label>
          <label>{t["email"]}<input name="email" type="email" autocomplete="email"></label>
        </div>
        {sms_consent_field(ctx)}
        <label>{t["office"]}<select name="office"><option value="">{t["choose"]}</option>{options}</select></label>
        <label>{t["message_label"]}<textarea name="message"></textarea></label>
        <button class="btn gold" type="submit">{t["send"]}</button>
      </form>
    </details>
  </div>
</section>'''


def render_message_thanks(ctx):
    if ctx.lang == "en":
        text = "Thank you. We received your request and emailed it to the office. Chat with our office to secure a time. This does not book the visit by itself. If you need us sooner, please call."
    else:
        text = "Gracias. Recibimos su solicitud y la enviamos por correo a la oficina. Chatee con nuestra oficina para asegurar una hora. Esto no reserva la visita por sí solo. Si nos necesita antes, por favor llame."
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(text)}{ctx.calls()}</div>')


def book_href(ctx, about: str | None = None, office: str | None = None) -> str:
    """Appointment link. Query values are added after the relative path."""
    path = "/visit/chat/book/" if ctx.lang == "en" else "/es/visita/chat/reservar/"
    href = ctx.a(path)
    params = []
    if office:
        params.append("office=" + office)
    if about:
        params.append("about=" + quote(about))
    return href + (("?" + "&".join(params)) if params else "")


def book(ctx, url_en="/visit/chat/book/", url_es="/es/visita/chat/reservar/", about: str | None = None) -> str:
    if about and url_en == "/visit/chat/book/":
        href = book_href(ctx, about=about)
    else:
        url = url_en if ctx.lang == "en" else url_es
        href = ctx.a(url)
    return f'<p class="ctas"><a class="btn gold" href="{href}">{e(ctx.t("book"))}</a></p>'


def couch(ctx) -> str:
    office = OFFICES[0]
    if ctx.lang == "en":
        title, text, btn = (
            "Dental emergency? Teledental",
            "For dental emergencies only, call the office during business hours. This is a phone call, not a routine visit.",
            f"Call {office['phone']}",
        )
    else:
        title, text, btn = (
            "¿Emergencia dental? Teledental",
            "Solo para emergencias dentales, llame a la oficina en el horario de atención. Es una llamada telefónica, no una visita de rutina.",
            f"Llamar {office['phone']}",
        )
    return (
        f'<aside class="banner"><div><h2>{e(title)}</h2><p>{e(text)}</p></div>'
        f'<a class="btn gold" href="tel:{office["tel"]}">{e(btn)}</a></aside>'
    )


def section(inner: str) -> str:
    return f'<section class="section"><div class="wrap">{inner}</div></section>'


def prose_page(ctx, paragraphs, extra=""):
    body = "".join(p(x) for x in paragraphs[ctx.lang])
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{body}{extra}{book(ctx)}</div>')


def page(en, es, section_id, title, desc, crumbs, render=None, form_file=None, forms=False, payment=False, prototype=False, noindex=False, ask=False, schedule=False):
    return {
        "en": en,
        "es": es,
        "section": section_id,
        "title": title,
        "desc": desc,
        "crumbs": crumbs,
        "render": render,
        "form_file": form_file,
        "forms": forms or bool(form_file),
        "payment": payment,
        "prototype": prototype,
        "noindex": noindex,
        "ask": ask or schedule,
    }


def doctor_by_id(slug):
    for item in DOCTORS:
        if item["slug"] == slug:
            return item
    raise KeyError(slug)


def doctor_portrait(ctx, item):
    photo = item.get("photo")
    if photo:
        alt = item.get("photo_alt") or ""
        family = " doctor-family" if photo == "winward.jpg" else ""
        webp = photo.rsplit(".", 1)[0] + ".webp"
        return (
            f'<picture><source type="image/webp" srcset="{ctx.a("/assets/doctors/" + webp)}">'
            f'<img class="doctor-photo{family}" src="{ctx.a("/assets/doctors/" + photo)}" alt="{e(alt)}" width="96" height="96" loading="lazy" decoding="async"></picture>'
        )
    return f'<div class="doctor-initials" aria-hidden="true">{e(item["initials"])}</div>'


def doctor_feature_photo(ctx, item):
    photo = item.get("feature_photo")
    if not photo:
        return ""
    alt = item["feature_alt_en"] if ctx.lang == "en" else item["feature_alt_es"]
    webp = photo.rsplit(".", 1)[0] + ".webp"
    return (
        f'<figure class="bio-feature">'
        f'<picture><source type="image/webp" srcset="{ctx.a("/assets/doctors/" + webp)}">'
        f'<img src="{ctx.a("/assets/doctors/" + photo)}" alt="{e(alt)}" width="640" height="960"></picture>'
        f'</figure>'
    )


def doctor_instagram(item):
    ig = item.get("instagram")
    if not ig:
        return ""
    icon = (
        '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        '<rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/>'
        '<circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/>'
        '<circle cx="17.4" cy="6.6" r="1.1" fill="currentColor"/>'
        '</svg>'
    )
    return (
        f'<a class="doctor-ig hit" href="{e(ig["url"])}" target="_blank" rel="noopener">'
        f'{icon}@{e(ig["handle"])}</a>'
    )


def doctor_card(ctx, item):
    url = f'/about/team/{item["slug"]}/' if ctx.lang == "en" else f'/es/nosotros/equipo/{item["slug"]}/'
    bio = item["card_en"] if ctx.lang == "en" else item["card_es"]
    return (
        f'<article class="doctor-card">{doctor_portrait(ctx, item)}'
        f'<div><h3><a class="hit" href="{ctx.a(url)}">{e(item["name"])}</a></h3>'
        f'<p>{e(bio)}</p>{doctor_instagram(item)}</div></article>'
    )


def office_doctors(ctx, office):
    title = "Our doctors" if ctx.lang == "en" else "Nuestros doctores"
    cards = "".join(doctor_card(ctx, doctor_by_id(slug)) for slug in office["doctors"])
    return f'<h2>{e(title)}</h2><div class="doctor-grid">{cards}</div>'


def doctor_body(ctx, item):
    bios = item.get("bio_en") if ctx.lang == "en" else item.get("bio_es")
    if not bios:
        bios = [item["card_en"] if ctx.lang == "en" else item["card_es"]]
    html_bios = "".join(p(paragraph) for paragraph in bios)
    members = item.get("memberships") or []
    if not members:
        return html_bios
    label = "Memberships" if ctx.lang == "en" else "Membresías"
    items = "".join(f"<li>{e(name)}</li>" for name in members)
    return html_bios + f"<h2>{e(label)}</h2><ul>{items}</ul>"


def office_by_id(oid):
    for office in OFFICES:
        if office["id"] == oid:
            return office
    raise KeyError(oid)


def hero_visual(ctx) -> str:
    en = ctx.lang == "en"
    alts = [
        "A mother and daughter smiling together" if en else "Una madre y su hija sonriendo juntas",
        "An operatory with a stone waterfall wall" if en else "Un consultorio con una pared de cascada de piedra",
        "Scenes from Dr. Matthew Clark's film" if en else "Escenas del video del Dr. Matthew Clark",
        "Dr. Matthew Clark" if en else "Dr. Matthew Clark",
        ALTS["lobby-01"]["en"] if en else ALTS["lobby-01"]["es"],
        "The reception desk at our Spanish Fork office" if en else "La recepción de nuestra oficina de Spanish Fork",
    ]
    srcs = [
        "/assets/hero-1400.jpg",
        "/assets/photos/operatory-01-1600.jpg",
        "/assets/hero/clark-montage.jpg",
        "",
        "/assets/photos/lobby-01-1600.jpg",
        "/assets/photos/reception-01-1333.jpg",
    ]
    slides = []
    for i, (alt, src) in enumerate(zip(alts, srcs)):
        if i == 0:
            media = (
                f'<picture><source type="image/webp" srcset="{ctx.a("/assets/hero-640.webp")} 640w, {ctx.a("/assets/hero-960.webp")} 960w, {ctx.a("/assets/hero-1400.webp")} 1400w" sizes="(max-width: 900px) 100vw, 50vw">'
                f'<img class="hero-photo" src="{ctx.a("/assets/hero-1400.jpg")}" '
                f'srcset="{ctx.a("/assets/hero-640.jpg")} 640w, {ctx.a("/assets/hero-960.jpg")} 960w, {ctx.a("/assets/hero-1400.jpg")} 1400w" '
                f'sizes="(max-width: 900px) 100vw, 50vw" alt="{e(alt)}" width="2400" height="1600" fetchpriority="high" decoding="async"></picture>'
            )
        elif i == 3:
            play = "Play Dr. Clark's video with sound" if en else "Reproducir el video del Dr. Clark con sonido"
            media = (
                f'<button type="button" class="hero-video-open" data-hero-open aria-label="{e(play)}">'
                f'<picture><source type="image/webp" srcset="{ctx.a("/assets/img/dr-clark-poster.webp")}">'
                f'<img class="hero-photo" src="{ctx.a("/assets/img/dr-clark-poster.webp")}" alt="" '
                f'width="720" height="1280" loading="lazy" decoding="async"></picture></button>'
            )
        else:
            media = ctx.hero_slide_img(src, alt)
        slides.append(f'<div class="hero-slide{" is-on" if i == 0 else ""}" data-hero-slide>{media}</div>')
    dots = []
    for i, alt in enumerate(alts):
        label = (f"Slide {i + 1}" if en else f"Diapositiva {i + 1}") + f": {alt}"
        selected = "true" if i == 0 else "false"
        tab = "0" if i == 0 else "-1"
        dots.append(
            f'<button type="button" class="hero-dot" role="tab" data-hero-dot="{i}" tabindex="{tab}" '
            f'aria-label="{e(label)}" aria-selected="{selected}"></button>'
        )
    close = "Close" if en else "Cerrar"
    prev_l = "Previous slide" if en else "Diapositiva anterior"
    next_l = "Next slide" if en else "Diapositiva siguiente"
    show_l = "Slideshow" if en else "Presentación"
    chev = (
        '<svg viewBox="0 0 12 20" aria-hidden="true" focusable="false">'
        '<path d="M2 2 L10 10 L2 18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>'
    )
    return (
        f'<div class="hero-show" data-hero-show tabindex="0" role="region" aria-roledescription="{e("carousel" if en else "carrusel")}" aria-label="{e(show_l)}">'
        f'{"".join(slides)}'
        f'<button type="button" class="hero-arrow hero-prev" data-hero-prev aria-label="{e(prev_l)}">'
        f'<span class="hero-chev prev">{chev}</span></button>'
        f'<button type="button" class="hero-arrow hero-next" data-hero-next aria-label="{e(next_l)}">{chev}</button>'
        f'<div class="hero-dots" role="tablist" aria-label="{e("Slides" if en else "Diapositivas")}">{"".join(dots)}</div>'
        f'</div>'
        f'<dialog class="hero-lightbox" id="hero-lightbox" aria-labelledby="hero-lightbox-title">'
        f'<button type="button" class="dialog-x" data-hero-close aria-label="{e(close)}"><span aria-hidden="true">×</span></button>'
        f'<h2 id="hero-lightbox-title" class="sr">{e(alts[3])}</h2>'
        f'<video class="hero-lightbox-video" controls playsinline preload="none" data-src="{ctx.a("/assets/video/dr-clark.mp4")}"></video>'
        f'</dialog>'
    )


def tool_actions(ctx) -> str:
    en = ctx.lang == "en"
    book = "/visit/chat/book/" if en else "/es/visita/chat/reservar/"
    change = "/visit/chat/change/" if en else "/es/visita/chat/cambiar/"
    buttons = [
        f'<a class="card hit" href="{ctx.a(book)}">{e("Request an appointment" if en else "Pedir una cita")}</a>',
        f'<a class="card hit" href="{ctx.a(change)}">{e("Modify an appointment" if en else "Modificar una cita")}</a>',
        f'<button type="button" class="card hit" data-open-chat data-chat-topic="account">{e("Questions about my chart or account" if en else "Preguntas sobre mi expediente o cuenta")}</button>',
    ]
    forms = "/visit/forms/new-patient/" if en else "/es/visita/formularios/paciente-nuevo/"
    buttons.append(
        f'<a class="card hit" href="{ctx.a(forms)}">{e("New patient form" if en else "Formulario para pacientes nuevos")}</a>'
    )
    member = "/visit/forms/membership/" if en else "/es/visita/formularios/membresia/"
    buttons.append(
        f'<a class="card hit" href="{ctx.a(member)}">{e("Membership plan" if en else "Plan de membresía")}</a>'
    )
    pay = "/pay/" if en else "/es/pagar/"
    buttons.append(f'<a class="card hit" href="{ctx.a(pay)}">{e("Make a payment" if en else "Hacer un pago")}</a>')
    video = "/visit/video-visits/" if en else "/es/visita/consulta-por-video/"
    buttons.append(
        f'<a class="card hit teledental-entry" href="{ctx.a(video)}" title="{e(DOXY_HELPER["en" if en else "es"])}">'
        f'<span>{e("Cascade Teledental")}</span>'
        f'{teledental_status(ctx.lang)}</a>'
    )
    ask = "/patients/ask/" if en else "/es/pacientes/preguntar/"
    buttons.append(
        f'<a class="card hit" href="{ctx.a(ask)}">{e("Ask a question" if en else "Hacer una pregunta")}</a>'
    )
    return "".join(buttons)


def render_cosmetic(ctx):
    import cosmetic_page
    return cosmetic_page.render(ctx, e, book, OFFICES)


PROMISES = {
    "en": [
        ("One person, start to finish", "A team member checks you in, stays through the visit, and walks you to the door."),
        ("We don't sell, we educate", "Your dentist explains every option. The choice stays yours."),
        ("No nickel-and-diming", "Many value-adding services are included at no extra cost."),
        ("No surprises", "Nothing new is brought up after the numbing shot."),
        ("Your insurance, your way", "We help you maximize your benefits. We accept most insurance, including Medicaid."),
        ("We respect your time", "If we run late, we track the exact times of every visit from start to finish, and we have several things in place to take care of you."),
        ("Our warranty", "If work fails from a technique or material error, we replace it at no cost while you keep your six-month visits."),
        ("Payment plans", "Plans of 4 and 12 months. Some are at 0% interest on approved credit."),
        ("Modern imaging", "3D cone-beam x-rays that most general dentists do not have."),
        ("A classy family room", "Operatories with a waterfall, instruments kept out of sight, and massage chairs."),
    ],
    "es": [
        ("Una persona, de principio a fin", "Un miembro del equipo lo recibe, permanece durante la visita y lo acompaña hasta la puerta."),
        ("No vendemos, educamos", "Su dentista explica cada opción. La decisión sigue siendo suya."),
        ("Sin cargos menores por todo", "Muchos servicios que añaden valor van incluidos, sin costo extra."),
        ("Sin sorpresas", "No se plantea nada nuevo después de la anestesia."),
        ("Su seguro, a su manera", "Le ayudamos a aprovechar sus beneficios. Aceptamos la mayoría de los seguros, incluido Medicaid."),
        ("Respetamos su tiempo", "Si nos atrasamos, registramos los horarios exactos de cada visita de principio a fin, y tenemos varias medidas para atenderle bien."),
        ("Nuestra garantía", "Si un trabajo falla por un error de técnica o de material, lo reponemos sin costo mientras usted mantenga sus visitas de cada seis meses."),
        ("Planes de pago", "Planes de 4 y de 12 meses. Algunos son al 0% de interés con crédito aprobado."),
        ("Imágenes modernas", "Radiografía 3D de haz cónico, que la mayoría de los dentistas generales no tiene."),
        ("Una sala familiar elegante", "Consultorios con una cascada, los instrumentos fuera de la vista y sillones con masaje."),
    ],
}
# Homepage strip: the four lines that read most directly as a promise.
HOME_PROMISE_INDEXES = (1, 2, 5, 6)


def promise_cards(items) -> str:
    return "".join(
        f'<article class="card promise-card"><h3>{e(title)}</h3><p>{e(text)}</p></article>'
        for title, text in items
    )


def _home_menu_control(ctx, item) -> str:
    """One homepage-box control for a header-menu item, including nested items."""
    en = ctx.lang == "en"
    label = e(item["en"] if en else item["es"])
    action = item.get("action")
    if action == "chat":
        topic = html.escape(item.get("topic") or "account", quote=True)
        return f'<button type="button" data-open-chat data-chat-topic="{topic}">{label}</button>'
    if action == "office-chat":
        return f'<button type="button" data-open-office-chat>{label}</button>'
    if action == "message":
        if item.get("emma") == "question":
            text = "I have a question." if en else "Tengo una pregunta."
        else:
            _title, text = emma_task(ctx, item["emma"])
        escaped = html.escape(text, quote=True)
        return f'<button type="button" data-open-message data-emma-text="{escaped}">{label}</button>'
    url = item["en_url"] if en else item["es_url"]
    return f'<a href="{ctx.a(url)}">{label}</a>'


def _home_menu_rows(ctx, nodes) -> str:
    rows = []
    for item in nodes:
        rows.append(f"<li>{_home_menu_control(ctx, item)}</li>")
        children = item.get("children") or []
        if children and not item.get("action"):
            rows.append(_home_menu_rows(ctx, children))
    return "".join(rows)


def home_menu_columns(ctx) -> str:
    """Three homepage columns. Each lists every item in its header menu, in the same order."""
    en = ctx.lang == "en"
    blocks = []
    for node in NAV:
        heading = node["en"] if en else node["es"]
        blocks.append(
            f'<div class="door home-link-box">'
            f"<h2>{e(heading)}</h2>"
            f'<ul class="home-link-list">{_home_menu_rows(ctx, node.get("children") or [])}</ul>'
            f"</div>"
        )
    return "".join(blocks)


def next_openings(ctx, office_id: str | None = None, limit: int = 2) -> str:
    """Compact live openings. The booking page keeps the full list."""
    en = ctx.lang == "en"
    title = "Next openings" if en else "Próximas citas"
    loading = "Searching for next appointments" if en else "Buscando las próximas citas"
    empty = "No open times are displayed right now. You can still request an appointment or call our offices." if en else "En este momento no se muestran horarios disponibles. Aún puede solicitar una cita o llamar a nuestras oficinas."
    live = "Live" if en else "En vivo"
    book = "/visit/chat/book/" if en else "/es/visita/chat/reservar/"
    office_attr = ""
    if office_id:
        office_attr = f' data-opening-office="{e(office_form_id(office_by_id(office_id)))}"'
    return (
        f'<div class="next-openings" data-next-openings data-book="{e(ctx.a(book))}" '
        f'data-next-limit="{limit}"{office_attr}>'
        f'<div class="next-openings-head">'
        f'<h2>{e(title)}</h2>'
        f'<p class="slots-live" data-next-live hidden>'
        f'{live_pill(live)}</p></div>'
        f'<p class="next-openings-status" data-next-status>'
        f'<span class="slots-search-spin" aria-hidden="true"></span>{e(loading)}</p>'
        f'<p class="next-openings-empty" data-next-empty hidden>{e(empty)}</p>'
        f'<div class="next-openings-grid" data-next-list hidden></div>'
        f'</div>'
    )


def render_home(ctx):
    if ctx.lang == "en":
        lead = "We explain what we see. You decide what to do."
    else:
        lead = "Explicamos lo que vemos. Usted decide qué hacer."
    cards = []
    for office in OFFICES:
        url = f'/contact/{office["id"]}/' if ctx.lang == "en" else f'/es/contacto/{office["id"]}/'
        media = ctx.img(OFFICE_CARD_PHOTOS[office["id"]], "(max-width: 700px) 100vw, 340px")
        cards.append(
            f'<a class="card office-card" data-office-id="{office_form_id(office)}" href="{ctx.a(url)}">{media}<h3>{e(office["name"])}</h3>'
            f'<p>{e(office["phone"])}</p></a>'
        )
    promise_items = [PROMISES[ctx.lang][index] for index in HOME_PROMISE_INDEXES]
    promise_html = promise_cards(promise_items)
    promise_url = "/about/our-promise/" if ctx.lang == "en" else "/es/nosotros/nuestra-promesa/"
    promise_link = "See our promise" if ctx.lang == "en" else "Ver nuestra promesa"
    care_url = "/services/" if ctx.lang == "en" else "/es/servicios/"
    learn_url = "/learn/" if ctx.lang == "en" else "/es/aprender/"
    home = ctx.a("/" if ctx.lang == "en" else "/es/")
    alt = "A mother and daughter smiling together" if ctx.lang == "en" else "Una madre y su hija sonriendo juntas"
    hero_img = (
        f'<picture><source type="image/webp" srcset="{ctx.a("/assets/hero-640.webp")} 640w, {ctx.a("/assets/hero-960.webp")} 960w, {ctx.a("/assets/hero-1400.webp")} 1400w" sizes="(max-width: 900px) 100vw, 50vw">'
        f'<img class="hero-photo" src="{ctx.a("/assets/hero-1400.jpg")}" '
        f'srcset="{ctx.a("/assets/hero-640.jpg")} 640w, {ctx.a("/assets/hero-960.jpg")} 960w, {ctx.a("/assets/hero-1400.jpg")} 1400w" '
        f'sizes="(max-width: 900px) 100vw, 50vw" alt="{e(alt)}" width="2400" height="1600" fetchpriority="high" decoding="async"></picture>'
    )
    book_url = "/visit/chat/book/" if ctx.lang == "en" else "/es/visita/chat/reservar/"
    visit_url = "/visit/" if ctx.lang == "en" else "/es/visita/"
    forms_url = "/visit/forms/new-patient/" if ctx.lang == "en" else "/es/visita/formularios/paciente-nuevo/"
    new_url = "/visit/new-patients/" if ctx.lang == "en" else "/es/visita/pacientes-nuevos/"
    pay_url = "/pay/" if ctx.lang == "en" else "/es/pagar/"
    video_url = "/visit/video-visits/" if ctx.lang == "en" else "/es/visita/consulta-por-video/"
    places = "/contact/" if ctx.lang == "en" else "/es/contacto/"
    cosmetic = "/cosmetic/" if ctx.lang == "en" else "/es/cosmetic/"
    eyebrow = "Cascade Family Dental"
    request = "Request an appointment" if ctx.lang == "en" else "Pedir cita"
    call_l = "Call" if ctx.lang == "en" else "Llamar"
    message_l = "Chat with our office" if ctx.lang == "en" else "Chatea con nuestra oficina"
    way_eye = "Our promise" if ctx.lang == "en" else "Nuestra promesa"
    way_h = "We don't sell, we educate" if ctx.lang == "en" else "No vendemos, educamos"
    care_h = "Care for every smile in your family" if ctx.lang == "en" else "Cuidado para cada sonrisa de su familia"
    see_care = "See all services" if ctx.lang == "en" else "Ver todos los servicios"
    cosmetic_l = "Cosmetic dentistry" if ctx.lang == "en" else "Odontología cosmética"
    first_h = "Your first visit" if ctx.lang == "en" else "Su primera visita"
    forms_l = "New patient form" if ctx.lang == "en" else "Formulario para pacientes nuevos"
    tools_h = "Patient tools" if ctx.lang == "en" else "Herramientas para pacientes"
    find_h = "Your office" if ctx.lang == "en" else "Su oficina"
    directions_l = "Directions" if ctx.lang == "en" else "Cómo llegar"
    cta_h = "We'd love to meet your family." if ctx.lang == "en" else "Nos encantaría conocer a su familia."
    if ctx.lang == "en":
        steps = [
            "Request a time on the appointment page, or tap an opening. Chat with our office to secure it. The request does not book the visit by itself.",
            "Fill out the new-patient forms online. When you send them, they are emailed to our team. You can also call and we will help.",
            "Bring a photo ID and your insurance card if you have one. No insurance? Ask about the membership plan.",
            "The first visit is a checkup and a conversation. We explain what we see. You decide what to do.",
        ]
        care_cards = [
            ("/care/prevention-kids/cleanings/", "Cleanings", "The buildup a toothbrush leaves behind."),
            ("/care/prevention-kids/children/", "Pediatric dentistry", "Happy visits, and parents close by."),
            ("/care/cosmetic/whitening/", "Whitening", "Trays at home, or a visit in the office."),
            ("/care/cosmetic/veneers/", "Veneers", "A thin cover on the front of a tooth."),
            ("/care/missing-teeth/implants/", "Dental implants", "A post in the bone, then a tooth."),
            ("/care/orthodontics/aligners/", "Aligner braces", "A series of clear trays, if the bite allows it."),
            ("/care/restorative/root-canals/", "Root canals", "Treat the inside of a tooth so you can keep it."),
            ("/visit/video-visits/", "Cascade Teledental", "For urgent dental concerns during office hours. Not for routine visits."),
        ]
        emergency = "For dental emergencies only, call the office during business hours. This is a phone call, not a routine visit."
        emergency_h = "Dental emergency? Teledental"
        call_office = "Call your office"
    else:
        steps = [
            "Pida una hora en la página de citas, o toque un horario disponible. Chatee con nuestra oficina para asegurarlo. La solicitud no reserva la visita por sí sola.",
            "Llene los formularios de paciente nuevo en línea. Al enviarlos, se mandan por correo a nuestro equipo. También puede llamar y le ayudamos.",
            "Traiga una identificación con foto y su tarjeta del seguro si tiene una. ¿Sin seguro? Pregunte por el plan de membresía.",
            "La primera visita es una revisión y una conversación. Explicamos lo que vemos. Usted decide qué hacer.",
        ]
        care_cards = [
            ("/es/cuidado/prevencion-y-ninos/limpiezas/", "Limpiezas", "Lo que el cepillo no alcanza a quitar."),
            ("/es/cuidado/prevencion-y-ninos/ninos/", "Odontología pediátrica", "Visitas felices, con los padres cerca."),
            ("/es/cuidado/estetica/blanqueamiento/", "Blanqueamiento", "Férulas en casa, o una visita en la oficina."),
            ("/es/cuidado/estetica/carillas/", "Carillas", "Una cubierta delgada en el frente de un diente."),
            ("/es/cuidado/dientes-ausentes/implantes/", "Implantes dentales", "Un poste en el hueso, y después un diente."),
            ("/es/cuidado/ortodoncia/alineadores/", "Frenos con alineadores", "Una serie de férulas transparentes, si la mordida lo permite."),
            ("/es/cuidado/restauracion/endodoncia/", "Tratamientos de conducto", "Tratar el interior de un diente para poder conservarlo."),
            ("/es/visita/consulta-por-video/", "Cascade Teledental", "Para problemas dentales urgentes en el horario de la oficina. No es para visitas de rutina."),
        ]
        emergency = "Solo para emergencias dentales, llame a la oficina en el horario de atención. Es una llamada telefónica, no una visita de rutina."
        emergency_h = "¿Emergencia dental? Teledental"
        call_office = "Llame a su oficina"
    care_html = "".join(
        f'<a class="card service-card" href="{ctx.a(url)}">{LINE_ICON}<h3>{e(title)}</h3><p>{e(text)}</p></a>'
        for url, title, text in care_cards
    )
    step_html = "".join(f"<li>{e(step)}</li>" for step in steps)
    smiles = [
        ("veneer0a.jpg", "veneer0b.jpg"),
        ("whiten1a.jpg", "whiten1b.jpg"),
    ]
    before = "Before" if ctx.lang == "en" else "Antes"
    after = "After" if ctx.lang == "en" else "Después"
    smile_html = "".join(
        f'<figure class="ba"><img src="{ctx.a("/assets/smiles/"+a)}" alt="{e(before)}" width="500" height="281" loading="lazy">'
        f'<img src="{ctx.a("/assets/smiles/"+b)}" alt="{e(after)}" width="500" height="281" loading="lazy">'
        f'<figcaption><span>{e(before)}</span><span>{e(after)}</span></figcaption></figure>'
        for a, b in smiles
    )
    tools = [
        (pay_url, "Make a payment" if ctx.lang == "en" else "Hacer un pago"),
        (forms_url, forms_l),
        (video_url, "Cascade Teledental"),
        ("#message-emma", message_l),
        (places, "Directions" if ctx.lang == "en" else "Cómo llegar"),
    ]
    tool_html = "".join(
        f'<a class="card tool-card{" " if url != "#message-emma" else ""}" {"data-open-message href=\"#message-emma\"" if url=="#message-emma" else f"href=\"{ctx.a(url)}\""}><h3>{e(label)}</h3></a>'
        for url, label in tools
    )
    office_html = []
    for office in OFFICES:
        url = f'/contact/{office["id"]}/' if ctx.lang == "en" else f'/es/contacto/{office["id"]}/'
        media = ctx.img(OFFICE_CARD_PHOTOS[office["id"]], "(max-width: 700px) 100vw, 340px")
        maps = office["map"]
        office_html.append(
            f'<article class="card office-card" data-office-hours data-office-id="{office_form_id(office)}">'
            f'{media}<h3><a href="{ctx.a(url)}">{e(office["name"])}</a></h3>'
            f'<p>{e(office["street"])}<br>{e(office["city"])}</p>'
            f'<p class="ctas"><button type="button" class="btn secondary" data-open-call>{e(call_l)}</button>'
            f'<a class="btn secondary" href="{e(maps)}" target="_blank" rel="noopener">{e(directions_l)}</a></p></article>'
        )
    return f'''<section class="home-hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1>{e("Care that knows your family by name" if ctx.lang == "en" else "Un cuidado que conoce a su familia por su nombre")}</h1>
      <p class="lede">{e(lead)}</p>
      <div class="ctas">
        <a class="btn" href="{ctx.a(book_url)}">{e(request)}</a>
        <button type="button" class="btn secondary" data-open-call>{e(call_l)}</button>
      </div>
      {request_ratings(ctx)}
    </div>
    <div class="hero-frame">{hero_visual(ctx)}</div>
  </div>
</section>
<section class="section"><div class="wrap">
  {next_openings(ctx, limit=2)}
</div></section>
<section class="section"><div class="wrap">
  <p class="eyebrow">{e(way_eye)}</p>
  <h2>{e(way_h)}</h2>
  <div class="promise-grid home-promises">{promise_html}</div>
  <p class="section-more"><a href="{ctx.a(promise_url)}">{e(promise_link)}</a></p>
</div></section>
<section class="section doorways" id="patient-tools"><div class="wrap">
  <div class="home-trio">{home_menu_columns(ctx)}</div>
</div></section>
<section class="section"><div class="wrap">
  <h2>{e(care_h)}</h2>
  <div class="care-grid">{care_html}</div>
  <p class="ctas"><a class="btn" href="{ctx.a(book_url)}">{e(request)}</a> <a class="btn secondary" href="{ctx.a(care_url)}">{e(see_care)}</a> <a class="btn secondary" href="{ctx.a(cosmetic)}">{e(cosmetic_l)}</a></p>
</div></section>
{home_videos(ctx)}
{home_reviews(ctx)}
<section class="section"><div class="wrap">
  <h2>{e(first_h)}</h2>
  <ol class="steps">{step_html}</ol>
  <p class="ctas"><a class="btn secondary" href="{ctx.a(forms_url)}">{e(forms_l)}</a> <a class="btn" href="{ctx.a(book_url)}">{e(request)}</a></p>
</div></section>
<section class="section band-ivory"><div class="wrap">
  <h2>{e("Cosmetic dentistry" if ctx.lang=="en" else "Odontología cosmética")}</h2>
  <div class="ba-grid">{smile_html}</div>
  <p class="ctas"><a class="btn" href="{ctx.a(cosmetic)}">{e("See before-and-afters" if ctx.lang=="en" else "Ver antes y después")}</a>
  <a class="btn secondary" href="https://www.instagram.com/cascadefamily/" target="_blank" rel="noopener">Instagram</a></p>
</div></section>
<section class="section band-danger"><div class="wrap">
  <h2>{e(emergency_h)}</h2>
  <p>{e(emergency)}</p>
  <p><button type="button" class="btn" data-open-call>{e(call_office)}</button></p>
</div></section>
<section class="section"><div class="wrap">
  <h2>{e(find_h)}</h2>
  {hours_glance(ctx)}
  <div class="grid cards">{"".join(office_html)}</div>
</div></section>
<section class="cta-band"><div class="wrap">
  <h2>{e(cta_h)}</h2>
  <p class="ctas"><a class="btn ink" href="{ctx.a(book_url)}">{e(request)}</a> <button type="button" class="btn secondary dark" data-open-call>{e(call_l)}</button></p>
</div></section>'''


def render_emergency_hub(ctx):
    intro = "These are general steps, the kind a dentist would give over the phone. They are not a diagnosis. Call us so we can see you." if ctx.lang == "en" else "Estos son pasos generales, del tipo que un dentista daría por teléfono. No son un diagnóstico. Llámenos para que podamos verlo."
    cards = []
    for item in EMERGENCIES:
        url = f'/emergency/{item["slug"]}/' if ctx.lang == "en" else f'/es/emergencia/{item["es"]}/'
        title = item["title"][0 if ctx.lang == "en" else 1]
        cards.append(f'<a class="card" href="{ctx.a(url)}"><h2>{e(title)}</h2><p>{e(item["card"][0 if ctx.lang == "en" else 1])}</p></a>')
    after = "/emergency/after-hours/" if ctx.lang == "en" else "/es/emergencia/fuera-de-horario/"
    after_label = "After hours: who to call" if ctx.lang == "en" else "Fuera de horario: a quién llamar"
    calls = []
    for office in OFFICES:
        hours = " · ".join(
            f"{day} {when}" for day, when in hours_compact(office["id"], ctx.lang)
        )
        calls.append(
            f'<div class="emergency-office">'
            f'<a class="btn" href="tel:{office["tel"]}">{e(office["name"])} · {e(office["phone"])}</a>'
            f'<p class="emergency-hours">{e(hours)}</p></div>'
        )
    call_row = f'<div class="emergency-calls">{"".join(calls)}</div>'
    chat_intro = (
        "Need to be seen right away? Chat with our office below to schedule a focused exam on your emergency."
        if ctx.lang == "en" else
        "¿Necesita que lo veamos de inmediato? Chatee con nuestra oficina abajo para programar un examen enfocado en su emergencia."
    )
    chat = (
        f'<div class="emergency-chat book-stack" data-emma data-patient-type="NEW PATIENT" data-context="emergency limited exam">'
        f'<article class="request-compact">'
        f'<p class="request-line">{e(chat_intro)}</p>'
        f'<p class="carried-office" data-request-office></p>'
        f'{chat_office_picker(ctx)}'
        f'{chat_clear_button(ctx)}'
        f'{book_chat_form(ctx)}'
        f'</article></div>'
    )
    return section(
        f'<h1>{e(ctx.page_title)}</h1><div class="prose">{p(intro)}{after_hours_line(ctx)}</div>{flag(ctx)}'
        f'{call_row}{chat}'
        f'<div class="grid cards">{"".join(cards)}'
        f'<a class="card" href="{ctx.a(after)}"><h2>{e(after_label)}</h2></a></div>'
    )


def render_emergency(item):
    def _render(ctx):
        lang = 0 if ctx.lang == "en" else 1
        bullets = "".join(f"<li>{e(b)}</li>" for b in item["bullets"][lang])
        link = ""
        if item.get("more"):
            url = item["more"][0] if ctx.lang == "en" else item["more"][1]
            label = item["more"][2] if ctx.lang == "en" else item["more"][3]
            link = f'<p><a href="{ctx.a(url)}">{e(label)}</a></p>'
        return section(f'<div class="prose"><h1>{e(item["title"][lang])}</h1>{"".join(p(x) for x in item["paras"][lang])}<ul>{bullets}</ul>{link}{after_hours_line(ctx)}{flag(ctx)}{ctx.calls()}</div>')
    return _render


def render_after_hours(ctx):
    if ctx.lang == "en":
        paras = [
            "For after-hours emergencies, call your office; the recorded message will direct you to the on-call doctor.",
            "If you cannot reach us and you are in danger, use the red-flag line below.",
        ]
    else:
        paras = [
            "Para emergencias fuera de horario, llame a su oficina; el mensaje grabado le indicará al doctor de turno.",
            "Si no puede comunicarse con nosotros y está en peligro, use la línea de alarma de abajo.",
        ]
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras)}{flag(ctx)}{ctx.hours()}{ctx.calls()}</div>')


def render_contact(ctx):
    intro = "Call the office you want. Each one keeps its own hours." if ctx.lang == "en" else "Llame a la oficina que prefiera. Cada una tiene su propio horario."
    cards = []
    for office in OFFICES:
        url = f'/contact/{office["id"]}/' if ctx.lang == "en" else f'/es/contacto/{office["id"]}/'
        media = ctx.img(OFFICE_CARD_PHOTOS[office["id"]], "(max-width: 700px) 100vw, 340px")
        near = office["near_en"] if ctx.lang == "en" else office["near_es"]
        hours = "".join(
            f'<p class="loc-hours"><span>{e(day)}</span> <span>{e(when)}</span></p>'
            for day, when in hours_rows(office["id"], ctx.lang)
        )
        cards.append(
            f'<article class="card" data-office-id="{office_form_id(office)}">{media}<h2><a href="{ctx.a(url)}">{e(office["name"])}</a></h2>'
            f'<p>{e(office["street"])}<br>{e(office["city"])}</p>'
            f'<p><a href="tel:{office["tel"]}">{e(office["phone"])}</a><br>'
            f'<a href="mailto:{office["email"]}">{e(office["email"])}</a></p>'
            f'<p>{e(near)}</p><div class="loc-hours-list">{hours}</div></article>'
        )
    return section(
        f'<div class="contact-stack"><div class="contact-main">'
        f'<h1>{e(ctx.page_title)}</h1><div class="prose">{p(intro)}</div>{ask_emma(ctx, "care")}'
        f'<div class="grid cards">{"".join(cards)}</div></div>'
        f'</div>'
    )


def render_office(office):
    def _render(ctx):
        near = office["near_en"] if ctx.lang == "en" else office["near_es"]
        directions = "Directions" if ctx.lang == "en" else "Cómo llegar"
        email_l = "Email" if ctx.lang == "en" else "Correo"
        if office["id"] in OFFICE_PAGE_PHOTOS:
            hero_key, gallery_keys = OFFICE_PAGE_PHOTOS[office["id"]]
            hero = f'<div class="page-hero">{ctx.img(hero_key, "(max-width: 900px) 100vw, 1120px", eager=True)}</div>'
            gallery = '<div class="gallery">' + "".join(ctx.figure(k, "(max-width: 700px) 100vw, 46vw") for k in gallery_keys) + "</div>"
            gallery_h = "Inside the office" if ctx.lang == "en" else "Dentro de la oficina"
        else:
            hero = ""
            gallery = ""
            gallery_h = ""
        fax = ""
        if office["fax"]:
            label = "Fax" if ctx.lang == "en" else "Fax"
            fax = f"<p>{label}: {e(office['fax'])}</p>"
        maps = "Open in maps" if ctx.lang == "en" else "Abrir en el mapa"
        gallery_html = f"<h2>{e(gallery_h)}</h2>{gallery}" if gallery else ""
        title = "Request an appointment" if ctx.lang == "en" else "Pedir una cita"
        line = (
            "Chat with us here to get one of these appointments."
            if ctx.lang == "en" else
            "Chatee con nosotros aquí para obtener una de estas citas."
        )
        request = (
            f'<article class="request-compact">'
            f'<p class="eyebrow">{"NEW PATIENT" if ctx.lang == "en" else "PACIENTE NUEVO"}</p>'
            f'<h1>{e(office["name"])}</h1>'
            f'<p class="request-line">{e(title)}. {e(line)}</p>'
            f'{request_ratings(ctx, office["id"])}'
            f'<p class="carried-office" data-request-office></p>'
            f'{chat_office_picker(ctx)}'
            f'{chat_clear_button(ctx)}'
            f'{book_chat_form(ctx)}'
            f'</article>'
        )
        return (
            f'<section class="office-top"><div class="wrap">{hero}'
            f'<div class="book-stack" data-emma data-patient-type="NEW PATIENT" data-context="request appointment" data-page-office="{e(office_form_id(office))}">{hours_glance(ctx)}{slots_box(ctx, office_form_id(office))}{request}</div>'
            f'<p class="ctas"><a class="btn secondary" href="tel:{office["tel"]}">{e(ctx.t("call"))}</a>'
            f'<a class="btn secondary" href="{office["map"]}" target="_blank" rel="noopener">{e(directions)}</a>'
            f'<a class="btn secondary" href="mailto:{office["email"]}">{e(email_l)}</a></p>'
            f'</div></section>'
            f'<div class="wrap office-facts">'
            f'<article class="card"><h2>{e(ctx.t("hours_heading"))}</h2>{ctx.office_hours(office)}</article>'
            f'<article class="card"><h2>{e("Address" if ctx.lang=="en" else "Dirección")}</h2>'
            f'<p>{e(office["street"])}<br>{e(office["city"])}</p><p>{e(near)}</p>'
            f'<p><a href="tel:{office["tel"]}">{e(office["phone"])}</a></p>'
            f'<p><a href="mailto:{office["email"]}">{e(office["email"])}</a></p>{fax}'
            f'<p><a href="{office["map"]}" target="_blank" rel="noopener noreferrer">{e(maps)}</a></p></article></div>'
            f'<section class="section"><div class="wrap">{office_doctors(ctx, office)}{gallery_html}'
            f'{office_reviews(ctx, office)}</div></section>'
        )
    return _render


def render_pay(ctx):
    if ctx.lang == "en":
        title_note = "Pay on our secure card page. The office accepts MasterCard, Visa, Discover, American Express, and CareCredit."
        button = "Pay my bill"
    else:
        title_note = "Pague en nuestra página segura de tarjetas. La oficina acepta MasterCard, Visa, Discover, American Express y CareCredit."
        button = "Pagar mi cuenta"
    # The visible href is the interim URL. payment.js resets it from PAYMENT_PORTAL_URL.
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(title_note)}'
        f'<p><a class="btn gold" data-payment-portal href="{PAYMENT_URL}" target="_blank" rel="noopener noreferrer">{e(button)}</a></p>'
        f'<p class="muted">{e("This opens the payment company in a new tab. We do not see your card number on this website.") if ctx.lang=="en" else "Esto abre la página de pagos en una pestaña nueva. Este sitio no ve el número de su tarjeta."}</p>'
        f'</div>'
    )


def render_visit(ctx):
    if ctx.lang == "en":
        intro = "A visit should feel calm and clear. Start here if you are new, if you need forms, or if you have an urgent dental concern."
        cards = [
            ("/visit/new-patients/", "New patients", "What to expect the first time."),
            ("/visit/chat/book/", "Request an appointment", "Call the office you want."),
            ("/visit/forms/new-patient/", "New patient form", "Phone-friendly forms. They are emailed to the office."),
            ("/visit/video-visits/", "Cascade Teledental", "For urgent dental concerns during office hours. Not for routine visits."),
            ("/visit/comfort/", "How we are different", "Comfort, value, and excellence."),
            ("/visit/sedation/", "Nervous about the dentist?", "Nitrous, and how we talk about sedation."),
        ]
    else:
        intro = "Una visita debe sentirse tranquila y clara. Empiece aquí si es nuevo, si necesita formularios, o si tiene un problema dental urgente."
        cards = [
            ("/es/visita/pacientes-nuevos/", "Pacientes nuevos", "Qué esperar la primera vez."),
            ("/es/visita/chat/reservar/", "Pedir cita", "Llame a la oficina que prefiera."),
            ("/es/visita/formularios/paciente-nuevo/", "Formulario para pacientes nuevos", "Formularios para el teléfono. Se envían por correo a la oficina."),
            ("/es/visita/consulta-por-video/", "Cascade Teledental", "Para problemas dentales urgentes en el horario de la oficina. No es para visitas de rutina."),
            ("/es/visita/comodidad/", "Qué nos hace diferentes", "Comodidad, valor y excelencia."),
            ("/es/visita/sedacion/", "¿Nervioso con el dentista?", "Óxido nitroso y cómo hablamos de la sedación."),
        ]
    grid = "".join(f'<a class="card" href="{ctx.a(u)}"><h2>{e(h)}</h2><p>{e(t)}</p></a>' for u, h, t in cards)
    return section(f'<h1>{e(ctx.page_title)}</h1><div class="prose">{p(intro)}</div>{couch(ctx)}<div class="grid cards">{grid}</div>')


def render_new_patients(ctx):
    if ctx.lang == "en":
        steps = [
            "Request a time on the appointment page, or tap an opening. Chat with our office to secure it. The request does not book the visit by itself.",
            "Fill out the new-patient forms online. When you send them, they are emailed to our team. You can also call and we will help.",
            "Bring a photo ID and your insurance card if you have one. No insurance? Ask about the membership plan.",
            "The first visit is a checkup and a conversation. We explain what we see. You decide what to do.",
        ]
    else:
        steps = [
            "Pida una hora en la página de citas, o toque un horario disponible. Chatee con nuestra oficina para asegurarlo. La solicitud no reserva la visita por sí sola.",
            "Llene los formularios de paciente nuevo en línea. Al enviarlos, se mandan por correo a nuestro equipo. También puede llamar y le ayudamos.",
            "Traiga una identificación con foto y su tarjeta del seguro si tiene una. ¿Sin seguro? Pregunte por el plan de membresía.",
            "La primera visita es una revisión y una conversación. Explicamos lo que vemos. Usted decide qué hacer.",
        ]
    lis = "".join(f"<li>{e(s)}</li>" for s in steps)
    forms = "/visit/forms/new-patient/" if ctx.lang == "en" else "/es/visita/formularios/paciente-nuevo/"
    label = "New patient form" if ctx.lang == "en" else "Formulario para pacientes nuevos"
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1><ol>{lis}</ol><p><a href="{ctx.a(forms)}">{e(label)}</a></p>'
        f'{book(ctx)}{ask_emma(ctx, "forms")}</div>'
    )


EMMA_TASKS = {
    "appointment": {
        "en_label": "Request an appointment",
        "es_label": "Pedir una cita",
        "en_text": "Request an appointment.",
        "es_text": "Pedir una cita.",
    },
    "change": {
        "en_label": "Modify an appointment",
        "es_label": "Modificar una cita",
        "en_text": "I'd like to modify my appointment.",
        "es_text": "Quisiera modificar mi cita.",
    },
    "forms": {
        "en_label": "New patient form",
        "es_label": "Formulario para pacientes nuevos",
        "en_text": "New patient form",
        "es_text": "Formulario para pacientes nuevos",
    },
    "insurance": {
        "en_label": "Insurance and payment questions",
        "es_label": "Preguntas de seguro y de pago",
        "en_text": "Insurance and payment questions",
        "es_text": "Preguntas de seguro y de pago",
    },
    "care": {
        "en_label": "Ask a question about your care or our offices",
        "es_label": "Preguntar sobre su cuidado o nuestras oficinas",
        "en_text": "Ask a question about your care or our offices",
        "es_text": "Preguntar sobre su cuidado o nuestras oficinas",
    },
    "account": {
        "en_label": "Check on a family member's account",
        "es_label": "Consultar la cuenta de un familiar",
        "en_text": "Check on a family member's account",
        "es_text": "Consultar la cuenta de un familiar",
    },
}


def emma_task(ctx, key: str) -> tuple[str, str]:
    item = EMMA_TASKS[key]
    lang = ctx.lang
    return item[f"{lang}_label"], item[f"{lang}_text"]


def emma_home(ctx) -> str:
    en = ctx.lang == "en"
    heading = "Chat with our office" if en else "Chatea con nuestra oficina"
    intro = "The office answers in English or Spanish, day or night." if en else "La oficina responde en inglés o en español, de día o de noche."
    note = "The office sends a verification code to a parent on the account first." if en else "La oficina envía primero un código de verificación a un padre o madre de la cuenta."
    cards = []
    for key in ("appointment", "change", "forms", "insurance"):
        title, text = emma_task(ctx, key)
        cards.append(
            f'<button type="button" class="card emma-task" data-open-message data-emma-text="{html.escape(text, quote=True)}">{e(title)}</button>'
        )
    account_label, account_text = emma_task(ctx, "account")
    return (
        f'<section class="section emma-ask" aria-labelledby="emma-heading"><div class="wrap">'
        f'<h2 id="emma-heading">{e(heading)}</h2><p>{e(intro)}</p>'
        f'<div class="emma-tasks">{"".join(cards)}</div>'
        f'<p><button type="button" class="text-link" data-open-message data-emma-account data-emma-text="{html.escape(account_text, quote=True)}">{e(account_label)}</button></p>'
        f'<p class="emma-account-note">{e(note)}</p>'
        f'</div></section>'
    )


def ask_emma(ctx, key: str, label: str | None = None) -> str:
    if not label:
        label = "Ask a question" if ctx.lang == "en" else "Hacer una pregunta"
    _title, text = emma_task(ctx, key)
    account = " data-emma-account" if key == "account" else ""
    return (
        f'<p class="ctas"><button type="button" class="btn secondary hit" data-open-message '
        f'data-emma-text="{html.escape(text, quote=True)}"{account}>{e(label)}</button></p>'
    )


def sms_consent_field(ctx) -> str:
    privacy_href, terms_href = intake_forms.sms_links(ctx)
    return intake_forms.sms_consent_html(ctx.lang, privacy_href, terms_href)


def message_form(ctx) -> str:
    en = ctx.lang == "en"
    done = "/message/done/" if en else "/es/mensaje/listo/"
    options = "".join(
        f'<option value="{html.escape(value, quote=True)}">{e(label)}</option>'
        for value, label in intake_forms.OFFICES
    )
    labels = {
        "first": "First name" if en else "Nombre",
        "last": "Last name" if en else "Apellido",
        "phone": "Phone" if en else "Teléfono",
        "email": "Email" if en else "Correo electrónico",
        "office": "Office" if en else "Oficina",
        "choose": "Choose an office" if en else "Elija una oficina",
        "message_label": "Message" if en else "Mensaje",
        "send": "Chat with our office" if en else "Chatea con nuestra oficina",
        "call": "Prefer to talk? Call" if en else "¿Prefiere hablar? Llamar",
        "chips": "Ways to reach the office" if en else "Formas de contactar a la oficina",
        "account_note": "The office sends a verification code to a parent on the account first." if en else "La oficina envía primero un código de verificación a un padre o madre de la cuenta.",
    }
    t = {key: e(value) for key, value in labels.items()}
    chips = []
    for key in ("appointment", "change", "forms", "insurance"):
        title, text = emma_task(ctx, key)
        chips.append(
            f'<button type="button" class="emma-chip" data-emma-fill="{html.escape(text, quote=True)}" aria-pressed="false">{e(title)}</button>'
        )
    return f'''<form id="message-form" method="POST" action="https://formsubmit.co/{intake_forms.EMAIL}" data-subject-base="Website Message" aria-label="{e("Your question" if en else "Su pregunta")}">
        <div class="emma-chips" role="group" aria-label="{t["chips"]}">{"".join(chips)}</div>
        <p><button type="button" class="text-link" data-open-call>{t["call"]}</button></p>
        <p class="emma-account-note" data-emma-account-note hidden>{t["account_note"]}</p>
        <input type="hidden" name="_subject" value="Website Message">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="true">
        <input type="hidden" name="_next" value="{intake_forms.ORIGIN}{done}">
        <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
        <input type="hidden" name="form_type" value="message">
        <input type="hidden" name="form_version" value="2">
        <input type="hidden" name="language" value="{ctx.lang}">
        <div class="message-grid">
          <label>{t["first"]}<input name="first_name" autocomplete="given-name"></label>
          <label>{t["last"]}<input name="last_name" autocomplete="family-name"></label>
          <label>{t["phone"]}<input name="phone" type="tel" autocomplete="tel"></label>
          <label>{t["email"]}<input name="email" type="email" autocomplete="email"></label>
        </div>
        {sms_consent_field(ctx)}
        <label>{t["office"]}<select name="office"><option value="">{t["choose"]}</option>{options}</select></label>
        <label>{t["message_label"]}<textarea name="message"></textarea></label>
        <button class="btn" type="submit">{t["send"]}</button>
      </form>'''


def request_form(ctx, preset="request") -> str:
    en = ctx.lang == "en"
    done = "/message/done/" if en else "/es/mensaje/listo/"
    options = "".join(
        f'<option value="{html.escape(value, quote=True)}">{e(label)}</option>'
        for value, label in intake_forms.OFFICES
    )
    if en:
        intro = "Send a request. Chat with our office to secure a time. Sending this form does not book the visit by itself."
        task = "What do you need?"
        request_opt = "Request an appointment"
        change_opt = "Modify an appointment"
        note = "Anything we should know"
        send = "Send request"
    else:
        intro = "Envíe una solicitud. Chatee con nuestra oficina para asegurar una hora. Enviar este formulario no reserva la visita por sí solo."
        task = "¿Qué necesita?"
        request_opt = "Pedir una cita"
        change_opt = "Modificar una cita"
        note = "Algo que debamos saber"
        send = "Enviar solicitud"
    labels = {
        "first": "First name" if en else "Nombre",
        "last": "Last name" if en else "Apellido",
        "phone": "Phone" if en else "Teléfono",
        "email": "Email" if en else "Correo electrónico",
        "office": "Office" if en else "Oficina",
        "choose": "Choose an office" if en else "Elija una oficina",
    }
    t = {key: e(value) for key, value in labels.items()}
    return f'''<form id="request-form" method="POST" action="https://formsubmit.co/{intake_forms.EMAIL}" data-subject-base="Appointment request">
        <p>{e(intro)}</p>
        <input type="hidden" name="_subject" value="Appointment request">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="true">
        <input type="hidden" name="_next" value="{intake_forms.ORIGIN}{done}">
        <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
        <input type="hidden" name="form_type" value="appointment_request">
        <input type="hidden" name="form_version" value="1">
        <input type="hidden" name="language" value="{ctx.lang}">
        <label>{e(task)}<select name="request_task" required>
          <option value="request"{" selected" if preset != "change" else ""}>{e(request_opt)}</option>
          <option value="change"{" selected" if preset == "change" else ""}>{e(change_opt)}</option>
        </select></label>
        <div class="message-grid">
          <label>{t["first"]}<input name="first_name" autocomplete="given-name" required></label>
          <label>{t["last"]}<input name="last_name" autocomplete="family-name" required></label>
          <label>{t["phone"]}<input name="phone" type="tel" autocomplete="tel" required></label>
          <label>{t["email"]}<input name="email" type="email" autocomplete="email" required></label>
        </div>
        {sms_consent_field(ctx)}
        <label>{t["office"]}<select name="office" required><option value="">{t["choose"]}</option>{options}</select></label>
        <label>{e(note)}<textarea name="message"></textarea></label>
        <button class="btn" type="submit">{e(send)}</button>
      </form>'''


def render_book(ctx):
    title = "Request an appointment" if ctx.lang == "en" else "Pedir una cita"
    return section(
        f'<h1>{e(title)}</h1>'
        f'<div class="visit-with-hours">'
        f'<div class="prose">{request_form(ctx)}{ctx.calls()}</div>'
        f'{ctx.hours()}'
        f'</div>'
    )


def render_schedule(ctx, preset):
    en = ctx.lang == "en"
    note = (
        "Send the request below, or call. Sending the form does not book the visit by itself."
        if en else
        "Envíe la solicitud de abajo, o llame. Enviar el formulario no reserva la visita por sí solo."
    )
    phones = "".join(
        f'<a class="btn secondary" data-office-id="{office_form_id(office)}" href="tel:{office["tel"]}">{e(office["name"])} · {e(office["phone"])}</a>'
        for office in OFFICES
    )
    topic = "change" if preset == "change" else "book"
    chat = (
        f'<form class="ask-chat" data-ask-chat data-chat-composer hidden data-topic="{topic}">'
        f'<div class="ask-log" role="log" aria-live="polite"></div>'
        f'<div class="chat-composer">'
        f'<label class="chat-composer-field"><span class="sr">{e("Your message" if en else "Su mensaje")}</span><textarea name="message" rows="1" required enterkeyhint="send" placeholder="{e("Your message" if en else "Su mensaje")}"></textarea></label>'
        f'{chat_actions(en, "Send" if en else "Enviar", "ask-speech-note")}</div></form>'
    )
    return section(
        f'<div class="visit-with-hours" data-chat-topic="{topic}">'
        f'<div class="chat-fallback"><div class="prose">{p(note)}</div>{request_form(ctx, preset)}'
        f'<div class="ctas">{phones}</div></div>{chat}'
        f'{hours_glance(ctx)}'
        f'</div>'
    )


def _emma_request(ctx, patient_type: str, context: str, intro: str, preset: str, note: str = "") -> str:
    body = (
        f'<div class="visit-with-hours">'
        f'<div class="prose">{request_form(ctx, preset)}</div>'
        f'{hours_glance(ctx)}'
        f'</div>'
    )
    return section(emma_landing(ctx, patient_type, context, intro, body, note))


def chat_actions(en: bool, send_label: str, note_id: str) -> str:
    """iPhone-style microphone and send. Read aloud stays as a quiet extra control."""
    mic = "Speak" if en else "Hablar"
    speak = "Read aloud" if en else "Leer en voz alta"
    send = send_label or ("Send" if en else "Enviar")
    return (
        f'<div class="chat-actions">'
        f'<button class="chat-icon-btn" type="button" data-chat-mic aria-pressed="false" '
        f'aria-label="{e(mic)}" title="{e(mic)}">{CHAT_MIC_ICON}</button>'
        f'<button class="chat-icon-btn chat-speak-btn" type="button" data-chat-speak aria-pressed="false" '
        f'aria-label="{e(speak)}" title="{e(speak)}">{CHAT_SPEAK_ICON}</button>'
        f'<button class="chat-icon-btn chat-send" type="submit" aria-label="{e(send)}" title="{e(send)}">{CHAT_SEND_ICON}</button>'
        f'</div>'
    )


def chat_notice(en: bool) -> str:
    text = (
        "General questions only."
        if en else
        "Solo preguntas generales."
    )
    return f'<p class="chat-notice">{e(text)}</p>'


def chat_offline(en: bool) -> str:
    line = "Live chat is offline right now." if en else "El chat en vivo no está disponible en este momento."
    call = "Call the office" if en else "Llamar a la oficina"
    return (
        f'<div class="chat-offline" data-chat-offline role="status" hidden>'
        f'<p>{e(line)}</p>'
        f'<p><button type="button" class="btn secondary" data-open-call>{e(call)}</button></p>'
        f'</div>'
    )


def book_office_options() -> str:
    return "".join(
        f'<option value="{html.escape(value, quote=True)}">{e(label)}</option>'
        for value, label in intake_forms.OFFICES
    )


def book_office_field(ctx) -> str:
    """Office choice still submits with the chat form."""
    en = ctx.lang == "en"
    office = "Office" if en else "Oficina"
    choose = "Choose an office" if en else "Elija una oficina"
    return (
        f'<div class="book-office-first">'
        f'<label>{e(office)}'
        f'<select name="office" form="book-chat-form" required>'
        f'<option value="">{e(choose)}</option>{book_office_options()}'
        f'</select></label></div>'
    )


def book_office_lead(ctx) -> str:
    """Office picker, before the rest of the booking page. Openings follow office hours."""
    return (
        f'<section class="section book-office-lead"><div class="wrap">'
        f'<div class="book-office-block">{book_office_field(ctx)}</div>'
        f'</div></section>'
    )


def chat_office_picker(ctx) -> str:
    """Three equal office choices inside the appointment request chat."""
    en = ctx.lang == "en"
    label = "Choose the office" if en else "Elija la oficina"
    buttons = "".join(
        f'<button type="button" data-chat-office="{html.escape(value, quote=True)}" aria-pressed="false">{e(name)}</button>'
        for value, name in (("payson", "Payson"), ("spanish_fork", "Spanish Fork"), ("springville", "Springville"))
    )
    return (
        f'<div class="chat-office-pick" data-chat-office-pick>'
        f'<p class="chat-office-label">{e(label)}</p>'
        f'<div class="chat-office-options" role="group" aria-label="{e(label)}">{buttons}</div>'
        f'</div>'
    )


def chat_clear_button(ctx) -> str:
    label = "Clear" if ctx.lang == "en" else "Limpiar"
    return (
        f'<button type="button" class="chat-clear" data-chat-clear>{e(label)}</button>'
    )


def book_chat_form(ctx, show_sms_consent: bool = True) -> str:
    en = ctx.lang == "en"
    if en:
        first, last = "First name", "Last name"
        phone, hint = "Phone number", "(This is for confirmation purposes)"
        email = "Email"
        reach = "Phone or email"
        message = "Your message"
        send = "Send"
    else:
        first, last = "Nombre", "Apellido"
        phone, hint = "Teléfono", "(Esto es para fines de confirmación)"
        email = "Correo electrónico"
        reach = "Teléfono o correo"
        message = "Su mensaje"
        send = "Enviar"
    change = "Change" if en else "Cambiar"
    book_url = "/visit/chat/book/" if en else "/es/visita/chat/reservar/"
    picked = (
        f'<div class="slot-picked" data-slot-picked hidden>'
        f'<p class="slot-picked-line" data-slot-picked-line></p>'
        f'<input type="hidden" name="request_line" data-slot-request value="">'
        f'<a class="text-link" href="{ctx.a(book_url)}" data-slot-change>{e(change)}</a>'
        f'</div>'
    )
    return f'''<div class="chat-widget" data-chat-widget>
        {picked}
        {chat_offline(en)}
        <div class="ask-log book-log" data-book-log role="log" aria-live="polite" hidden></div>
        <form id="book-chat-form" data-book-chat data-chat-composer hidden>
        <input type="hidden" name="requested_start" value="">
        <input type="hidden" name="office" value="">
        <label>{e(first)}<input name="first_name" autocomplete="given-name" required></label>
        <label>{e(last)}<input name="last_name" autocomplete="family-name" required></label>
        <label>{e(phone)} <span class="field-hint">{e(hint)}</span><input name="phone" type="tel" autocomplete="tel"></label>
        <label>{e(email)} <span class="field-hint">({e(reach)})</span><input name="email" type="email" autocomplete="email"></label>
        {sms_consent_field(ctx) if show_sms_consent else '<input type="hidden" name="sms_consent" value="no" data-appointment-no-sms>'}
        <div class="chat-composer">
        <label class="chat-composer-field"><span class="sr">{e(message)}</span><textarea name="message" rows="1" enterkeyhint="send" placeholder="{e(message)}"></textarea></label>
        {chat_actions(en, send, "book-start-speech-note")}
        </div>
        <p class="book-status" data-book-status role="status"></p>
      </form>
        <form class="book-reply chat-composer" data-book-reply hidden>
        <label class="chat-composer-field"><span class="sr">{e("Your message" if en else "Su mensaje")}</span><textarea name="message" rows="1" required enterkeyhint="send" placeholder="{e("Your message" if en else "Su mensaje")}"></textarea></label>
        {chat_actions(en, "Send" if en else "Enviar", "book-speech-note")}
      </form></div>'''


def slots_box(ctx, office_id: str | None = None) -> str:
    en = ctx.lang == "en"
    if en:
        title = "Next new patient appointment"
        loading = "Searching for next appointments"
        empty = "Open times will appear here soon. Chat with our office and we'll find a time that works for you."
        none = "No open new-patient cleanings this week, call us"
        secure_btn = "Chat with our office to secure one of these appointments"
    else:
        title = "Próxima cita para paciente nuevo"
        loading = "Buscando las próximas citas"
        empty = "Pronto verá aquí los horarios disponibles. Chatee con nuestra oficina y le buscaremos un horario que le convenga."
        none = "No hay limpiezas para pacientes nuevos disponibles esta semana. Llámenos."
        secure_btn = "Chatea con nuestra oficina para asegurar una de estas citas"
    live = "Live" if en else "En vivo"
    updated = "Updated" if en else "Actualizado"
    sample = "Sample" if en else "Muestra"
    gap = "No openings this week" if en else "Sin horarios esta semana"
    eyebrow = "Next openings" if en else "Próximas citas"
    tap = "Tap a time to request it." if en else "Toque una hora para pedirla."
    return (
        f'<section class="slots-box" data-slots data-slots-gap="{html.escape(gap, quote=True)}" aria-labelledby="slots-title"'
        f'{f" data-opening-office=\"{e(office_id)}\"" if office_id else ""}>'
        f'<p class="eyebrow">{e(eyebrow)}</p>'
        f'<div class="slots-head">'
        f'<h2 class="slots-title" id="slots-title">{e(title)}</h2>'
        f'<p class="slots-live" data-slots-live hidden>'
        f'{live_pill(live)}'
        f'<span class="slots-sample" data-slots-sample hidden>{e(sample)}</span>'
        f'<span data-slots-updated>{e(updated)}</span>'
        f'</p></div>'
        f'<p class="slots-loading" data-slots-loading>'
        f'<span class="slots-search-spin" aria-hidden="true"></span>{e(loading)}</p>'
        f'<div class="slots-skel" data-slots-skel aria-hidden="true"><span></span><span></span></div>'
        f'<div class="slots-static" data-slots-static hidden></div>'
        f'<p class="slots-empty" data-slots-empty hidden>{e(empty)}</p>'
        f'<p class="slots-none" data-slots-none hidden>{e(none)}</p>'
        f'<p class="slots-tap">{e(tap)}</p>'
        f'<p class="slots-secure-cta"><button type="button" class="btn" data-secure-appointments>{e(secure_btn)}</button></p>'
        f'</section>'
    )


def render_office_chat_page(ctx):
    en = ctx.lang == "en"
    greeting = (
        "Hi! Thanks for reaching out to Cascade Family Dental. How can we help?"
        if en else
        "¡Hola! Gracias por comunicarse con Cascade Family Dental. ¿En qué le podemos ayudar?"
    )
    notice = "General questions only." if en else "Solo preguntas generales."
    first_l, last_l = ("First name", "Last name") if en else ("Nombre", "Apellido")
    message_l = "Your message" if en else "Su mensaje"
    send = "Send" if en else "Enviar"
    offline = (
        "Live chat is offline right now."
        if en else
        "El chat en vivo no está disponible en este momento."
    )
    return section(
        f'<div class="office-chat-page" data-office-chat-page data-emma-greeting="{html.escape(greeting, quote=True)}">'
        f'<h1>{e(ctx.page_title)}</h1>'
        f'<p class="chat-notice">{e(notice)}</p>'
        f'<div class="chat-offline" data-chat-offline role="status" hidden><p>{e(offline)}</p>'
        f'<p><button type="button" class="btn secondary" data-open-call>{"Call the office" if en else "Llamar a la oficina"}</button></p></div>'
        f'<div class="account-log" data-office-log role="log" aria-live="polite"></div>'
        f'<form id="office-chat-form" data-office-chat>'
        f'<div class="ask-names">'
        f'<label>{e(first_l)}<input name="first_name" autocomplete="given-name" required></label>'
        f'<label>{e(last_l)}<input name="last_name" autocomplete="family-name" required></label>'
        f'</div>'
        f'<div class="chat-composer">'
        f'<label class="account-message chat-composer-field"><span class="sr">{e(message_l)}</span>'
        f'<textarea name="message" rows="1" required enterkeyhint="send" placeholder="{e(message_l)}"></textarea></label>'
        f'{chat_actions(en, send, "office-speech-note")}'
        f'</div></form></div>'
    )


def render_emma_book(ctx):
    en = ctx.lang == "en"
    title = "Request a new patient appointment" if en else "Solicitar una cita de paciente nuevo"
    line = (
        "Chat with us here to get one of these appointments."
        if en else
        "Chatee con nosotros aquí para obtener una de estas citas."
    )
    eyebrow = "NEW PATIENT" if en else "PACIENTE NUEVO"
    request = (
        f'<article class="request-compact">'
        f'<p class="eyebrow">{e(eyebrow)}</p>'
        f'<h1>{e(title)}</h1>'
        f'<p class="request-line">{e(line)}</p>'
        f'<p class="carried-office" data-request-office></p>'
        f'{chat_office_picker(ctx)}'
        f'{chat_clear_button(ctx)}'
        f'{book_chat_form(ctx, show_sms_consent=False)}'
        f'</article>'
    )
    # Hours stay full width. Openings come next (right column on a wide screen).
    body = (
        f'<div class="book-stack">{hours_glance(ctx)}{slots_box(ctx)}{request}</div>'
    )
    return section(emma_landing(ctx, "NEW PATIENT", "request appointment", "", body, show_heading=False))


def render_emma_change(ctx):
    en = ctx.lang == "en"
    intro = (
        "Tell us what to change."
        if en else
        "Díganos qué hay que cambiar."
    )
    note = (
        "We verify your identity by code to your phone or your email before we modify an appointment."
        if en else
        "Verificamos su identidad mediante un código enviado a su teléfono o correo electrónico antes de modificar una cita."
    )
    title = "Modify an appointment" if en else "Modificar una cita"
    stay = (
        "Sending this request does not change the appointment by itself."
        if en else
        "Enviar esta solicitud no cambia la cita por sí sola."
    )
    first, last = ("First name", "Last name") if en else ("Nombre", "Apellido")
    phone = "Phone number" if en else "Teléfono"
    email = "Email" if en else "Correo electrónico"
    detail = "What should we change?" if en else "¿Qué debemos cambiar?"
    send = "Send" if en else "Enviar"
    request = (
        f'<article class="request-compact">'
        f'<p class="eyebrow">{"EXISTING PATIENT" if en else "PACIENTE ACTUAL"}</p>'
        f'<h1>{e(title)}</h1>'
        f'<p class="request-line">{e(intro)}</p>'
        f'<p class="request-line">{e(note)}</p>'
        f'<p class="request-line">{e(stay)}</p>'
        f'<p class="carried-office" data-request-office></p>'
        f'{chat_office_picker(ctx)}'
        f'{chat_clear_button(ctx)}'
        f'<div class="chat-widget" data-chat-widget>'
        f'{chat_offline(en)}'
        f'<div class="ask-log book-log" data-book-log role="log" aria-live="polite" hidden></div>'
        f'<form id="book-chat-form" data-book-chat data-change-chat data-chat-composer hidden>'
        f'<input type="hidden" name="office" value="">'
        f'<label>{e(first)}<input name="first_name" autocomplete="given-name" required></label>'
        f'<label>{e(last)}<input name="last_name" autocomplete="family-name" required></label>'
        f'<label>{e(phone)}<input name="phone" type="tel" autocomplete="tel" required></label>'
        f'<label>{e(email)}<input name="email" type="email" autocomplete="email" required></label>'
        f'{sms_consent_field(ctx)}'
        f'<div class="chat-composer">'
        f'<label class="chat-composer-field change-detail"><span class="sr">{e(detail)}</span><textarea name="message" rows="1" required enterkeyhint="send" placeholder="{e(detail)}"></textarea></label>'
        f'{chat_actions(en, send, "change-speech-note")}'
        f'</div>'
        f'<p class="book-status" data-book-status role="status"></p>'
        f'</form>'
        f'<form class="book-reply chat-composer" data-book-reply hidden>'
        f'<label class="chat-composer-field"><span class="sr">{e("Your message" if en else "Su mensaje")}</span><textarea name="message" rows="1" required enterkeyhint="send" placeholder="{e("Your message" if en else "Su mensaje")}"></textarea></label>'
        f'{chat_actions(en, "Send" if en else "Enviar", "book-speech-note")}'
        f'</form></div></article>'
    )
    return section(emma_landing(
        ctx, "EXISTING PATIENT", "change", "",
        f'<div class="book-stack book-stack-hours">{hours_glance(ctx)}{request}</div>',
        show_heading=False,
    ))


def render_emma_membership(ctx):
    en = ctx.lang == "en"
    intro = (
        "The membership plan is for patients who do not have dental insurance and who come for regular cleanings. This is the membership form we already use. Call the office for the current terms."
        if en else
        "El plan de membresía es para pacientes sin seguro dental que vienen a limpiezas regulares. Este es el formulario de membresía que ya usamos. Llame a la oficina para conocer las condiciones vigentes."
    )
    return emma_landing(ctx, "NEW PATIENT", "membership plan", intro, intake_forms.render_membership(ctx))


def emma_chat(ctx, with_message=False) -> str:
    en = ctx.lang == "en"
    name = "Name" if en else "Nombre"
    send = "Send" if en else "Enviar"
    title = "Chat with our office" if en else "Chatea con nuestra oficina"
    who = "Office" if en else "Oficina"
    greet = (
        "Hi! Thanks for reaching out to Cascade Family Dental. How can we help?"
        if en else
        "¡Hola! Gracias por comunicarse con Cascade Family Dental. ¿En qué le podemos ayudar?"
    )
    question = ""
    actions = f'<button class="btn" type="submit">{e(send)}</button>'
    if with_message:
        label = "Your question" if en else "Su pregunta"
        question = f'<label>{e(label)}<textarea name="message" required enterkeyhint="send"></textarea></label>'
        actions = chat_actions(en, send, "emma-speech-note")
    return (
        f'<div class="emma-chat" data-emma-chat hidden>'
        f'<h2>{e(title)}</h2>'
        f'<div class="task-log" data-emma-log role="log" aria-live="polite">'
        f'<p class="ask-bubble emma"><span class="emma-name">{e(who)}</span>{e(greet)}</p>'
        f'</div>'
        f'<form data-emma-send class="chat-composer">'
        f'<label>{e(name)}<input name="name" autocomplete="name" required></label>'
        f'{question}'
        f'{actions}'
        f'</form>'
        f'</div>'
    )


def emma_call(ctx) -> str:
    talk = "Prefer to talk? Call" if ctx.lang == "en" else "¿Prefiere hablar? Llamar"
    return f'<p><button type="button" class="text-link" data-open-call>{e(talk)}</button></p>'


def emma_launch(ctx, patient_type: str, context: str) -> str:
    label = "Chat with our office" if ctx.lang == "en" else "Chatea con nuestra oficina"
    return (
        f'<p class="emma-launch"><button type="button" class="btn" hidden data-open-emma '
        f'data-patient-type="{e(patient_type)}" data-context="{e(context)}">{e(label)}</button></p>'
    )


def emma_pick(ctx, context: str) -> str:
    en = ctx.lang == "en"
    new_l = "NEW PATIENT" if en else "PACIENTE NUEVO"
    old_l = "EXISTING PATIENT" if en else "PACIENTE ACTUAL"
    group = "Are you a new patient or an existing patient?" if en else "¿Es paciente nuevo o paciente actual?"
    return (
        f'<div class="emma-pick" role="group" aria-label="{e(group)}">'
        f'<button type="button" class="btn" data-open-emma data-emma-pick aria-pressed="false" '
        f'data-patient-type="NEW PATIENT" data-context="{e(context)}">{e(new_l)}</button>'
        f'<button type="button" class="btn" data-open-emma data-emma-pick aria-pressed="false" '
        f'data-patient-type="EXISTING PATIENT" data-context="{e(context)}">{e(old_l)}</button>'
        f'</div>'
    )


def emma_landing(ctx, patient_type: str, context: str, intro: str, body: str, note: str = "", lead: str = "", message: bool = False, before: str = "", show_heading: bool = True, form_first: bool = False) -> str:
    en = ctx.lang == "en"
    visible = ""
    if patient_type == "NEW PATIENT":
        visible = "NEW PATIENT" if en else "PACIENTE NUEVO"
    elif patient_type == "EXISTING PATIENT":
        visible = "EXISTING PATIENT" if en else "PACIENTE ACTUAL"
    eyebrow = f'<p class="eyebrow">{e(visible)}</p>' if visible and show_heading else ""
    note_html = p(note) if note else ""
    title_html = f'<h1>{e(ctx.page_title)}</h1>' if show_heading else ""
    prose = f'<div class="prose">{p(intro)}{note_html}</div>' if (intro or note) else ""
    type_attr = f' data-patient-type="{e(patient_type)}"' if patient_type else ""
    launch = emma_launch(ctx, patient_type, context) if patient_type else ""
    chat = f'{launch}{emma_chat(ctx, message)}'
    middle = f'{body}{chat}' if form_first else f'{chat}{body}'
    return (
        f'<div class="emma-page" data-emma{type_attr} data-context="{e(context)}">'
        f'{before}'
        f'{eyebrow}{title_html}'
        f'{lead}'
        f'{prose}'
        f'{middle}{emma_call(ctx)}'
        f'</div>'
    )


def render_forms_hub(ctx):
    en = ctx.lang == "en"
    intro = (
        "Fill this out before your first visit."
        if en else
        "Llene esto antes de su primera visita."
    )
    open_l = "Open this form" if en else "Abrir este formulario"
    if en:
        cards = [
            ("/visit/forms/new-patient/", "New patient form", "Referral, your information, insurance, office policies, and a health history."),
            ("/visit/forms/membership/", "Membership plan", "For a household without dental insurance."),
        ]
    else:
        cards = [
            ("/es/visita/formularios/paciente-nuevo/", "Formulario de paciente nuevo", "Remisión, sus datos, el seguro, las políticas y la historia de salud."),
            ("/es/visita/formularios/membresia/", "Plan de membresía", "Para una familia sin seguro dental."),
        ]
    items = []
    for url, title, text in cards:
        items.append(
            f'<a class="form-sheet" href="{ctx.a(url)}">'
            f'<p class="eyebrow">Cascade Family Dental</p>'
            f'<h2>{e(title)}</h2><p>{e(text)}</p>'
            f'<span class="form-sheet-open">{e(open_l)}</span></a>'
        )
    body = f'<div class="form-sheet-list">{"".join(items)}</div>'
    return section(emma_landing(ctx, "NEW PATIENT", "new patient forms", intro, body, form_first=True))


def render_ask(ctx):
    en = ctx.lang == "en"
    if en:
        intro = "Ask about an appointment, a form, your insurance or a bill, your care, or one of our offices."
        note = "Choose new or existing first. If you already come here, we verify your identity before we look at an account."
        first_l, last_l = "First name", "Last name"
        phone_l, email_l = "Phone", "Email"
        office_l, choose_l = "Office", "Choose an office"
        message_l, send_l = "Your question", "Chat with our office"
        choose_type = "Choose new or existing first"
        phones_h = "Call the office"
        phones_p = "Live chat is offline right now."
        subject = "Ask a question"
    else:
        intro = "Pregunte por una cita, un formulario, su seguro o una factura, su cuidado, o una de nuestras oficinas."
        note = "Elija primero paciente nuevo o actual. Si ya viene aquí, verificamos su identidad antes de ver una cuenta."
        first_l, last_l = "Nombre", "Apellido"
        phone_l, email_l = "Teléfono", "Correo electrónico"
        office_l, choose_l = "Oficina", "Elija una oficina"
        message_l, send_l = "Su pregunta", "Chatea con nuestra oficina"
        choose_type = "Elija primero paciente nuevo o actual"
        phones_h = "Llame a la oficina"
        phones_p = "El chat en vivo no está disponible en este momento."
        subject = "Hacer una pregunta"
    done = "/message/done/" if en else "/es/mensaje/listo/"
    options = "".join(
        f'<option value="{html.escape(value, quote=True)}">{e(label)}</option>'
        for value, label in intake_forms.OFFICES
    )
    phones = "".join(
        f'<a class="btn secondary" data-office-id="{office_form_id(office)}" href="tel:{office["tel"]}">{e(office["name"])} · {e(office["phone"])}</a>'
        for office in OFFICES
    )
    form = f'''<form id="ask-office-form" class="ask-office-form" method="POST" action="https://formsubmit.co/{intake_forms.EMAIL}" data-subject-base="{e(subject)}" data-emma-office-form>
        <input type="hidden" name="_subject" value="{e(subject)}">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="true">
        <input type="hidden" name="_next" value="{intake_forms.ORIGIN}{done}">
        <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
        <input type="hidden" name="form_type" value="ask">
        <input type="hidden" name="form_version" value="1">
        <input type="hidden" name="language" value="{ctx.lang}">
        <input type="hidden" name="patient_type" value="" data-emma-type-field>
        <div class="message-grid">
          <label>{e(first_l)}<input name="first_name" autocomplete="given-name"></label>
          <label>{e(last_l)}<input name="last_name" autocomplete="family-name"></label>
          <label>{e(phone_l)}<input name="phone" type="tel" autocomplete="tel"></label>
          <label>{e(email_l)}<input name="email" type="email" autocomplete="email"></label>
        </div>
        {sms_consent_field(ctx)}
        <label>{e(office_l)}<select name="office"><option value="">{e(choose_l)}</option>{options}</select></label>
        <label>{e(message_l)}<textarea name="message"></textarea></label>
        <div class="ask-send-row">
          <button class="btn" type="submit">{e(send_l)}</button>
        </div>
      </form>'''
    status_on = "Online" if en else "En línea"
    status_off = "Offline" if en else "Fuera de línea"
    status_wait = "Checking" if en else "Comprobando"
    phones_block = (
        f'<div class="ask-phones" data-ask-phones>'
        f'<p class="hours-chip status-live" role="status" data-chat-status '
        f'data-online="{e(status_on)}" data-offline="{e(status_off)}">'
        f'<span class="status-dot" aria-hidden="true"></span>'
        f'<span class="status-word">{e(status_wait)}</span></p>'
        f'<div data-chat-offline hidden>'
        f'{chat_notice(en)}'
        f'<h2>{e(phones_h)}</h2>{p(phones_p)}'
        f'<div class="ctas">{phones}</div></div></div>'
    )
    type_prompt = f'<p class="ask-type-prompt" data-ask-type-prompt hidden role="alert">{e(choose_type)}</p>'
    reserve = (
        f'<article class="request-compact ask-reserve">'
        f'<p class="eyebrow">{"APPOINTMENT" if en else "CITA"}</p>'
        f'<h2>{e("Request an appointment" if en else "Pedir una cita")}</h2>'
        f'<p class="carried-office" data-request-office></p>'
        f'{book_chat_form(ctx)}'
        f'</article>'
    )
    landing = emma_landing(ctx, "", "ask us", intro, form + phones_block + reserve, note, emma_pick(ctx, "ask us") + type_prompt, True)
    return section(f'<div class="ask-stack">{landing}{hours_glance(ctx)}{slots_box(ctx)}</div>')


def render_commitment_es(ctx):
    paras = [
        "Las políticas de privacidad, consentimiento y pago están escritas dentro del formulario de registro en español. Léalas en esa página antes de firmar.",
        "La versión en inglés es una página aparte y el texto no es idéntico en cada detalle. Si algo no le queda claro, llámenos y lo leemos juntos.",
        "El formulario de registro se envía en línea a la oficina.",
    ]
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras)}'
        f'<p><a href="{ctx.a("/es/visita/formularios/paciente-nuevo/")}">Ir al registro en español</a></p>'
        f'<p><a href="{ctx.a("/visit/forms/new-patient/commitment/")}">English commitment form</a></p>'
        f'<p class="coming" style="color:#241f1a;background:#fff8e8">{e(ctx.t("coming_form"))}</p></div>'
    )


def render_membership_es(ctx):
    paras = [
        "El plan de membresía es para familias sin seguro dental que vienen a sus limpiezas. Llame a la oficina para conocer las condiciones vigentes.",
        "El formulario se envía a la oficina.",
    ]
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras)}'
        f'<p><a href="{ctx.a("/es/visita/formularios/membresia/")}">Abrir el formulario</a></p></div>'
    )


def render_membership_done(ctx):
    text = "Your form was emailed to the office." if ctx.lang == "en" else "Su formulario se envió por correo a la oficina."
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(text)}{ctx.calls()}</div>')


DOXY_URL = "https://cascade.doxy.me/cascade"
DOXY_HELPER = {
    "en": "Have questions? Visit with us online during regular business hours",
    "es": "¿Tiene preguntas? Visítenos en línea durante el horario de atención.",
}


def doxy_visit(ctx) -> str:
    en = ctx.lang == "en"
    label = "Cascade Teledental"
    helper = DOXY_HELPER["en" if en else "es"]
    same = "Open Cascade Teledental" if en else "Abrir Cascade Teledental"
    return (
        f'<iframe class="doxy-frame" title="{e(label)}" src="{DOXY_URL}" allow="camera; microphone; fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe>'
        f'<div class="prose telemed-copy"><p><a href="{DOXY_URL}">{e(same)}</a></p>'
        f'<p>{e(helper)}</p></div>'
    )


def render_video(ctx):
    if ctx.lang == "en":
        paras = [
            "Cascade Teledental is for dental emergencies that can't wait for an in-person appointment, such as sudden pain, swelling, a broken tooth, or a problem after treatment. It isn't for routine checkups or general questions; for those, book a visit.",
            "Call during regular office hours. It is not the right place for trouble breathing, uncontrolled bleeding, or a major injury. Those belong in the ER.",
        ]
    else:
        paras = [
            "Cascade Teledental es para emergencias dentales que no pueden esperar a una cita en persona, como dolor repentino, hinchazón, un diente roto o un problema después de un tratamiento. No es para chequeos de rutina ni preguntas generales; para eso, reserve una visita.",
            "Llame durante el horario regular de la oficina. No es el lugar correcto si hay dificultad para respirar, sangrado que no se controla o una lesión grave. Eso corresponde a urgencias.",
        ]
    return section(
        f'<div class="prose telemed-copy"><div class="telemed-head"><h1>{e(ctx.page_title)}</h1>'
        f'{teledental_status(ctx.lang)}</div>{"".join(p(x) for x in paras)}</div>'
        f'{doxy_visit(ctx)}'
        f'<div class="prose telemed-copy">{ctx.calls()}{ctx.hours()}</div>'
    )


def _difference_column(title, items, lead=""):
    lead_html = f"<p>{e(lead)}</p>" if lead else ""
    lis = "".join(f"<li>{e(item)}</li>" for item in items)
    return (
        f'<article class="card difference-col"><h2>{e(title)}</h2>'
        f'{lead_html}<ul>{lis}</ul></article>'
    )


def render_comfort(ctx):
    en = ctx.lang == "en"
    if en:
        intro = "A long appointment can still feel quiet. Comfort, value, and excellence are how a visit here is different."
        comfort_title, value_title, excellence_title = "Comfort", "Value", "Excellence"
        comfort = [
            "A quiet waiting room with a waterfall.",
            "A soundproof kids’ room with a tree house, books, games, and toys.",
            "Gentle massage built into the patient chairs.",
            "A movie with wireless headphones during treatment.",
            "A warm towel at the end of the appointment.",
            "Family details, including a changing table.",
            "Short “happy visits” for children about 2 to 4, so the chair is familiar before any treatment.",
            "Evening hours Tuesday through Thursday.",
        ]
        value = [
            "Guaranteed on-time appointments.",
            "We offer affordable treatment options.",
            "Convenient hours, including early mornings and evenings.",
            "Convenient location next to Walmart, Starbucks, and other retail outlets.",
            "We take most insurance and bill it for you.",
            "Plans of 4 and 12 months. Some are at 0% interest on approved credit.",
            "Credit cards, cash, checks, and other ways to pay.",
        ]
        excellence_lead = "Our staff is investing significantly in continuing education."
        excellence = [
            "Full exam for every patient.",
            "Digital x-rays at 1/10 the exposure.",
            "DIAGNOdent laser cavity detection.",
            "VELscope oral cancer screening.",
            "3D treatment animations.",
            "Intraoral camera.",
            "Head-and-neck exams.",
            "3D cone-beam x-rays.",
        ]
    else:
        intro = "Una cita larga puede sentirse en calma. La comodidad, el valor y la excelencia son lo que hace distinta una visita aquí."
        comfort_title, value_title, excellence_title = "Comodidad", "Valor", "Excelencia"
        comfort = [
            "Una sala de espera tranquila con una fuente.",
            "Un cuarto de niños insonorizado, con casa del árbol, libros, juegos y juguetes.",
            "Masaje suave en los sillones.",
            "Una película con audífonos inalámbricos durante el tratamiento.",
            "Una toalla tibia al final de la cita.",
            "Detalles para la familia, incluso un cambiador.",
            "“Visitas felices” cortas para niños de unos 2 a 4 años, para que el sillón sea familiar antes de cualquier tratamiento.",
            "Horario de tarde de martes a jueves.",
        ]
        value = [
            "Citas puntuales garantizadas.",
            "Ofrecemos opciones de tratamiento asequibles.",
            "Horario conveniente, con mañanas tempranas y tardes.",
            "Ubicación conveniente, junto a Walmart, Starbucks y otras tiendas.",
            "Aceptamos la mayoría de los seguros y los facturamos por usted.",
            "Planes de 4 y de 12 meses. Algunos son al 0% de interés con crédito aprobado.",
            "Tarjetas de crédito, efectivo, cheques y otras formas de pago.",
        ]
        excellence_lead = "Nuestro equipo está invirtiendo de manera significativa en educación continua."
        excellence = [
            "Examen completo para cada paciente.",
            "Radiografías digitales a 1/10 de la exposición.",
            "Detección de caries con láser DIAGNOdent.",
            "Detección de cáncer oral con VELscope.",
            "Animaciones 3D del tratamiento.",
            "Cámara intraoral.",
            "Exámenes de cabeza y cuello.",
            "Radiografías 3D de haz cónico.",
        ]
    columns = "".join((
        _difference_column(comfort_title, comfort),
        _difference_column(value_title, value),
        _difference_column(excellence_title, excellence, excellence_lead),
    ))
    sedation = "/visit/sedation/" if en else "/es/visita/sedacion/"
    sedation_l = "If you are nervous" if en else "Si está nervioso"
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(intro)}</div>'
        f'<div class="difference-grid">{columns}</div>'
        f'<div class="prose"><p><a href="{ctx.a(sedation)}">{e(sedation_l)}</a></p></div>'
    )


def render_promise(ctx):
    en = ctx.lang == "en"
    promise_h = "Our promise" if en else "Nuestra promesa"
    promise_intro = (
        "These are the promises we make to every family."
        if en else
        "Estas son las promesas que hacemos a cada familia."
    )
    cards = promise_cards(PROMISES["en" if en else "es"])
    return section(
        f'<div class="prose"><h1>{e(promise_h)}</h1>{p(promise_intro)}</div>'
        f'<div class="promise-grid">{cards}</div>'
    )


def render_sedation(ctx):
    if ctx.lang == "en":
        paras = [
            "Many people are nervous in the dental chair. Tell us. We can often use nitrous oxide, sometimes called laughing gas, including for children who need help settling.",
            "For some oral surgery, stronger sedation may be part of the plan. You will see a consent form and have time to ask questions before the day.",
            "Call us and we will walk through how to prepare. Do not follow instructions from an old printout if we have given you a newer one.",
        ]
    else:
        paras = [
            "Muchas personas se ponen nerviosas en el sillón. Díganoslo. A menudo podemos usar óxido nitroso, a veces llamado gas de la risa, también con niños que necesitan ayuda para calmarse.",
            "En algunas cirugías orales, una sedación más profunda puede ser parte del plan. Verá un consentimiento y tendrá tiempo para preguntar antes del día.",
            "Llámenos y repasamos cómo prepararse. No siga instrucciones de una hoja vieja si le dimos una más nueva.",
        ]
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras)}'
        f'{ctx.calls()}</div>'
    )


def _sort_key(label: str) -> str:
    normalized = unicodedata.normalize("NFD", label)
    return "".join(ch for ch in normalized if unicodedata.category(ch) != "Mn").casefold()


CARE_LIST = [
    {"en": "Adult 6-month braces", "es": "Frenos para adultos de 6 meses", "en_url": "/care/adult-braces/", "es_url": "/es/cuidado/frenos-adultos/"},
    {"en": "Aligner braces", "es": "Frenos con alineadores", "en_url": "/care/orthodontics/aligners/", "es_url": "/es/cuidado/ortodoncia/alineadores/"},
    {"en": "Bonding", "es": "Adhesión dental", "en_url": "/care/cosmetic/bonding/", "es_url": "/es/cuidado/estetica/adhesion/"},
    {"en": "Botox and fillers", "es": "Bótox y rellenos", "en_url": "/care/cosmetic/botox/", "es_url": "/es/cuidado/estetica/botox/"},
    {"en": "Cleanings", "es": "Limpiezas", "en_url": "/care/prevention-kids/cleanings/", "es_url": "/es/cuidado/prevencion-y-ninos/limpiezas/"},
    {"en": "Cosmetic dentistry", "es": "Odontología cosmética", "en_url": "/cosmetic/", "es_url": "/es/cosmetic/"},
    {"en": "Dental implants", "es": "Implantes dentales", "en_url": "/care/missing-teeth/implants/", "es_url": "/es/cuidado/dientes-ausentes/implantes/"},
    {"en": "Laser treatments", "es": "Tratamientos con láser", "en_url": "/care/laser/", "es_url": "/es/cuidado/laser/"},
    {"en": "Migraine and TMJ treatment", "es": "Tratamiento de migrañas y de la ATM", "en_url": "/care/migraine-tmj/", "es_url": "/es/cuidado/migranas-y-atm/"},
    {"en": "Modern dentures", "es": "Dentaduras modernas", "en_url": "/care/missing-teeth/dentures/", "es_url": "/es/cuidado/dientes-ausentes/dentaduras/"},
    {"en": "Pediatric dentistry", "es": "Odontología pediátrica", "en_url": "/care/prevention-kids/children/", "es_url": "/es/cuidado/prevencion-y-ninos/ninos/"},
    {"en": "Restorative procedures", "es": "Procedimientos restaurativos", "en_url": "/care/restorative-procedures/", "es_url": "/es/cuidado/procedimientos-restaurativos/"},
    {"en": "Root canals", "es": "Tratamientos de conducto", "en_url": "/care/restorative/root-canals/", "es_url": "/es/cuidado/restauracion/endodoncia/"},
    {"en": "Sleep apnea and sleep study", "es": "Apnea del sueño y estudio del sueño", "en_url": "/care/sleep-apnea/", "es_url": "/es/cuidado/apnea-del-sueno/"},
    {"en": "Cascade Teledental", "es": "Cascade Teledental", "en_url": "/visit/video-visits/", "es_url": "/es/visita/consulta-por-video/"},
    {"en": "Veneers", "es": "Carillas", "en_url": "/care/cosmetic/veneers/", "es_url": "/es/cuidado/estetica/carillas/"},
    {"en": "Whitening", "es": "Blanqueamiento", "en_url": "/care/cosmetic/whitening/", "es_url": "/es/cuidado/estetica/blanqueamiento/"},
    {"en": "Wisdom teeth removal", "es": "Extracción de muelas del juicio", "en_url": "/care/missing-teeth/wisdom-teeth/", "es_url": "/es/cuidado/dientes-ausentes/muelas-del-juicio/"},
]


def render_short(paragraphs):
    def _render(ctx):
        lang = 0 if ctx.lang == "en" else 1
        return section(
            f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paragraphs[lang])}'
            f'{book(ctx)}</div>'
        )
    return _render


def render_care_hub(ctx):
    if ctx.lang == "en":
        intro = "Cleanings, exams, fillings, crowns, implants, braces, and whitening at the Utah County offices."
        label = "Care"
        here = "/care/"
    else:
        intro = "Limpiezas, exámenes, empastes, coronas, implantes, frenos y blanqueamiento en las oficinas del condado de Utah."
        label = "Cuidado"
        here = "/es/cuidado/"
    sheet = nav_sheet(ctx, nav_by_label("Care")["children"], here, label)
    return section(
        f'<h1>{e(ctx.page_title)}</h1><div class="prose">{p(intro)}</div>'
        f'{sheet}{ctx.figure("pendants", "(max-width: 800px) 100vw, 440px")}'
    )


def render_group(group, kind):
    def _render(ctx):
        lang = 0 if ctx.lang == "en" else 1
        base = "/care/" if kind == "care" else "/learn/"
        es_base = "/es/cuidado/" if kind == "care" else "/es/aprender/"
        cards = []
        for topic in group["topics"]:
            url = f'{base}{group["slug"]}/{topic["slug"]}/' if ctx.lang == "en" else f'{es_base}{group["es"]}/{topic["es"]}/'
            cards.append(f'<a class="card" href="{ctx.a(url)}"><h2>{e(topic["title"][lang])}</h2><p>{e(topic["card"][lang])}</p></a>')
        list_class = "postop-list" if kind == "learn" and group["slug"] == "prevention-kids" else "grid cards"
        return section(f'<h1>{e(group["title"][lang])}</h1><div class="prose">{p(group["intro"][lang])}</div><div class="{list_class}">{"".join(cards)}</div>{book(ctx)}')
    return _render


def kids_corner_block(ctx) -> str:
    en = ctx.lang == "en"
    games_h = "Games" if en else "Juegos"
    watch_h = "Watch together" if en else "Ver juntos"
    note = (
        "These games and videos are from other sites; we're not affiliated."
        if en else
        "Estos juegos y videos son de otros sitios; no estamos afiliados."
    )
    open_l = "Open the game" if en else "Abrir el juego"
    play_l = "Play" if en else "Reproducir"

    def card(title, desc, ages, source, body):
        return (
            f'<article class="play-card"><h3>{e(title)}</h3><p>{e(desc)}</p>'
            f'<p class="play-meta"><span>{e(ages)}</span><span>{e(source)}</span></p>{body}</article>'
        )

    tiger_en = "https://pbskids.org/games/play/at-the-dentist/836628"
    tiger_es = "https://pbskids.org/games/play/en-el-dentista/2722054"
    tiger_links = (
        f'<p class="play-links"><a href="{tiger_en}">{e("English")}</a>'
        f'<a href="{tiger_es}">{e("Español")}</a></p>'
    )
    games = [
        card(
            "Daniel Tiger: At the Dentist",
            "A short game about a dental visit." if en else "Un juego corto sobre una visita al dentista.",
            "Ages 2–5" if en else "Edades 2–5",
            "PBS KIDS",
            tiger_links,
        ),
        card(
            "Brush Those Teeth",
            "A brushing activity from Sesame Street." if en else "Una actividad de cepillado de Sesame Street.",
            "Ages 2–5" if en else "Edades 2–5",
            "Sesame Workshop",
            f'<p class="play-links"><a href="https://sesameworkshop.org/resources/brush-those-teeth/">{e(open_l)}</a></p>',
        ),
        card(
            "Tooth Lab",
            "A math game about teeth." if en else "Un juego de matemáticas sobre los dientes.",
            "Ages 5–8" if en else "Edades 5–8",
            "KidsDoMath",
            (
                f'<iframe class="tooth-lab" title="{e("Tooth Lab")}" loading="lazy" '
                f'src="{e("https://kidsdomath.com/games/teeth/?play" if en else "https://kidsdomath.com/es/games/teeth")}"></iframe>'
                f'<p class="play-links"><a href="https://kidsdomath.com/games/teeth/?play">{e("English")}</a>'
                f'<a href="https://kidsdomath.com/es/games/teeth">{e("Español")}</a></p>'
            ),
        ),
        card(
            "Shine Time: Stop That Sugar!",
            "A game about sugar and teeth." if en else "Un juego sobre el azúcar y los dientes.",
            "Ages 5–11" if en else "Edades 5–11",
            "Health for Kids, NHS",
            f'<p class="play-links"><a href="https://www.healthforkids.co.uk/game/shine-time/">{e(open_l)}</a></p>',
        ),
    ]
    short = "A short video to watch before a visit." if en else "Un video corto para ver antes de una visita."
    longer = "A longer visit video to watch together." if en else "Un video más largo de la visita, para ver juntos."
    videos = [
        ("Z3BJHrAL6Fo", "Peppa Pig at the Dentist | Minisodes", "Ages 2–5" if en else "Edades 2–5", "Peppa Pig", short),
        ("fx6tO5-bDsg", "Daniel Tiger: Daniel Visits the Dentist (ASL)", "Ages 2–5" if en else "Edades 2–5", "Daniel Tiger", short),
        ("vl4GMsa_9xM", "Peppa Pig Visits the Dentist", "Ages 2–5" if en else "Edades 2–5", "Peppa Pig", longer),
        ("w_ZB0yu1O6A", "Robo Bingo Learns How to Brush Her Teeth", "Ages 2–5" if en else "Edades 2–5", "Bluey",
         "Bingo learns how to brush." if en else "Bingo aprende a cepillarse."),
        ("XWaUXEPec54", "Honey Brushing Teeth", "Ages 2–5" if en else "Edades 2–5", "Disney",
         "A Bluey minisode about brushing teeth." if en else "Un miniepisodio de Bluey sobre el cepillado."),
    ]
    video_cards = []
    for vid, title, ages, source, desc in videos:
        body = (
            f'<button type="button" class="yt-facade" data-yt="{e(vid)}" aria-label="{e(play_l + ": " + title)}">'
            f'<img alt="" src="https://i.ytimg.com/vi/{e(vid)}/hqdefault.jpg" width="480" height="360" loading="lazy">'
            f'<span aria-hidden="true">{e(play_l)}</span></button>'
        )
        video_cards.append(card(title, desc, ages, source, body))
    return (
        f'<div class="play-stack"><h2>{e(games_h)}</h2><div class="play-list">{"".join(games)}</div>'
        f'<h2>{e(watch_h)}</h2><div class="play-list">{"".join(video_cards)}</div>'
        f'<p class="fine">{e(note)}</p></div>'
    )


# After photos already filed with that service. No stock or generated images.
CARE_HERO_PHOTOS = {
    "veneers": ("veneer0b.jpg", "Veneers, after", "Carillas, después"),
    "whitening": ("whiten1b.jpg", "Whitening, after", "Blanqueamiento, después"),
    "bonding": ("bondingb.jpg", "Bonding, after", "Adhesión dental, después"),
    "white-spots": ("whitespotb.jpg", "White spots, after", "Manchas blancas, después"),
    "fillings": ("whitefilling1b.jpg", "Tooth-colored filling, after", "Empaste del color del diente, después"),
    "chipped-teeth": ("veneer1b.jpg", "A chipped tooth repaired, after", "Un diente astillado reparado, después"),
    "implants": ("implant1b.jpg", "Dental implant, after", "Implante dental, después"),
    "aligners": ("invisalign3b.jpg", "Aligner braces, after", "Frenos con alineadores, después"),
}


def render_topic(group, topic, kind):
    def _render(ctx):
        lang = 0 if ctx.lang == "en" else 1
        paras = "".join(p(x) for x in topic["paras"][lang])
        if kind == "care" and topic.get("learn"):
            url = topic["learn"][0] if ctx.lang == "en" else topic["learn"][1]
            label = "Read the longer note" if ctx.lang == "en" else "Leer la nota más larga"
            extra = f'<p><a href="{ctx.a(url)}">{e(label)}</a></p>'
        elif kind == "learn" and topic.get("care"):
            url = topic["care"][0] if ctx.lang == "en" else topic["care"][1]
            label = "See this under Care" if ctx.lang == "en" else "Ver esto en Cuidado"
            extra = f'<p><a href="{ctx.a(url)}">{e(label)}</a></p>'
        else:
            extra = ""
        if kind == "learn" and topic.get("pdfs"):
            pdf_links = ""
            for href, label_en, label_es in topic["pdfs"]:
                label = label_en if ctx.lang == "en" else label_es
                pdf_links += f'<p><a href="{ctx.a(href)}">{e(label)}</a></p>'
            extra = pdf_links + extra
        if topic["slug"] == "kids-corner" and kind == "learn":
            extra += kids_corner_block(ctx)
        lede = topic["card"][lang]
        related = ""
        if kind == "care":
            others = [t for t in group["topics"] if t["slug"] != topic["slug"]][:3]
            base = "/care/" if kind == "care" else "/learn/"
            es_base = "/es/cuidado/" if kind == "care" else "/es/aprender/"
            links = []
            for other in others:
                url = f'{base}{group["slug"]}/{other["slug"]}/' if ctx.lang == "en" else f'{es_base}{group["es"]}/{other["es"]}/'
                links.append(f'<a href="{ctx.a(url)}">{e(other["title"][lang])}</a>')
            related = f'<div class="related">{"".join(links)}</div>'
            en_url = f'/care/{group["slug"]}/{topic["slug"]}/'
            gallery = before_after.render_archived(ctx, e, en_url)
            photo = CARE_HERO_PHOTOS.get(topic["slug"])
            if photo:
                filename, alt_en, alt_es = photo
                alt = alt_en if ctx.lang == "en" else alt_es
                media = (
                    f'<img src="{ctx.a("/assets/gallery/" + filename)}" alt="{e(alt)}" '
                    f'width="500" height="281" loading="eager" decoding="async">'
                )
                hero_class = "page-hero"
            else:
                media = ""
                hero_class = "page-hero is-plain"
            return (
                f'<section class="{hero_class}"><div class="wrap"><div><h1>{e(topic["title"][lang])}</h1>'
                f'<p class="lede">{e(lede)}</p>'
                f'<div class="ctas"><a class="btn" href="{book_href(ctx, about=topic["title"][lang])}">{e("Request an appointment" if ctx.lang=="en" else "Pedir cita")}</a>'
                f'<button type="button" class="btn secondary" data-open-call>{e("Call" if ctx.lang=="en" else "Llamar")}</button></div></div>'
                f'{media}</div></section>'
                f'<div class="wrap service-layout"><div class="prose">{paras}{extra}</div>'
                f'<aside class="talk"><h2>{e("Talk to us" if ctx.lang=="en" else "Hable con nosotros")}</h2>'
                f'<a class="btn" href="{book_href(ctx, about=topic["title"][lang])}">{e("Request an appointment" if ctx.lang=="en" else "Pedir cita")}</a>'
                f'<button type="button" class="btn secondary" data-open-call>{e("Call" if ctx.lang=="en" else "Llamar")}</button>'
                f'<a class="btn secondary" href="#message-emma" data-open-message data-emma-text="{e("I have a question about " + topic["title"][lang] + "." if ctx.lang=="en" else "Tengo una pregunta sobre " + topic["title"][lang] + ".")}">{e("Ask a question" if ctx.lang=="en" else "Hacer una pregunta")}</a>'
                f'{related}</aside></div>'
                f'{gallery}'
            )
        return section(f'<div class="prose"><h1>{e(topic["title"][lang])}</h1><p class="lede">{e(lede)}</p>{paras}{extra}{book(ctx, about=topic["title"][lang])}</div>')
    return _render


# "old" names had their own page on the previous site's /services/ menu.
LEARN_SERVICES = [
    {"source": "old", "en": "Checkups and exams", "es": "Revisiones y exámenes", "en_url": "/care/prevention-kids/checkups/", "es_url": "/es/cuidado/prevencion-y-ninos/revisiones/"},
    {"source": "current", "en": "Cleanings", "es": "Limpiezas", "en_url": "/care/prevention-kids/cleanings/", "es_url": "/es/cuidado/prevencion-y-ninos/limpiezas/"},
    {"source": "current", "en": "Sealants", "es": "Selladores", "en_url": "/care/prevention-kids/sealants/", "es_url": "/es/cuidado/prevencion-y-ninos/selladores/"},
    {"source": "current", "en": "Night guards", "es": "Protectores nocturnos", "en_url": "/care/prevention-kids/night-guards/", "es_url": "/es/cuidado/prevencion-y-ninos/protectores/"},
    {"source": "old", "en": "Pediatric dentistry", "es": "Odontología pediátrica", "en_url": "/care/prevention-kids/children/", "es_url": "/es/cuidado/prevencion-y-ninos/ninos/"},
    {"source": "old", "en": "Tooth-colored fillings", "es": "Empastes del color del diente", "en_url": "/care/restorative/fillings/", "es_url": "/es/cuidado/restauracion/empastes/"},
    {"source": "old", "en": "Chipped and broken teeth", "es": "Dientes astillados y rotos", "en_url": "/care/restorative/chipped-teeth/", "es_url": "/es/cuidado/restauracion/dientes-astillados/"},
    {"source": "current", "en": "Crowns and onlays", "es": "Coronas y onlays", "en_url": "/care/restorative/crowns/", "es_url": "/es/cuidado/restauracion/coronas/"},
    {"source": "old", "en": "Root canals", "es": "Tratamientos de conducto", "en_url": "/care/restorative/root-canals/", "es_url": "/es/cuidado/restauracion/endodoncia/"},
    {"source": "old", "en": "Whitening", "es": "Blanqueamiento", "en_url": "/care/cosmetic/whitening/", "es_url": "/es/cuidado/estetica/blanqueamiento/"},
    {"source": "old", "en": "Veneers", "es": "Carillas", "en_url": "/care/cosmetic/veneers/", "es_url": "/es/cuidado/estetica/carillas/"},
    {"source": "old", "en": "Bonding", "es": "Adhesión dental", "en_url": "/care/cosmetic/bonding/", "es_url": "/es/cuidado/estetica/adhesion/"},
    {"source": "old", "en": "White spots", "es": "Manchas blancas", "en_url": "/care/cosmetic/white-spots/", "es_url": "/es/cuidado/estetica/manchas-blancas/"},
    {"source": "current", "en": "Botox and fillers", "es": "Bótox y rellenos", "en_url": "/care/cosmetic/botox/", "es_url": "/es/cuidado/estetica/botox/"},
    {"source": "old", "en": "Cosmetic dentistry", "es": "Odontología cosmética", "en_url": "/cosmetic/", "es_url": "/es/cosmetic/"},
    {"source": "old", "en": "Restorative procedures", "es": "Procedimientos restaurativos", "en_url": "/care/restorative-procedures/", "es_url": "/es/cuidado/procedimientos-restaurativos/"},
    {"source": "current", "en": "Laser treatments", "es": "Tratamientos con láser", "en_url": "/care/laser/", "es_url": "/es/cuidado/laser/"},
    {"source": "old", "en": "Migraine and TMJ treatment", "es": "Tratamiento de migrañas y de la ATM", "en_url": "/care/migraine-tmj/", "es_url": "/es/cuidado/migranas-y-atm/"},
    {"source": "current", "en": "Sleep apnea and sleep study", "es": "Apnea del sueño y estudio del sueño", "en_url": "/care/sleep-apnea/", "es_url": "/es/cuidado/apnea-del-sueno/"},
    {"source": "current", "en": "Cascade Teledental", "es": "Cascade Teledental", "en_url": "/visit/video-visits/", "es_url": "/es/visita/consulta-por-video/"},
    {"source": "old", "en": "Dentures", "es": "Dentaduras", "en_url": "/care/missing-teeth/dentures/", "es_url": "/es/cuidado/dientes-ausentes/dentaduras/"},
    {"source": "old", "en": "Implants", "es": "Implantes", "en_url": "/care/missing-teeth/implants/", "es_url": "/es/cuidado/dientes-ausentes/implantes/"},
    {"source": "old", "en": "Extractions", "es": "Extracciones", "en_url": "/care/missing-teeth/extractions/", "es_url": "/es/cuidado/dientes-ausentes/extracciones/"},
    {"source": "old", "en": "Wisdom teeth removal", "es": "Extracción de muelas del juicio", "en_url": "/care/missing-teeth/wisdom-teeth/", "es_url": "/es/cuidado/dientes-ausentes/muelas-del-juicio/"},
    {"source": "old", "en": "Gum disease", "es": "Enfermedad de las encías", "en_url": "/care/gums/gum-disease/", "es_url": "/es/cuidado/encias/enfermedad/"},
    {"source": "old", "en": "Gum lift", "es": "Contorno de encía", "en_url": "/care/gums/gum-lift/", "es_url": "/es/cuidado/encias/contorno/"},
    {"source": "old", "en": "Adult braces", "es": "Frenos para adultos", "en_url": "/care/adult-braces/", "es_url": "/es/cuidado/frenos-adultos/"},
    {"source": "old", "en": "Aligner braces", "es": "Frenos con alineadores", "en_url": "/care/orthodontics/aligners/", "es_url": "/es/cuidado/ortodoncia/alineadores/"},
]


SERVICE_BLURBS = {
    "/care/adult-braces/": (
        "A shorter braces plan some adults ask about. Any timeline depends on an exam.",
        "Un plan de frenos más corto que algunos adultos piden. Cualquier plazo depende de un examen.",
    ),
    "/cosmetic/": (
        "Real results from our own dentists, and an honest talk about what is realistic.",
        "Resultados reales de nuestros propios dentistas, y una conversación honesta sobre lo que es realista.",
    ),
    "/care/restorative-procedures/": (
        "Repairs that keep a tooth, such as a filling, a crown, or a root canal.",
        "Reparaciones para conservar un diente, como un empaste, una corona o un tratamiento de conducto.",
    ),
    "/care/laser/": (
        "Ask the office about laser treatments.",
        "Pregunte en la oficina por los tratamientos con láser.",
    ),
    "/care/migraine-tmj/": (
        "Ask the office about migraine and TMJ treatment.",
        "Pregunte en la oficina por el tratamiento de migrañas y de la ATM.",
    ),
    "/care/sleep-apnea/": (
        "Ask the office about sleep apnea and a sleep study.",
        "Pregunte en la oficina por la apnea del sueño y el estudio del sueño.",
    ),
    "/visit/video-visits/": (
        "Cascade Teledental is for urgent dental concerns during office hours. Not for routine visits.",
        "Cascade Teledental es para problemas dentales urgentes en el horario de la oficina. No es para visitas de rutina.",
    ),
    "/care/gums/gum-lift/": (
        "Gum contouring is offered. We look at the smile and explain the change before you choose.",
        "Ofrecemos el contorno de encía. Miramos la sonrisa y explicamos el cambio antes de que usted elija.",
    ),
}


def service_blurb(item, lang: str) -> str:
    pair = SERVICE_BLURBS.get(item["en_url"])
    if pair:
        return pair[0 if lang == "en" else 1]
    for group in CARE:
        for topic in group["topics"]:
            url = f'/care/{group["slug"]}/{topic["slug"]}/'
            if url == item["en_url"]:
                return topic["card"][0 if lang == "en" else 1]
    return item["en"] if lang == "en" else item["es"]


def item_picker(ctx, entries, label: str) -> str:
    """Shared compact selector plus one detail box. Used by Services and Aftercare."""
    tabs = []
    panels = []
    for index, entry in enumerate(entries):
        selected = index == 0
        tab_id = f"picker-tab-{index}"
        tabs.append(
            f'<button type="button" class="item-picker-tab" role="tab" id="{tab_id}" '
            f'aria-selected="{"true" if selected else "false"}" aria-controls="picker-panel" '
            f'tabindex="{0 if selected else -1}" data-picker-tab="{index}">{e(entry["title"])}</button>'
        )
        panels.append(
            f'<div class="item-picker-detail" data-picker-detail="{index}"{" hidden" if not selected else ""}>'
            f'{entry["body"]}</div>'
        )
    return (
        f'<div class="item-picker" data-item-picker>'
        f'<div class="item-picker-grid" role="tablist" aria-label="{e(label)}">{"".join(tabs)}</div>'
        f'<div class="item-picker-panel" role="tabpanel" id="picker-panel" data-picker-panel '
        f'aria-labelledby="picker-tab-0">{"".join(panels)}</div>'
        f'</div>'
    )


def render_services_page(ctx):
    en = ctx.lang == "en"
    intro = "Every service our offices provide." if en else "Cada servicio que ofrecen nuestras oficinas."
    more = "Learn more" if en else "Saber más"
    book_l = "Request an appointment" if en else "Pedir cita"
    entries = []
    for item in LEARN_SERVICES:
        title = item["en"] if en else item["es"]
        url = item["en_url"] if en else item["es_url"]
        body = (
            f'<h2>{e(title)}</h2>'
            f'<p>{e(service_blurb(item, ctx.lang))}</p>'
            f'<p class="ctas"><a class="btn secondary" href="{ctx.a(url)}">{e(more)}</a>'
            f'<a class="btn" href="{book_href(ctx, about=title)}">{e(book_l)}</a></p>'
        )
        entries.append({"title": title, "body": body})
    label = "Services" if en else "Servicios"
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(intro)}</div>'
        f'{item_picker(ctx, entries, label)}'
    )


def render_learn_hub(ctx):
    en = ctx.lang == "en"
    intro = "Learn is where we explain, in plain words, so you can decide with your family. It is not a sales page." if en else "Aprender es donde explicamos, con palabras claras, para que usted decida con su familia. No es una página de ventas."
    more = "Topic library" if en else "Biblioteca de temas"
    cards = "".join(
        f'<a class="card" href="{ctx.a(item["en_url"] if en else item["es_url"])}"><h2>{e(item["en"] if en else item["es"])}</h2></a>'
        for item in LEARN_LINKS
    )
    topics = []
    for group in LEARN:
        url = f'/learn/{group["slug"]}/' if en else f'/es/aprender/{group["es"]}/'
        topics.append(f'<a class="card" href="{ctx.a(url)}"><h3>{e(group["title"][0 if en else 1])}</h3><p>{e(group["card"][0 if en else 1])}</p></a>')
    return section(
        f'<h1>{e(ctx.page_title)}</h1><div class="prose">{p(intro)}</div>'
        f'<div class="grid cards">{cards}</div>'
        f'<h2>{e(more)}</h2><div class="grid cards">{"".join(topics)}</div>'
    )


def postop_detail(ctx, item) -> str:
    lang = 0 if ctx.lang == "en" else 1
    title = item["title"][lang]
    if item["soon"]:
        line = "Call us with any questions." if ctx.lang == "en" else "Llámenos si tiene alguna pregunta."
        body = p(line)
    else:
        body = "".join(p(x) for x in item["paras"][lang])
        links = []
        for filename, label_en, label_es in item["pdfs"]:
            if ctx.lang == "en" and "español" in label_en.lower():
                continue
            label = label_en if ctx.lang == "en" else label_es
            links.append(f'<li><a href="{ctx.file(filename)}">{e(label)}</a></li>')
        if links:
            body += f'<ul class="list-links">{"".join(links)}</ul>'
    url = f'/learn/after-your-visit/{item["slug"]}/' if ctx.lang == "en" else f'/es/aprender/despues-de-su-visita/{item["es"]}/'
    more = "Learn more" if ctx.lang == "en" else "Saber más"
    return (
        f'<h2>{e(title)}</h2>{body}'
        f'<p class="ctas"><a class="btn secondary" href="{ctx.a(url)}">{e(more)}</a></p>'
    )


def render_postop_hub(ctx):
    intro = "Find the sheet for your procedure. If a sheet is not ready, call us." if ctx.lang == "en" else "Encuentre la hoja de su procedimiento. Si una hoja no está lista, llámenos."
    sedation = "For sedation instructions, call us with any questions." if ctx.lang == "en" else "Para instrucciones de sedación, llámenos si tiene alguna pregunta."
    entries = []
    for item in POSTOP:
        title = item["title"][0 if ctx.lang == "en" else 1]
        entries.append({"title": title, "body": postop_detail(ctx, item)})
    label = "Aftercare" if ctx.lang == "en" else "Cuidados posteriores"
    return section(
        f'<h1>{e(ctx.page_title)}</h1><div class="prose">{p(intro)}{after_hours_line(ctx)}<p class="soon">{e(sedation)}</p></div>'
        f'{item_picker(ctx, entries, label)}'
    )


def render_postop(item):
    def _render(ctx):
        lang = 0 if ctx.lang == "en" else 1
        if item["soon"]:
            line = "Call us with any questions." if ctx.lang == "en" else "Llámenos si tiene alguna pregunta."
            body = p(line)
        else:
            body = "".join(p(x) for x in item["paras"][lang])
            links = []
            for filename, label_en, label_es in item["pdfs"]:
                if ctx.lang == "en" and "español" in label_en.lower():
                    continue
                label = label_en if ctx.lang == "en" else label_es
                links.append(f'<li><a href="{ctx.file(filename)}">{e(label)}</a></li>')
            if links:
                body += f'<ul class="list-links">{"".join(links)}</ul>'
        return section(f'<div class="prose"><h1>{e(item["title"][lang])}</h1>{body}{after_hours_line(ctx)}{ctx.calls()}</div>')
    return _render


def render_faq(ctx):
    if ctx.lang == "en":
        items = [
            ("Do you take my insurance?", "We accept most dental plans and we bill the plan for you. Call with the name on your card and we will help you understand what it says. Your plan, not our website, decides what it pays."),
            ("I don’t have insurance.", "Ask about the membership plan. Call the office for the current terms."),
            ("What should I bring?", "A photo ID, your insurance card if you have one, a list of medicines, and the new-patient forms if you filled them out. You can send those forms online. They are emailed to our team."),
            ("Do you see children?", "Yes. Families are the point of the practice. Little ones can come for a short happy visit around ages 2 to 4."),
            ("Can I use Cascade Teledental?", "Cascade Teledental is for urgent dental concerns during office hours, such as sudden pain, swelling, a broken tooth, or a problem after treatment. It isn't for routine checkups or general questions. Trouble breathing, uncontrolled bleeding, or a major injury belongs in the ER."),
            ("How do I pay?", "Make a payment opens the secure card page. At the office we also take cash, checks, and CareCredit."),
        ]
    else:
        items = [
            ("¿Aceptan mi seguro?", "Aceptamos la mayoría de los planes dentales y facturamos al plan por usted. Llame con el nombre de su tarjeta y le ayudamos a entender lo que dice. Su plan, no este sitio, decide lo que paga."),
            ("No tengo seguro.", "Pregunte por el plan de membresía. Llame a la oficina para conocer las condiciones vigentes."),
            ("¿Qué debo traer?", "Una identificación con foto, su tarjeta del seguro si tiene una, una lista de medicamentos, y los formularios de paciente nuevo si los llenó. Puede enviar esos formularios en línea. Se mandan por correo a nuestro equipo."),
            ("¿Atienden niños?", "Sí. Las familias son el centro de la práctica. Los pequeños pueden venir a una visita feliz corta alrededor de los 2 a 4 años."),
            ("¿Puedo usar Cascade Teledental?", "Cascade Teledental es para problemas dentales urgentes en el horario de la oficina, como dolor repentino, hinchazón, un diente roto o un problema después de un tratamiento. No es para chequeos de rutina ni preguntas generales. La dificultad para respirar, el sangrado que no se controla o una lesión grave corresponden a urgencias."),
            ("¿Cómo pago?", "Hacer un pago abre la página segura de tarjetas. En la oficina también aceptamos efectivo, cheques y CareCredit."),
        ]
    blocks = "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{blocks}</div>')


def render_cost(ctx):
    if ctx.lang == "en":
        intro = "We would rather you understand the cost before we start. These pages explain insurance, the membership plan, the Medicare discount plan, and ways to pay."
        cards = [
            ("/cost/insurance/", "Insurance we accept", "Most plans. Bring your card and we will bill them."),
            ("/cost/membership/", "Membership plan", "For patients without insurance. Call for current terms."),
            ("/cost/medicare/", "Medicare discount plan", "A printed plan for patients with Medicare and no dental coverage."),
            ("/cost/payment-options/", "Payment options", "Cards, CareCredit, cash, and checks."),
            ("/pay/", "Make a payment", "The secure card page."),
        ]
    else:
        intro = "Preferimos que entienda el costo antes de empezar. Estas páginas explican el seguro, el plan de membresía, el plan de descuento de Medicare y las formas de pagar."
        cards = [
            ("/es/costos-y-seguros/seguros/", "Seguros que aceptamos", "La mayoría de los planes. Traiga su tarjeta y nosotros facturamos."),
            ("/es/costos-y-seguros/membresia/", "Plan de membresía", "Para pacientes sin seguro. Llame para conocer las condiciones vigentes."),
            ("/es/costos-y-seguros/medicare/", "Plan de descuento de Medicare", "Una hoja impresa para pacientes con Medicare y sin cobertura dental."),
            ("/es/costos-y-seguros/formas-de-pago/", "Formas de pago", "Tarjetas, CareCredit, efectivo y cheques."),
            ("/es/pagar/", "Hacer un pago", "La página segura de tarjetas."),
        ]
    grid = "".join(f'<a class="card" href="{ctx.a(u)}"><h2>{e(h)}</h2><p>{e(t)}</p></a>' for u, h, t in cards)
    return section(f'<h1>{e(ctx.page_title)}</h1><div class="prose">{p(intro)}</div><div class="grid cards">{grid}</div>')


def render_insurance(ctx):
    paras = {
        "en": [
            "We accept most dental insurance plans, and we will bill the plan for you. Bring the card, or a photo of both sides.",
            "We do not publish a list of every plan name here, because networks change. Call the office with your plan’s name and we will tell you what we can see.",
            "An estimate is a good-faith reading of your benefits. Your plan makes the final payment decision. We would rather explain that before treatment than surprise you after.",
        ],
        "es": [
            "Aceptamos la mayoría de los seguros dentales y facturamos al plan por usted. Traiga la tarjeta, o una foto de ambos lados.",
            "No publicamos aquí una lista de cada nombre de plan, porque las redes cambian. Llame a la oficina con el nombre de su plan y le diremos lo que podemos ver.",
            "Un estimado es una lectura de buena fe de sus beneficios. Su plan toma la decisión final de pago. Preferimos explicar eso antes del tratamiento que sorprenderlo después.",
        ],
    }
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras[ctx.lang])}'
        f'{ask_emma(ctx, "insurance")}{ctx.calls()}</div>'
    )


def render_membership(ctx):
    if ctx.lang == "en":
        paras = [
            "The membership plan is for patients who do not have dental insurance and who come for regular cleanings.",
            "Call the office for the current terms.",
        ]
    else:
        paras = [
            "El plan de membresía es para pacientes sin seguro dental que vienen a limpiezas regulares.",
            "Llame a la oficina para conocer las condiciones vigentes.",
        ]
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras)}'
        f'<p><a href="{ctx.a("/visit/forms/membership/" if ctx.lang=="en" else "/es/visita/formularios/membresia/")}">{e("Open the form" if ctx.lang=="en" else "Abrir la página del formulario")}</a></p>'
        f'{ctx.calls()}</div>'
    )


def render_medicare(ctx):
    if ctx.lang == "en":
        paras = [
            "Medicare itself does not cover routine dental care. Ask the office about a discount plan for patients who have Medicare and no dental coverage.",
            "Call for the current terms.",
        ]
    else:
        paras = [
            "Medicare por sí mismo no cubre el cuidado dental de rutina. Pregunte en la oficina por un plan de descuento para pacientes que tienen Medicare y no tienen cobertura dental.",
            "Llame para conocer las condiciones vigentes.",
        ]
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras)}{ctx.calls()}</div>')


def render_payment_options(ctx):
    if ctx.lang == "en":
        paras = [
            "At the office we accept cash, checks, MasterCard, Visa, Discover, American Express, and CareCredit.",
            "Ask the office what financing is available for your visit.",
            "To pay a balance from home, use Make a payment. That page opens the current secure card portal.",
        ]
    else:
        paras = [
            "En la oficina aceptamos efectivo, cheques, MasterCard, Visa, Discover, American Express y CareCredit.",
            "Pregunte en la oficina qué financiamiento hay para su visita.",
            "Para pagar un saldo desde casa, use Hacer un pago. Esa página abre el portal seguro de tarjetas que usamos ahora.",
        ]
    pay = "/pay/" if ctx.lang == "en" else "/es/pagar/"
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras)}<p><a class="btn gold" href="{ctx.a(pay)}">{e(ctx.t("pay"))}</a></p></div>')


def nav_by_label(label):
    def walk(nodes):
        for node in nodes:
            if node.get("en") == label:
                return node
            found = walk(node.get("children") or [])
            if found:
                return found
        return None
    found = walk(NAV)
    if found:
        return found
    if CARE_NAV and label in (CARE_NAV.get("en"), "Care"):
        return CARE_NAV
    return None


def nav_sheet(ctx, nodes, here, label):
    en = ctx.lang == "en"
    links = []
    for node in nodes:
        text = node["en"] if en else node["es"]
        if node.get("action") == "chat":
            topic = node.get("topic") or "account"
            links.append(
                f'<button type="button" class="about-nav-link" data-open-chat data-chat-topic="{e(topic)}">{e(text)}</button>'
            )
            continue
        if node.get("action") == "office-chat":
            links.append(
                f'<button type="button" class="about-nav-link" data-open-office-chat>{e(text)}</button>'
            )
            continue
        url = node["en_url"] if en else node["es_url"]
        current = ' aria-current="page"' if url == here else ""
        links.append(f'<a class="about-nav-link" href="{ctx.a(url)}"{current}>{e(text)}</a>')
    return f'<nav class="about-nav" aria-label="{e(label)}">{"".join(links)}</nav>'


def render_about(ctx):
    en = ctx.lang == "en"
    intro = (
        "Cascade Family Dental saw its first patient on January 2, 2008, in Payson. Springville opened in 2010, and Spanish Fork opened after that. Wherever you are seen, we explain the options, then let the family decide."
        if en else
        "Cascade Family Dental atendió a su primer paciente el 2 de enero de 2008, en Payson. Springville abrió en 2010, y Spanish Fork abrió después. Dondequiera que lo atiendan, explicamos las opciones y dejamos que la familia decida."
    )
    here = "/about/" if en else "/es/nosotros/"
    sheet = nav_sheet(ctx, ABOUT_TOUR, here, "About us" if en else "Sobre nosotros")
    return section(
        f'<div class="split"><div class="prose"><h1>{e(ctx.page_title)}</h1>{p(intro)}</div>'
        f'{ctx.figure("operatory-01", "(max-width: 800px) 100vw, 480px")}</div>'
        f'{sheet}'
    )


def render_team(ctx):
    intro = "Each office’s dentists are listed below. A dentist who sees patients at two offices is listed at both." if ctx.lang == "en" else "Los dentistas de cada oficina están abajo. Un dentista que atiende en dos oficinas aparece en las dos."
    blocks = []
    for office in OFFICES:
        cards = "".join(doctor_card(ctx, doctor_by_id(slug)) for slug in office["doctors"])
        blocks.append(
            f'<div class="office-block" data-office-id="{office_form_id(office)}">'
            f'<h2>{e(office["name"])}</h2><div class="doctor-grid">{cards}</div></div>'
        )
    return section(f'<h1>{e(ctx.page_title)}</h1><div class="prose">{p(intro)}</div>{"".join(blocks)}')


def render_doctor(item):
    def _render(ctx):
        links = []
        for office_id in item.get("offices") or []:
            office = office_by_id(office_id)
            url = f'/contact/{office["id"]}/' if ctx.lang == "en" else f'/es/contacto/{office["id"]}/'
            links.append(
                f'<a data-office-id="{office_form_id(office)}" href="{ctx.a(url)}">{e(office["name"])}</a>'
            )
        office_bit = f'<p>{" · ".join(links)}</p>' if links else ""
        book = "/visit/chat/book/" if ctx.lang == "en" else "/es/visita/chat/reservar/"
        href = ctx.a(book)
        offices = item.get("offices") or []
        if len(offices) == 1:
            href += "?office=" + office_form_id(office_by_id(offices[0]))
        request = "Request an appointment" if ctx.lang == "en" else "Pedir cita"
        call = "Call" if ctx.lang == "en" else "Llamar"
        cta = (
            f'<p class="ctas"><a class="btn" href="{href}">{e(request)}</a>'
            f'<button type="button" class="btn secondary" data-open-call>{e(call)}</button></p>'
        )
        return section(
            f'<article class="bio-card"><div class="doc">{doctor_portrait(ctx, item)}'
            f'<div><h1>{e(item["name"])}</h1>{office_bit}</div></div>'
            f'{doctor_feature_photo(ctx, item)}'
            f'<div class="prose">{doctor_body(ctx, item)}</div>{cta}</article>'
        )
    return _render


def render_giving(ctx):
    if ctx.lang == "en":
        intro = "Cascade is part of Utah County, not only a place that treats teeth. With patients’ support, the practice has contributed to local causes."
        causes_h = "Local Causes Include"
        causes = [
            "Give Kids a Smile",
            "Utah Food Bank",
            "Recovery Support Services (RSS) through Wasatch Behavioral Health (post-rehab vouchers for dental care, sober housing, work clothes, and transportation)",
            "Utah's Targeted Adult Medicaid dental benefit (Project FLOSS) for people in substance use recovery",
            "We work with all local residential homes",
            "Local HOSA clubs",
            "Local FFA",
            "Tintic High School sports",
            "Payson city events",
            "Santaquin parks and recreation",
            "The Payson chamber",
        ]
        va = "Cascade Family Dental is the only office certified and endorsed by the VA."
        trips_h = "Humanitarian trips"
        trips = "Our staff goes multiple times a year to different humanitarian locations across the world, including Vietnam, Bhutan, Guatemala, Africa, and Mexico."
        total = "In the last year (as of January 2027), we provided $375,520 in service."
    else:
        intro = "Cascade es parte del condado de Utah, no solo un lugar que trata dientes. Con el apoyo de los pacientes, la práctica ha contribuido a causas locales."
        causes_h = "Las causas locales incluyen"
        causes = [
            "Give Kids a Smile",
            "Utah Food Bank",
            "Recovery Support Services (RSS) a través de Wasatch Behavioral Health (vales después de la rehabilitación para cuidado dental, vivienda sobria, ropa de trabajo y transporte)",
            "El beneficio dental de Medicaid para adultos específicos de Utah (Project FLOSS) para personas en recuperación del uso de sustancias",
            "Trabajamos con todos los hogares residenciales locales",
            "Clubes locales de HOSA",
            "FFA local",
            "Deportes de Tintic High School",
            "Eventos de la ciudad de Payson",
            "Parques y recreación de Santaquin",
            "La cámara de Payson",
        ]
        va = "Cascade Family Dental es la única oficina certificada y respaldada por el VA."
        trips_h = "Viajes humanitarios"
        trips = "Nuestro personal va varias veces al año a distintos lugares humanitarios alrededor del mundo, incluyendo Vietnam, Bután, Guatemala, África y México."
        total = "En el último año (hasta enero de 2027), brindamos $375,520 en servicio."
    items = "".join(f"<li>{e(item)}</li>" for item in causes)
    gallery_keys = ["payson-lobby", "payson-playroom", "springville-reception"]
    gallery = (
        '<div class="gallery gallery-three">'
        + "".join(ctx.figure(k, "(max-width: 700px) 100vw, 31vw") for k in gallery_keys)
        + "</div>"
    )
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(intro)}'
        f"<h2>{e(causes_h)}</h2><ul>{items}</ul>"
        f"{p(va)}<h2>{e(trips_h)}</h2>{p(trips)}{p(total)}</div>{gallery}"
    )


def render_reviews(ctx):
    en = ctx.lang == "en"
    intro = (
        "These are our most recent reviews."
        if en else
        "Estas son nuestras reseñas más recientes."
    )
    blocks = "".join(office_reviews(ctx, office, show_caption=False) for office in OFFICES)
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(intro)}</div>{blocks}'
        f'{reviews_live_badge(en)}'
    )


def render_careers(ctx):
    if ctx.lang == "en":
        paras = [
            "We are glad to meet careful, kind people who want to take care of families.",
            "If you would like to talk, email cascade@cascadefamily.com and tell us which office you have in mind and the work you do.",
        ]
    else:
        paras = [
            "Nos alegra conocer a personas cuidadosas y amables que quieran atender a las familias.",
            "Si quiere conversar, escriba a cascade@cascadefamily.com y díganos qué oficina tiene en mente y el trabajo que hace.",
        ]
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras)}<p><a href="mailto:cascade@cascadefamily.com">cascade@cascadefamily.com</a></p></div>')


def _office_contact_list(ctx) -> str:
    items = []
    for office in OFFICES:
        items.append(
            f'<li>{e(office["name"])}: <a href="tel:{office["tel"]}">{e(office["phone"])}</a>'
            f' · <a href="mailto:{e(office["email"])}">{e(office["email"])}</a></li>'
        )
    return f'<ul>{"".join(items)}</ul>'


def render_privacy(ctx):
    policy = "/privacy-policy/" if ctx.lang == "en" else "/es/politica-de-privacidad/"
    sms = "/sms-terms/" if ctx.lang == "en" else "/es/terminos-sms/"
    if ctx.lang == "en":
        paras = [
            "When you send a form on this website, it is emailed to the office.",
            "This website uses Google Analytics to understand how pages are used. There is no advertising tracker built into these pages. Make a payment opens the payment company’s own site in a new tab. Teledental for a dental emergency is a phone call to the office during business hours.",
            "This is a plain-language notice about the website. It is not the legal Notice of Privacy Practices. Ask the office for that notice if you want the HIPAA document.",
            "If a page is hard to use with a keyboard, a screen reader, or your phone, call any office and tell us. We aim to meet WCAG 2.1 AA.",
        ]
        extra = (
            f'<p>The full privacy policy is on the <a href="{ctx.a(policy)}">Privacy Policy</a> page. '
            f'Text messaging terms are on the <a href="{ctx.a(sms)}">SMS Terms</a> page.</p>'
        )
    else:
        paras = [
            "Cuando envía un formulario en este sitio, se manda por correo a la oficina.",
            "Este sitio usa Google Analytics para entender cómo se usan las páginas. No hay un rastreador de anuncios en estas páginas. Hacer un pago abre el sitio de la compañía de pagos en una pestaña nueva. La visita teledental para una emergencia dental es una llamada telefónica a la oficina en el horario de atención.",
            "Este es un aviso en lenguaje claro sobre el sitio. No es el Aviso de prácticas de privacidad legal. Pida ese aviso en la oficina si quiere el documento de HIPAA.",
            "Si una página es difícil de usar con el teclado, un lector de pantalla o su teléfono, llame a cualquier oficina y díganoslo. Buscamos cumplir con WCAG 2.1 AA.",
        ]
        extra = (
            f'<p>La política de privacidad completa está en la página de <a href="{ctx.a(policy)}">Política de privacidad</a>. '
            f'Los términos de mensajes de texto están en la página de <a href="{ctx.a(sms)}">Términos de SMS</a>.</p>'
        )
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{"".join(p(x) for x in paras)}{extra}</div>')


def render_privacy_policy(ctx):
    sms = "/sms-terms/" if ctx.lang == "en" else "/es/terminos-sms/"
    contact_page = "/contact/" if ctx.lang == "en" else "/es/contacto/"
    contacts = _office_contact_list(ctx)
    addresses = "<ul>" + "".join(
        f'<li>{e(office["name"])}: {e(office["street"])}, {e(office["city"])}</li>'
        for office in OFFICES
    ) + "</ul>"
    if ctx.lang == "en":
        body = f'''<div class="prose">
<h1>{e(ctx.page_title)}</h1>
<p>This privacy policy explains what Cascade Family Dental collects through cascadefamily.com and through patient messages, why we collect it, and how we use it. Our offices are in Payson, Spanish Fork, and Springville, Utah.</p>
<p>Effective December 31, 2026.</p>
<h2>Who we are</h2>
<p>Cascade Family Dental is a dental practice. You can reach an office by phone or email:</p>
{contacts}
<p>General questions can also go to <a href="mailto:cascade@cascadefamily.com">cascade@cascadefamily.com</a>.</p>
<h2>What we collect and why</h2>
<p>We collect information you choose to give us so we can schedule care, answer questions, keep your record, and send the messages you asked for.</p>
<ul>
<li>Contact details, such as your name, phone number, email address, and preferred office, so we can reach you about a visit or a question.</li>
<li>Appointment requests and messages you send from this website, so the office can reply.</li>
<li>New-patient and membership forms, including identity, contact, insurance, and health history, so we can prepare for your care.</li>
<li>Your SMS opt-in choice, so we know whether you agreed to receive text messages.</li>
<li>Basic website use, through Google Analytics, so we can see which pages are used. These pages do not include an advertising tracker.</li>
</ul>
<p>We use this information to provide dental care, confirm and remind you of appointments, verify that we are speaking with the right person, follow up after care, process forms, and operate the website.</p>
<h2>Patient health information and HIPAA</h2>
<p>Patient health information is handled under HIPAA. This website policy is not a substitute for our Notice of Privacy Practices. Ask any office for that notice if you want the HIPAA document.</p>
<h2>How we protect your information</h2>
<p>Cascade Family Dental uses administrative, technical, and physical safeguards to protect personal information and patient records. Access is limited to authorized staff who need the information to do their work. Information sent through this website is encrypted in transit. Patient health information is handled under HIPAA.</p>
<h2>Text messaging</h2>
<p>If you check the optional box on a form, Cascade Family Dental may send text messages about your appointments and account. Message types, frequency, and how to opt out are described on our <a href="{ctx.a(sms)}">SMS Terms</a> page. Agreeing to texts is optional. You can submit a form, request a visit, or receive care without agreeing to texts.</p>
<p>Mobile numbers and SMS opt-in consent are not shared, sold, or rented to third parties or affiliates for marketing or promotional purposes.</p>
<p>Text messaging originator opt-in data and consent will not be shared with any third parties.</p>
<h2>How we share information</h2>
<p>We do not sell your personal information. We share information only as needed to provide your care, with people you authorize, with service providers who help us operate the practice or this website, or when the law requires it. The SMS rules above still apply to mobile numbers and text-message opt-in consent.</p>
<h2>Your choices</h2>
<p>You can call or email an office to ask what we have, to correct contact details, or to stop text messages. Reply STOP to opt out of texts, or HELP for help. You can still use the website and receive care if you decline texts.</p>
<h2>Contact us</h2>
<p>Cascade Family Dental</p>
<p>Phone: <a href="tel:+18014654490">(801) 465-4490</a></p>
<p>Email: <a href="mailto:cascade@cascadefamily.com">cascade@cascadefamily.com</a></p>
<p>Office addresses:</p>
{addresses}
<p>Office phones, emails, and addresses are also on our <a href="{ctx.a(contact_page)}">contact and locations</a> page.</p>
{contacts}
</div>'''
    else:
        body = f'''<div class="prose">
<h1>{e(ctx.page_title)}</h1>
<p>Esta política de privacidad explica qué recoge Cascade Family Dental en cascadefamily.com y en los mensajes a pacientes, por qué lo recoge y cómo lo usa. Nuestras oficinas están en Payson, Spanish Fork y Springville, Utah.</p>
<p>Vigente desde el 31 de diciembre de 2026.</p>
<h2>Quiénes somos</h2>
<p>Cascade Family Dental es una práctica dental. Puede comunicarse con una oficina por teléfono o correo:</p>
{contacts}
<p>Las preguntas generales también pueden ir a <a href="mailto:cascade@cascadefamily.com">cascade@cascadefamily.com</a>.</p>
<h2>Qué recogemos y por qué</h2>
<p>Recogemos la información que usted decide darnos para programar su cuidado, responder preguntas, mantener su expediente y enviar los mensajes que pidió.</p>
<ul>
<li>Datos de contacto, como su nombre, teléfono, correo y oficina preferida, para comunicarnos sobre una visita o una pregunta.</li>
<li>Solicitudes de cita y mensajes que envía desde este sitio, para que la oficina pueda responder.</li>
<li>Formularios de paciente nuevo y de membresía, con identidad, contacto, seguro e historia de salud, para preparar su cuidado.</li>
<li>Su elección de aceptar mensajes de texto, para saber si aceptó recibirlos.</li>
<li>Uso básico del sitio, mediante Google Analytics, para ver qué páginas se usan. Estas páginas no incluyen un rastreador de anuncios.</li>
</ul>
<p>Usamos esta información para brindar cuidado dental, confirmar y recordar citas, verificar que hablamos con la persona correcta, dar seguimiento después del cuidado, procesar formularios y operar el sitio.</p>
<h2>Información de salud del paciente y HIPAA</h2>
<p>La información de salud del paciente se maneja bajo HIPAA. Esta política del sitio no sustituye nuestro Aviso de prácticas de privacidad. Pida ese aviso en cualquier oficina si quiere el documento de HIPAA.</p>
<h2>Cómo protegemos su información</h2>
<p>Cascade Family Dental usa salvaguardas administrativas, técnicas y físicas para proteger la información personal y los expedientes de los pacientes. El acceso se limita al personal autorizado que necesita la información para su trabajo. La información enviada por este sitio se cifra en tránsito. La información de salud del paciente se maneja bajo HIPAA.</p>
<h2>Mensajes de texto</h2>
<p>Si marca la casilla opcional en un formulario, Cascade Family Dental puede enviar mensajes de texto sobre sus citas y su cuenta. Los tipos de mensaje, la frecuencia y cómo cancelar se describen en la página de <a href="{ctx.a(sms)}">Términos de SMS</a>. Aceptar mensajes es opcional. Puede enviar un formulario, pedir una visita o recibir cuidado sin aceptar mensajes.</p>
<p>Los números de teléfono móvil y el consentimiento para recibir SMS no se comparten, venden ni rentan a terceros ni a afiliados con fines de mercadeo o promoción.</p>
<p>Los datos de originador de mensajes de texto, el consentimiento y la información de alta no se compartirán con ningún tercero.</p>
<h2>Cómo compartimos la información</h2>
<p>No vendemos su información personal. Compartimos información solo cuando hace falta para su cuidado, con personas que usted autorice, con proveedores que nos ayudan a operar la práctica o este sitio, o cuando la ley lo exige. Las reglas de SMS de arriba siguen aplicando a los números móviles y al consentimiento para mensajes de texto.</p>
<h2>Sus opciones</h2>
<p>Puede llamar o escribir a una oficina para preguntar qué tenemos, corregir datos de contacto o dejar de recibir mensajes. Responda STOP para cancelar los textos, o HELP para ayuda. Puede seguir usando el sitio y recibiendo cuidado si no acepta los mensajes.</p>
<h2>Contáctenos</h2>
<p>Cascade Family Dental</p>
<p>Teléfono: <a href="tel:+18014654490">(801) 465-4490</a></p>
<p>Correo: <a href="mailto:cascade@cascadefamily.com">cascade@cascadefamily.com</a></p>
<p>Direcciones de las oficinas:</p>
{addresses}
<p>Los teléfonos, correos y direcciones de las oficinas también están en la página de <a href="{ctx.a(contact_page)}">contacto y ubicaciones</a>.</p>
{contacts}
</div>'''
    return section(body)


def render_sms_opt_in(ctx):
    en = ctx.lang == "en"
    terms = "/sms-terms/" if en else "/es/terminos-sms/"
    policy = "/privacy-policy/" if en else "/es/politica-de-privacidad/"
    done = "/sms-opt-in/done/" if en else "/es/sms-opt-in/listo/"
    if en:
        intro = "Use this form to ask Cascade Family Dental to text you. The form is emailed to the office. Checking the box records your consent. Leaving it unchecked does not sign you up for texts."
        name_l, phone_l, send = "Name", "Mobile phone", "Send"
        subject = "SMS opt-in"
    else:
        intro = "Use este formulario para pedir que Cascade Family Dental le envíe mensajes de texto. El formulario se envía por correo a la oficina. Marcar la casilla registra su consentimiento. Si la deja sin marcar, no queda inscrito para recibir textos."
        name_l, phone_l, send = "Nombre", "Teléfono móvil", "Enviar"
        subject = "Alta de SMS"
    form = f'''<form id="sms-opt-in-form" method="POST" action="https://formsubmit.co/{intake_forms.EMAIL}" data-subject-base="{e(subject)}">
        <input type="hidden" name="_subject" value="{e(subject)}">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="true">
        <input type="hidden" name="_next" value="{intake_forms.ORIGIN}{done}">
        <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
        <input type="hidden" name="form_type" value="sms_opt_in">
        <input type="hidden" name="form_version" value="1">
        <input type="hidden" name="language" value="{ctx.lang}">
        <label>{e(name_l)}<input name="name" autocomplete="name" required></label>
        <label>{e(phone_l)}<input name="phone" type="tel" autocomplete="tel" required></label>
        {sms_consent_field(ctx)}
        <button class="btn" type="submit">{e(send)}</button>
      </form>'''
    return section(
        f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(intro)}'
        f'<p><a href="{ctx.a(terms)}">{e("SMS Terms" if en else "Términos de SMS")}</a>'
        f' · <a href="{ctx.a(policy)}">{e("Privacy Policy" if en else "Política de privacidad")}</a></p></div>'
        f'<div class="sms-opt-in">{form}</div>'
    )


def render_sms_opt_in_done(ctx):
    if ctx.lang == "en":
        text = "Thank you. Your text-message request was emailed to the office. If you checked the consent box, that choice was included with the request. This page does not send a text message."
    else:
        text = "Gracias. Su solicitud de mensajes de texto se envió por correo a la oficina. Si marcó la casilla de consentimiento, esa elección se incluyó con la solicitud. Esta página no envía un mensaje de texto."
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(text)}{ctx.calls()}</div>')


def render_sms_terms(ctx):
    policy = "/privacy-policy/" if ctx.lang == "en" else "/es/politica-de-privacidad/"
    opt_in = "/sms-opt-in/" if ctx.lang == "en" else "/es/sms-opt-in/"
    contacts = _office_contact_list(ctx)
    if ctx.lang == "en":
        body = f'''<div class="prose">
<h1>{e(ctx.page_title)}</h1>
<p>These terms cover the text messaging program named Cascade Family Dental Patient Messages.</p>
<p>Effective December 31, 2026.</p>
<h2>Program name</h2>
<p>Cascade Family Dental Patient Messages</p>
<h2>Messages we send</h2>
<p>If you opt in, Cascade Family Dental may text you:</p>
<ul>
<li>Appointment reminders and confirmations</li>
<li>Patient verification and intake links</li>
<li>Care and treatment follow-up messages</li>
<li>Account and billing notifications</li>
<li>Secure sign-in links for our own dentists and staff</li>
</ul>
<p>No marketing messages are sent.</p>
<p>Message frequency varies.</p>
<p>Message and data rates may apply.</p>
<h2>How to opt in</h2>
<p>You opt in by checking the optional consent box on the <a href="{ctx.a(opt_in)}">SMS opt-in</a> page, or on another Cascade Family Dental form that asks for your phone number, such as the new patient form, a contact form, or a booking form. The box is unchecked until you choose it. Consent is not a condition of any purchase or service.</p>
<h2>How to opt out or get help</h2>
<p>Reply STOP to opt out, HELP for help. Reply START to resubscribe. You can also call or email an office.</p>
<h2>Support</h2>
<p>For help with these messages, contact your office:</p>
{contacts}
<p>You can also email <a href="mailto:cascade@cascadefamily.com">cascade@cascadefamily.com</a>.</p>
<h2>Carriers</h2>
<p>Carriers are not liable for delayed or undelivered messages.</p>
<h2>Privacy</h2>
<p>Mobile numbers and SMS opt-in consent are not shared, sold, or rented to third parties or affiliates for marketing or promotional purposes. Text messaging originator opt-in data and consent will not be shared with any third parties. Read our <a href="{ctx.a(policy)}">Privacy Policy</a>.</p>
</div>'''
    else:
        body = f'''<div class="prose">
<h1>{e(ctx.page_title)}</h1>
<p>Estos términos cubren el programa de mensajes de texto llamado Cascade Family Dental Patient Messages.</p>
<p>Vigente desde el 31 de diciembre de 2026.</p>
<h2>Nombre del programa</h2>
<p>Cascade Family Dental Patient Messages</p>
<h2>Mensajes que enviamos</h2>
<p>Si usted acepta, Cascade Family Dental puede enviarle:</p>
<ul>
<li>Recordatorios y confirmaciones de citas</li>
<li>Enlaces de verificación e ingreso del paciente</li>
<li>Mensajes de seguimiento de cuidado y tratamiento</li>
<li>Avisos de cuenta y facturación</li>
<li>Enlaces seguros de inicio de sesión para nuestros propios dentistas y personal</li>
</ul>
<p>No se envían mensajes de mercadeo.</p>
<p>La frecuencia de los mensajes varía.</p>
<p>Pueden aplicar tarifas de mensajes y datos. Message and data rates may apply.</p>
<h2>Cómo aceptar</h2>
<p>Usted acepta al marcar la casilla opcional en la página de <a href="{ctx.a(opt_in)}">alta de SMS</a>, o en otro formulario de Cascade Family Dental que pide su teléfono, como el formulario de paciente nuevo, un formulario de contacto o un formulario de cita. La casilla empieza sin marcar. El consentimiento no es condición de ninguna compra o servicio.</p>
<h2>Cómo cancelar o pedir ayuda</h2>
<p>Responda STOP para cancelar, HELP para ayuda. Responda START para volver a suscribirse. Reply STOP to opt out, HELP for help. Reply START to resubscribe. También puede llamar o escribir a una oficina.</p>
<h2>Ayuda</h2>
<p>Para ayuda con estos mensajes, comuníquese con su oficina:</p>
{contacts}
<p>También puede escribir a <a href="mailto:cascade@cascadefamily.com">cascade@cascadefamily.com</a>.</p>
<h2>Operadores</h2>
<p>Los operadores de telefonía no son responsables por mensajes retrasados o no entregados.</p>
<h2>Privacidad</h2>
<p>Los números de teléfono móvil y el consentimiento para recibir SMS no se comparten, venden ni rentan a terceros ni a afiliados con fines de mercadeo o promoción. Los datos de originador de mensajes de texto y el consentimiento no se compartirán con ningún tercero. Lea nuestra <a href="{ctx.a(policy)}">Política de privacidad</a>.</p>
</div>'''
    return section(body)


def render_404(ctx):
    return section(
        '<div class="prose"><h1>We can’t find that page</h1>'
        '<p>The menu is the same one used on the rest of the site. Try Home, or call an office.</p>'
        f'<p><a class="btn gold" href="{ctx.a("/")}">Home</a></p></div>'
    )


# --- structured care, learn, emergency, post-op ---------------------------------

def T(slug, es, title_en, title_es, card_en, card_es, paras_en, paras_es, learn=None, care=None, pdfs=None):
    return {
        "slug": slug, "es": es,
        "title": (title_en, title_es),
        "card": (card_en, card_es),
        "paras": (paras_en, paras_es),
        "learn": learn, "care": care, "pdfs": pdfs,
    }


CARE = [
    {
        "slug": "prevention-kids", "es": "prevencion-y-ninos",
        "title": ("Prevention and kids", "Prevención y niños"),
        "card": ("Checkups, cleanings, sealants, and night guards.", "Revisiones, limpiezas, selladores y protectores nocturnos."),
        "intro": (
            "Prevention is the visit most families repeat: a look, a cleaning, and a plan you understand.",
            "La prevención es la visita que la mayoría de las familias repite: una mirada, una limpieza y un plan que usted entiende.",
        ),
        "topics": [
            T("checkups", "revisiones", "Checkups and exams", "Revisiones y exámenes",
              "A calm look at teeth, gums, and bite.", "Una mirada tranquila a dientes, encías y mordida.",
              ["A checkup is time to look at your teeth, your gums, and how you bite. We take x-rays when they will change a decision, and we tell you why.",
               "You leave knowing what is healthy, what we should watch, and what can wait. The first visit for a new patient is this kind of exam, plus a conversation."],
              ["Una revisión es tiempo para ver sus dientes, sus encías y cómo muerde. Tomamos radiografías cuando van a cambiar una decisión, y le decimos por qué.",
               "Usted se va sabiendo qué está sano, qué debemos observar y qué puede esperar. La primera visita de un paciente nuevo es este tipo de examen, más una conversación."],
              learn=("/learn/prevention-kids/cavities/", "/es/aprender/prevencion-y-ninos/caries/")),
            T("cleanings", "limpiezas", "Cleanings", "Limpiezas",
              "The buildup a toothbrush leaves behind.", "Lo que el cepillo no alcanza a quitar.",
              ["A cleaning removes hardened buildup and plaque you cannot brush off at home. We will show you the spots that need more attention.",
               "If the gums need more than a regular cleaning, we say so and explain a deeper cleaning before we schedule it."],
              ["Una limpieza quita el sarro y la placa que no se puede cepillar en casa. Le mostramos los lugares que necesitan más atención.",
               "Si las encías necesitan más que una limpieza regular, lo decimos y explicamos una limpieza más profunda antes de programarla."],
              learn=("/learn/prevention-kids/brushing/", "/es/aprender/prevencion-y-ninos/cepillado/")),
            T("children", "ninos", "Pediatric dentistry", "Odontología pediátrica",
              "Happy visits, and parents close by.", "Visitas felices, con los padres cerca.",
              ["Children are welcome at every office. A short happy visit around ages 2 to 4 lets a child sit in the chair, see the mirror, and leave with nothing scary having happened.",
               "Parents stay close. If a child is nervous, we can talk about nitrous oxide. We do not rush a child into treatment they do not need."],
              ["Los niños son bienvenidos en cada oficina. Una visita feliz corta, alrededor de los 2 a 4 años, permite que el niño se siente, vea el espejo y se vaya sin que haya pasado nada que asuste.",
               "Los padres se quedan cerca. Si un niño está nervioso, podemos hablar del óxido nitroso. No apresuramos a un niño hacia un tratamiento que no necesita."],
              learn=("/learn/prevention-kids/first-visit/", "/es/aprender/prevencion-y-ninos/primera-visita/")),
            T("sealants", "selladores", "Sealants and fluoride", "Selladores y flúor",
              "A coating for back teeth, and varnish when it helps.", "Una capa para los molares, y barniz cuando ayuda.",
              ["A sealant is a thin coating on the chewing grooves of a back tooth, where a brush has a hard time. It is a quiet, common way to lower the chance of a cavity there.",
               "Fluoride varnish is a brief coating we can paint on in the office. We recommend it when it fits, along with fluoride toothpaste at home. We will say if we think your child needs either one."],
              ["Un sellador es una capa delgada en los surcos de un molar, donde el cepillo llega mal. Es una forma tranquila y común de bajar la probabilidad de una caries ahí.",
               "El barniz de flúor es una capa breve que podemos pintar en la oficina. Lo recomendamos cuando corresponde, junto con una pasta con flúor en casa. Le diremos si creemos que su hijo necesita uno u otro."],
              learn=("/learn/prevention-kids/fluoride/", "/es/aprender/prevencion-y-ninos/fluor/")),
            T("night-guards", "protectores", "Night guards and jaw pain", "Protectores nocturnos y dolor de mandíbula",
              "Grinding, clenching, and some headaches.", "Rechinar, apretar y algunos dolores de cabeza.",
              ["Grinding or clenching can wear teeth flat and leave the jaw sore in the morning. A night guard is a cover made for your teeth, worn while you sleep.",
               "Some headaches have a bite or a muscle behind them. We look, we explain what we see, and you decide whether a guard is worth trying. We will not promise that a device cures migraines."],
              ["Rechinar o apretar puede desgastar los dientes y dejar la mandíbula adolorida por la mañana. Un protector nocturno es una cubierta hecha para sus dientes, para usar mientras duerme.",
               "Algunos dolores de cabeza tienen detrás una mordida o un músculo. Miramos, explicamos lo que vemos, y usted decide si vale la pena probar un protector. No prometemos que un aparato cure las migrañas."]),
        ],
    },
    {
        "slug": "restorative", "es": "restauracion",
        "title": ("Fillings, crowns, and root canals", "Empastes, coronas y endodoncia"),
        "card": ("Repair a tooth and keep it when we can.", "Reparar un diente y conservarlo cuando se puede."),
        "intro": (
            "When a tooth is chipped, decayed, or aching, we start with the smallest repair that will hold.",
            "Cuando un diente está astillado, con caries o duele, empezamos por la reparación más pequeña que vaya a durar.",
        ),
        "topics": [
            T("fillings", "empastes", "Tooth-colored fillings", "Empastes del color del diente",
              "A small repair, matched to the tooth.", "Una reparación pequeña, del color del diente.",
              ["A tooth-colored filling replaces a small area of decay or a small chip. We match the shade as closely as we can.",
               "Silver fillings are still an accepted material. If you want a comparison before you choose, read the note under Learn. We do not push people to replace fillings that are still sound."],
              ["Un empaste del color del diente reemplaza un área pequeña de caries o una astilla pequeña. Igualamos el tono lo mejor que podemos.",
               "Los empastes de plata siguen siendo un material aceptado. Si quiere comparar antes de elegir, lea la nota en Aprender. No empujamos a nadie a cambiar empastes que todavía están bien."],
              learn=("/learn/restorative/white-fillings/", "/es/aprender/restauracion/empastes-blancos/")),
            T("crowns", "coronas", "Crowns and onlays", "Coronas y onlays",
              "A cover for a tooth that needs more than a filling.", "Una cubierta para un diente que necesita más que un empaste.",
              ["A crown covers a tooth that is cracked, heavily filled, or too broken down for a filling alone. An onlay covers part of the tooth when a full crown is more than you need.",
               "You usually wear a temporary while the final crown is made. We explain how long that gap is, and how to treat the temporary, before we start."],
              ["Una corona cubre un diente que está fracturado, muy restaurado, o demasiado dañado para un empaste solo. Un onlay cubre parte del diente cuando una corona completa es más de lo que hace falta.",
               "Por lo general lleva un provisional mientras se hace la corona final. Explicamos cuánto dura esa espera, y cómo cuidar el provisional, antes de empezar."]),
            T("root-canals", "endodoncia", "Root canals", "Tratamientos de conducto",
              "Treat the inside of a tooth so you can keep it.", "Tratar el interior de un diente para poder conservarlo.",
              ["A root canal treats the soft tissue inside a tooth when it is inflamed or infected. The aim is to keep the tooth instead of removing it.",
               "The tooth often needs a crown afterward so it does not crack. We will say whether that is likely in your case, and what the visits feel like, before you decide."],
              ["Una endodoncia trata el tejido blando del interior de un diente cuando está inflamado o infectado. La meta es conservar el diente en lugar de sacarlo.",
               "El diente a menudo necesita una corona después, para que no se fracture. Le diremos si eso es probable en su caso, y cómo se sienten las visitas, antes de que decida."],
              learn=("/learn/restorative/root-canal/", "/es/aprender/restauracion/endodoncia/")),
            T("chipped-teeth", "dientes-astillados", "Chipped and broken teeth", "Dientes astillados y rotos",
              "Smooth it, bond it, or cover it.", "Suavizarlo, unirlo o cubrirlo.",
              ["A small chip can sometimes be smoothed or repaired with bonding the same day. A larger break may need a crown, and a deep crack may need more than that.",
               "Save any piece, avoid chewing on that side, and call us. If the tooth hurts to bite or the break is sharp, we want to see you soon."],
              ["Una astilla pequeña a veces se puede suavizar o reparar con adhesión el mismo día. Una rotura más grande puede necesitar una corona, y una grieta profunda puede necesitar más que eso.",
               "Guarde cualquier pedazo, evite masticar de ese lado y llámenos. Si duele al morder o el borde está filoso, queremos verlo pronto."],
              learn=("/learn/restorative/chipped-teeth/", "/es/aprender/restauracion/dientes-astillados/")),
        ],
    },
    {
        "slug": "gums", "es": "encias",
        "title": ("Gums", "Encías"),
        "card": ("When a regular cleaning is not enough.", "Cuando una limpieza regular no alcanza."),
        "intro": ("Healthy gums hold the teeth. Bleeding is a reason to look, not a reason to wait.",
                  "Las encías sanas sostienen los dientes. El sangrado es una razón para mirar, no para esperar."),
        "topics": [
            T("gum-disease", "enfermedad", "Gum disease treatment", "Tratamiento de las encías",
              "When a regular cleaning is not enough.", "Cuando una limpieza regular no alcanza.",
              ["Gums that bleed, look puffy, or have pulled away from the teeth need a closer look and measurements. The first treatment is often a deeper cleaning, called scaling and root planing, so the root surfaces can heal.",
               "We explain what we measured and what happens if it is left alone. Surgery is not the starting point."],
              ["Las encías que sangran, se ven inflamadas o se han retraído necesitan una mirada más cercana y medidas. El primer tratamiento suele ser una limpieza más profunda, para que las raíces puedan sanar.",
               "Explicamos lo que medimos y qué pasa si se deja así. La cirugía no es el punto de partida."],
              learn=("/learn/gums/gum-disease/", "/es/aprender/encias/enfermedad/")),
        ],
    },
    {
        "slug": "missing-teeth", "es": "dientes-ausentes",
        "title": ("Missing teeth and surgery", "Dientes ausentes y cirugía"),
        "card": ("Implants, dentures, bridges, and extractions.", "Implantes, dentaduras, puentes y extracciones."),
        "intro": ("Missing a tooth changes how you chew and how the teeth beside the space behave. There is usually more than one way to fill it.",
                  "Perder un diente cambia cómo mastica y cómo se portan los dientes de al lado. Casi siempre hay más de una forma de ocupar ese espacio."),
        "topics": [
            T("implants", "implantes", "Dental implants", "Implantes dentales",
              "A post in the bone, then a tooth.", "Un poste en el hueso, y después un diente.",
              ["An implant is a post placed in the jaw, with a tooth attached after the area has healed. It does not clasp the teeth beside it.",
               "Some steps may be done with a specialist. We will tell you who does which part, and what the healing asks of you, before you decide."],
              ["Un implante es un poste colocado en el hueso, con un diente que se fija después de que la zona sana. No se apoya en los dientes de al lado.",
               "Algunos pasos pueden hacerlos con un especialista. Le diremos quién hace cada parte, y qué le pide la cicatrización, antes de que decida."],
              learn=("/learn/missing-teeth/implants/", "/es/aprender/dientes-ausentes/implantes/")),
            T("dentures", "dentaduras", "Modern dentures", "Dentaduras modernas",
              "Replace several teeth, and keep them fitting.", "Reemplazar varios dientes y mantener el ajuste.",
              ["A full denture replaces a whole arch. A partial replaces several teeth and uses the remaining teeth for support. We also talk about dentures that rest on implants when that is a reasonable fit.",
               "Dentures need checkups. The fit changes as the bone changes. We would rather adjust them than have you live with a sore spot."],
              ["Una dentadura completa reemplaza toda una arcada. Una parcial reemplaza varios dientes y se apoya en los que quedan. También hablamos de dentaduras que se apoyan en implantes cuando eso tiene sentido.",
               "Las dentaduras necesitan revisiones. El ajuste cambia cuando cambia el hueso. Preferimos ajustarlas a que usted viva con un punto adolorido."],
              learn=("/learn/missing-teeth/dentures/", "/es/aprender/dientes-ausentes/dentaduras/")),
            T("bridges", "puentes", "Bridges", "Puentes",
              "A tooth held by the teeth beside the space.", "Un diente sostenido por los de al lado.",
              ["A bridge fills a missing tooth by anchoring to the teeth on either side. Those teeth are shaped so the bridge can sit on them.",
               "We compare a bridge with an implant or a partial, including what each one asks of the neighboring teeth, so you can choose."],
              ["Un puente ocupa el lugar de un diente ausente apoyándose en los dientes de cada lado. Esos dientes se preparan para que el puente se asiente.",
               "Comparamos un puente con un implante o una parcial, incluso lo que cada uno le pide a los dientes vecinos, para que usted elija."]),
            T("extractions", "extracciones", "Extractions", "Extracciones",
              "When keeping the tooth is not the kind choice.", "Cuando conservar el diente no es lo más amable.",
              ["Sometimes a tooth is too broken, too loose, or too infected to keep. We say why, what the visit is like, and how the area is cared for afterward.",
               "Printed instructions, in English and Spanish, are on the Aftercare page. Read them before the day if you can."],
              ["A veces un diente está demasiado roto, demasiado flojo o demasiado infectado para conservarlo. Decimos por qué, cómo es la visita y cómo se cuida la zona después.",
               "Las instrucciones impresas, en inglés y en español, están en Cuidados posteriores. Léalas antes del día si puede."]),
            T("wisdom-teeth", "muelas-del-juicio", "Wisdom teeth removal", "Extracción de muelas del juicio",
              "Removed when they cause trouble, not by default.", "Se sacan cuando causan problemas, no por costumbre.",
              ["Wisdom teeth are the last molars. They come out when they hurt, when they are hard to clean, or when they crowd other teeth. A wisdom tooth that is quiet and cleanable can often stay.",
               "Call us and we will walk through the visit and how to care for the area afterward."],
              ["Las muelas del juicio son los últimos molares. Se sacan cuando duelen, cuando son difíciles de limpiar o cuando aprietan a otros dientes. Una muela que está quieta y se puede limpiar a menudo puede quedarse.",
               "Llámenos y repasamos la visita y cómo cuidar el área después."],
              learn=("/learn/missing-teeth/wisdom-teeth/", "/es/aprender/dientes-ausentes/muelas-del-juicio/")),
        ],
    },
    {
        "slug": "cosmetic", "es": "estetica",
        "title": ("Cosmetic", "Estética"),
        "card": ("Whitening, veneers, bonding, and white spots.", "Blanqueamiento, carillas, adhesión y manchas blancas."),
        "intro": ("Cosmetic care changes how teeth look. It is separate from treatment you need for health, and we keep those two conversations apart.",
                  "El cuidado estético cambia cómo se ven los dientes. Es aparte del tratamiento que usted necesita por salud, y mantenemos esas dos conversaciones separadas."),
        "topics": [
            T("whitening", "blanqueamiento", "Whitening", "Blanqueamiento",
              "Trays at home, or a visit in the office.", "Férulas en casa, o una visita en la oficina.",
              ["Whitening lightens stains from coffee, tea, and time. We can make trays you use at home, and we can talk about whitening done in the office.",
               "Whitening does not change the color of crowns or fillings. A store kit is safer after we have looked at your teeth. Sensitivity for a few days is common and usually fades."],
              ["El blanqueamiento aclara manchas del café, el té y el tiempo. Podemos hacer férulas para usar en casa, y podemos hablar de un blanqueamiento hecho en la oficina.",
               "El blanqueamiento no cambia el color de las coronas ni de los empastes. Un kit de la tienda es más seguro después de que hayamos visto sus dientes. La sensibilidad por unos días es común y suele pasar."],
              learn=("/learn/cosmetic/whitening/", "/es/aprender/estetica/blanqueamiento/")),
            T("veneers", "carillas", "Veneers", "Carillas",
              "A thin cover on the front of a tooth.", "Una cubierta delgada en el frente de un diente.",
              ["A veneer is a thin facing. Porcelain is made in a lab and usually needs a little enamel shaped away so it can sit flush. A resin veneer can sometimes be done in the chair.",
               "We will tell you what has to be changed on the tooth, and what a veneer will not fix, before you choose."],
              ["Una carilla es un frente delgado. La porcelana se hace en un laboratorio y por lo general pide que se desgaste un poco de esmalte para que quede al ras. Una carilla de resina a veces se hace en el sillón.",
               "Le diremos qué hay que cambiar en el diente, y qué no va a arreglar una carilla, antes de que elija."],
              learn=("/learn/cosmetic/veneers/", "/es/aprender/estetica/carillas/")),
            T("bonding", "adhesion", "Bonding", "Adhesión dental",
              "Shape or close a gap in one visit.", "Dar forma o cerrar un espacio en una visita.",
              ["Bonding uses a tooth-colored material to repair a chip, close a small space, or change a shape. It is often done in one visit, without a lab.",
               "It can pick up stain over time and may need a polish or a refresh. We will say how it compares with a veneer for the change you want."],
              ["La adhesión usa un material del color del diente para reparar una astilla, cerrar un espacio pequeño o cambiar una forma. A menudo se hace en una visita, sin laboratorio.",
               "Con el tiempo puede mancharse y puede necesitar un pulido o un retoque. Le diremos cómo se compara con una carilla para el cambio que usted quiere."]),
            T("white-spots", "manchas-blancas", "White spots", "Manchas blancas",
              "Chalky patches are not all the same.", "Las manchas blancas no son todas iguales.",
              ["A white spot can be early softening of the enamel, a mark left after braces, or the way the enamel formed. Whitening alone does not always blend it in.",
               "We look first. The options may be watching it, a small smoothing or bonding, or treating early decay if that is what it is."],
              ["Una mancha blanca puede ser un ablandamiento temprano del esmalte, una marca después de los frenos, o la forma en que se formó el esmalte. El blanqueamiento solo no siempre la iguala.",
               "Primero miramos. Las opciones pueden ser observarla, un pequeño alisado o una adhesión, o tratar una caries temprana si eso es lo que es."],
              learn=("/learn/cosmetic/white-spots/", "/es/aprender/estetica/manchas-blancas/")),
            T("botox", "botox", "Botox and fillers", "Bótox y rellenos",
              "Cosmetic uses, such as smoothing frown lines.", "Usos estéticos, como suavizar las líneas del entrecejo.",
              ["Botox can be used for cosmetic reasons, such as smoothing frown lines. Ask our team if it is right for you."],
              ["El bótox puede usarse con fines estéticos, como suavizar las líneas del entrecejo. Pregunte a nuestro equipo si es adecuado para usted."]),
        ],
    },
    {
        "slug": "orthodontics", "es": "ortodoncia",
        "title": ("Orthodontics", "Ortodoncia"),
        "card": ("Aligner braces and braces, after we see the bite.", "Frenos con alineadores y frenos, después de ver la mordida."),
        "intro": ("Straightening is a plan, not a product we hand you. We look at the bite before we talk about trays or braces.",
                  "Alinear es un plan, no un producto que le entregamos. Vemos la mordida antes de hablar de férulas o de frenos."),
        "topics": [
            T("aligners", "alineadores", "Aligner braces", "Frenos con alineadores",
              "A series of clear trays, if the bite allows it.", "Una serie de férulas transparentes, si la mordida lo permite.",
              ["Aligner braces are a series of clear trays that move teeth a little at a time.",
               "The trays come out for eating and brushing, and they only work if they are worn. After we see you, we will say whether they fit your bite or whether braces are the honest answer."],
              ["Los frenos con alineadores son una serie de férulas transparentes que mueven los dientes poco a poco.",
               "Las férulas se quitan para comer y cepillarse, y solo funcionan si se usan. Después de verlo, le diremos si corresponden a su mordida o si los frenos son la respuesta honesta."],
              learn=("/learn/orthodontics/aligners/", "/es/aprender/ortodoncia/alineadores/")),
            T("braces", "frenos", "Braces", "Frenos",
              "Brackets and a wire. Timelines come after an exam.", "Brackets y un alambre. Los plazos vienen después del examen.",
              ["Braces use brackets and a wire to move teeth. They are often the right tool when the bite is more complicated than a tray can manage.",
               "Some adults ask about a shorter plan focused on the front teeth. Any timeline is a guess until a dentist has seen you. We will not promise six months on this page."],
              ["Los frenos usan brackets y un alambre para mover los dientes. A menudo son la herramienta correcta cuando la mordida es más complicada de lo que una férula puede manejar.",
               "Algunos adultos preguntan por un plan más corto, centrado en los dientes de adelante. Cualquier plazo es una suposición hasta que un dentista lo vea. En esta página no prometemos seis meses."],
              learn=("/learn/orthodontics/retainers/", "/es/aprender/ortodoncia/retenedores/")),
        ],
    },
]

LEARN = [
    {
        "slug": "prevention-kids", "es": "prevencion-y-ninos",
        "title": ("Prevention and kids", "Prevención y niños"),
        "card": ("Cavities, brushing, fluoride, food, and a first visit.", "Caries, cepillado, flúor, comida y la primera visita."),
        "intro": ("Plain notes you can read before you come in, or with a child at the kitchen table.",
                  "Notas claras que puede leer antes de venir, o con un niño en la mesa de la cocina."),
        "topics": [
            T("cavities", "caries", "Cavities and how they start", "Las caries y cómo empiezan",
              "Plaque, sugar, acid, and enamel.", "Placa, azúcar, ácido y esmalte.",
              ["A cavity starts with plaque, the soft film that collects on teeth. Plaque holds bacteria. When those bacteria meet sugars and starches from food and drinks, they make acid.",
               "That acid sits on the enamel, the hard outer layer of the tooth, and softens it. Saliva can help the enamel recover between meals. If the acid comes back again and again, the softened spot can become a hole.",
               "The pattern our team watches for is frequent sipping and snacking, not one piece of cake at a birthday. A checkup can find a soft spot while it is still small."],
              ["Una caries empieza con la placa, la película blanda que se junta en los dientes. La placa tiene bacterias. Cuando esas bacterias encuentran azúcares y almidones de la comida y las bebidas, producen ácido.",
               "Ese ácido se queda sobre el esmalte, la capa dura de afuera del diente, y lo ablanda. La saliva puede ayudar al esmalte a recuperarse entre comidas. Si el ácido vuelve una y otra vez, el punto blando puede volverse un hueco.",
               "Lo que nuestro equipo observa es tomar y picar con frecuencia, no un pedazo de pastel en un cumpleaños. Una revisión puede encontrar un punto blando mientras todavía es pequeño."],
              care=("/care/prevention-kids/checkups/", "/es/cuidado/prevencion-y-ninos/revisiones/")),
            T("brushing", "cepillado", "Brushing", "Cepillado",
              "Two minutes, twice a day, with a soft brush.", "Dos minutos, dos veces al día, con un cepillo suave.",
              ["Brush twice a day with a fluoride toothpaste, for about two minutes. Cover the chewing surfaces, the front and back, and the gumline. A soft brush is enough. Pressing harder does not clean better, and it can wear the gums.",
               "Short, gentle strokes work. An electric brush is fine if the head is soft and you let it do the work.",
               "Young children need a grown-up to brush for them. Keep helping until they can reach every surface on their own, which is often into the early school years. Our team is glad to show you the spots that get missed."],
              ["Cepíllese dos veces al día con una pasta con flúor, unos dos minutos. Cubra las superficies de masticar, el frente, la parte de atrás y el borde de la encía. Un cepillo suave basta. Apretar más fuerte no limpia mejor, y puede desgastar las encías.",
               "Sirven movimientos cortos y suaves. Un cepillo eléctrico está bien si la cabeza es suave y usted deja que él haga el trabajo.",
               "Los niños pequeños necesitan que un adulto les cepille. Siga ayudando hasta que puedan llegar a cada superficie solos, lo que a menudo llega hasta los primeros años de la escuela. A nuestro equipo le gusta mostrarle los lugares que se quedan."],
              care=("/care/prevention-kids/cleanings/", "/es/cuidado/prevencion-y-ninos/limpiezas/")),
            T("flossing", "hilo-dental", "Cleaning between the teeth", "Limpiar entre los dientes",
              "The spaces a brush does not reach.", "Los espacios a los que el cepillo no llega.",
              ["The sides of the teeth, where one tooth touches the next, hold plaque a brush cannot reach. That is where many cavities and early gum problems begin. Clean those spaces once a day.",
               "Dental floss, a floss holder, or another cleaner made for those spaces can all work if it actually gets between the teeth. Our team can show which one fits your hands and your child's.",
               "Children usually need help until their fingers can manage it. If the gums bleed when you start, they often calm down once the plaque is gone. Bleeding that keeps going is a reason to let our team look."],
              ["Los lados de los dientes, donde uno toca al otro, guardan placa que el cepillo no alcanza. Ahí empiezan muchas caries y problemas tempranos de encía. Limpie esos espacios una vez al día.",
               "El hilo dental, un sostén de hilo u otro limpiador hecho para esos espacios pueden servir si de verdad entran entre los dientes. Nuestro equipo puede mostrar cuál le queda bien a sus manos y a las de su hijo.",
               "Los niños por lo general necesitan ayuda hasta que sus dedos puedan hacerlo. Si las encías sangran al empezar, a menudo se calman cuando se va la placa. Un sangrado que sigue es una razón para que nuestro equipo mire."]),
            T("fluoride", "fluor", "Fluoride and your family", "El flúor y su familia",
              "Toothpaste amounts, and varnish in the office.", "La cantidad de pasta, y el barniz en la oficina.",
              ["Fluoride helps enamel resist acid and can help a softened spot recover. The everyday source is fluoride toothpaste.",
               "For a child under 3, use a smear of fluoride toothpaste about the size of a grain of rice as soon as the first tooth appears. From age 3 through 6, use a pea-sized amount. A pea-sized amount is enough for older children and adults too.",
               "Help a young child brush, and teach them to spit out the extra toothpaste rather than swallow it. A fluoride varnish is a coating our team can paint on in the office when it fits that person. If you use well water or a filter, tell us and we will talk it through."],
              ["El flúor ayuda al esmalte a resistir el ácido y puede ayudar a que un punto blando se recupere. La fuente de todos los días es la pasta con flúor.",
               "Para un niño menor de 3 años, use una capa de pasta con flúor del tamaño de un grano de arroz en cuanto sale el primer diente. De los 3 a los 6 años, use una cantidad del tamaño de un guisante. Esa misma cantidad basta para niños mayores y adultos.",
               "Ayude a un niño pequeño a cepillarse, y enséñele a escupir la pasta que sobra en lugar de tragarla. El barniz de flúor es una capa que nuestro equipo puede pintar en la oficina cuando le corresponde a esa persona. Si usa agua de pozo o un filtro, díganoslo y lo conversamos."],
              care=("/care/prevention-kids/sealants/", "/es/cuidado/prevencion-y-ninos/selladores/"),
              pdfs=[("/images/WaterFluoridationLevelsUtah.pdf",
                     "Utah water fluoridation levels and ADA supplement doses (PDF)",
                     "Niveles de fluoración del agua en Utah y dosis de suplemento de la ADA (PDF)")]),
            T("diet", "alimentacion", "Food, snacks, and sipping", "Comida, bocados y tragos",
              "How often teeth meet sugar matters.", "Importa con qué frecuencia los dientes encuentran azúcar.",
              ["Teeth can handle a sweet food better when it is eaten with a meal and then finished. Sipping juice, soda, sports drinks, or sweetened coffee through the afternoon keeps acid on the enamel for a long time.",
               "Sticky snacks cling in the grooves. Water is the drink our team likes between meals. Milk with a meal is ordinary food. A bottle or sippy cup of milk or juice at bedtime bathes the teeth while a child sleeps, and that is a common way early cavities start.",
               "You do not have to ban treats. Shorten how long the sugar stays on the teeth, and brush with fluoride toothpaste afterward when you can."],
              ["Los dientes toleran mejor un alimento dulce cuando se come con una comida y luego se termina. Tomar jugo, refresco, bebidas deportivas o café endulzado durante la tarde deja ácido sobre el esmalte por mucho tiempo.",
               "Los bocados pegajosos se quedan en los surcos. El agua es la bebida que a nuestro equipo le gusta entre comidas. La leche con una comida es comida de todos los días. Un biberón o un vaso entrenador con leche o jugo a la hora de dormir baña los dientes mientras el niño duerme, y esa es una forma común de que empiecen las caries tempranas.",
               "No tiene que prohibir los gustos. Acote cuánto tiempo el azúcar se queda en los dientes, y cepille con pasta con flúor después cuando pueda."]),
            T("sealants", "selladores", "Sealants", "Selladores",
              "A thin coating for the grooves of back teeth.", "Una capa delgada para los surcos de los molares.",
              ["The chewing grooves of back teeth are narrow. A brush often cannot clean the bottom of them, so plaque and acid sit there. A sealant is a thin coating our team can place in those grooves.",
               "It is a quiet visit: the tooth is cleaned and dried, and the coating is set. Sealants are most often used on children's and teens' new permanent molars, and sometimes on an adult tooth with deep grooves and no cavity yet.",
               "A sealant can wear or chip. Our team checks them at regular visits and will tell you if one needs to be repaired. A sealant does not replace brushing or fluoride toothpaste."],
              ["Los surcos de masticar de los molares son estrechos. El cepillo a menudo no limpia el fondo, así que la placa y el ácido se quedan ahí. Un sellador es una capa delgada que nuestro equipo puede poner en esos surcos.",
               "Es una visita tranquila: se limpia y se seca el diente, y se fija la capa. Los selladores se usan sobre todo en los molares permanentes nuevos de niños y adolescentes, y a veces en un diente de adulto con surcos profundos y sin caries todavía.",
               "Un sellador puede gastarse o astillarse. Nuestro equipo los revisa en las visitas regulares y le dirá si hay que reparar uno. Un sellador no reemplaza el cepillado ni la pasta con flúor."],
              care=("/care/prevention-kids/sealants/", "/es/cuidado/prevencion-y-ninos/selladores/")),
            T("checkups", "revisiones", "Checkups and cleanings", "Revisiones y limpiezas",
              "Find a soft spot while it is still small.", "Encontrar un punto blando mientras todavía es pequeño.",
              ["A checkup is time for our team to look at the teeth, the gums, and the bite, and to talk about what we see. X-rays are taken when they will change a decision, and we say why.",
               "A cleaning lifts off plaque and hardened buildup a toothbrush leaves behind. You should leave knowing what is healthy, what we should watch, and what can wait.",
               "How often to come depends on the person. For many families it is about twice a year. Our team will tell you if your gums, your cavity pattern, or a child's new teeth call for a different rhythm."],
              ["Una revisión es tiempo para que nuestro equipo mire los dientes, las encías y la mordida, y hable de lo que ve. Las radiografías se toman cuando van a cambiar una decisión, y decimos por qué.",
               "Una limpieza quita la placa y el sarro que el cepillo deja. Usted debería irse sabiendo qué está sano, qué debemos observar y qué puede esperar.",
               "Con qué frecuencia venir depende de la persona. Para muchas familias es unas dos veces al año. Nuestro equipo le dirá si sus encías, el patrón de caries o los dientes nuevos de un niño piden otro ritmo."],
              care=("/care/prevention-kids/checkups/", "/es/cuidado/prevencion-y-ninos/revisiones/")),
            T("mouthguards", "protectores-deportivos", "Mouthguards for sports", "Protectores para el deporte",
              "A cover for practices and games.", "Una cubierta para los entrenamientos y los partidos.",
              ["A hit to the mouth from a ball, a stick, an elbow, or a fall can chip or knock out a tooth. A mouthguard covers the teeth during sports where that can happen.",
               "A guard made for that person's mouth usually stays in place better than a bulky one from a store, but a store guard that is worn is better than none. Our team can look at the fit and talk about making one.",
               "Replace a guard when the mouth is still growing, when it is chewed through, or when it no longer stays put. Bring it to a checkup if you want us to see it."],
              ["Un golpe en la boca de una pelota, un palo, un codo o una caída puede astillar o sacar un diente. Un protector cubre los dientes en los deportes donde eso puede pasar.",
               "Un protector hecho para esa boca por lo general se queda en su sitio mejor que uno voluminoso de la tienda, pero un protector de tienda que sí se usa es mejor que nada. Nuestro equipo puede ver el ajuste y hablar de hacer uno.",
               "Cambie el protector cuando la boca todavía está creciendo, cuando está mordido de lado a lado, o cuando ya no se queda puesto. Tráigalo a una revisión si quiere que lo veamos."]),
            T("dry-mouth", "boca-seca", "Dry mouth", "Boca seca",
              "Saliva protects teeth. A dry mouth has less of it.", "La saliva protege los dientes. Una boca seca tiene menos.",
              ["Saliva washes away food and helps enamel recover after an acid attack. When the mouth stays dry, cavities can start more easily, and the tissues can feel sore.",
               "Medicines, some illnesses, and breathing through the mouth can dry it. Sipping water through the day helps. Sugar-free gum can help some people make more saliva, if they can chew it safely.",
               "Tell our team if your mouth feels dry or if a medicine list has changed. We would rather adjust home care early than wait for new cavities."],
              ["La saliva arrastra la comida y ayuda al esmalte a recuperarse después de un ataque de ácido. Cuando la boca se queda seca, las caries pueden empezar con más facilidad, y los tejidos pueden sentirse adoloridos.",
               "Los medicamentos, algunas enfermedades y respirar por la boca pueden secarla. Tomar agua durante el día ayuda. Un chicle sin azúcar puede ayudar a algunas personas a producir más saliva, si pueden masticarlo con seguridad.",
               "Dígale a nuestro equipo si la boca se siente seca o si cambió la lista de medicamentos. Preferimos ajustar el cuidado en casa temprano que esperar caries nuevas."]),
            T("gums", "encias", "Gum health", "Salud de las encías",
              "The edge where the tooth meets the gum.", "El borde donde el diente se encuentra con la encía.",
              ["Plaque left at the gumline irritates the gums. They can look puffy and bleed when you brush or clean between the teeth. That bleeding is a reason to clean more gently and more completely, not a reason to stop.",
               "Brush the gumline with a soft brush. Clean between the teeth once a day. If the bleeding settles as the plaque goes away, that is a good sign. If it continues, the gums may need a closer look.",
               "At a checkup our team looks at the gums and, when it will help, measures the small space between the gum and the tooth. We will tell you what we see in plain words."],
              ["La placa que se queda en el borde de la encía irrita las encías. Pueden verse inflamadas y sangrar al cepillar o al limpiar entre los dientes. Ese sangrado es una razón para limpiar con más suavidad y más por completo, no para dejar de hacerlo.",
               "Cepille el borde de la encía con un cepillo suave. Limpie entre los dientes una vez al día. Si el sangrado se calma cuando se va la placa, es una buena señal. Si sigue, las encías pueden necesitar una mirada más cercana.",
               "En una revisión nuestro equipo mira las encías y, cuando va a ayudar, mide el pequeño espacio entre la encía y el diente. Le diremos lo que vemos con palabras claras."],
              care=("/care/gums/gum-disease/", "/es/cuidado/encias/enfermedad/")),
            T("first-visit", "primera-visita", "Your child’s first visit", "La primera visita de su hijo",
              "Short, kind, and usually uneventful.", "Corta, amable y por lo general sin sobresaltos.",
              ["A first visit can be a ride in the chair, a look with a mirror, and a count of teeth. That is a success. We would rather a child leave proud than sit through treatment they are not ready for.",
               "Come when you can stay calm too. Children borrow the mood in the room. If you want a happy visit with no treatment planned, say so when you call."],
              ["Una primera visita puede ser un paseo en el sillón, una mirada con el espejo y contar los dientes. Eso es un éxito. Preferimos que un niño se vaya orgulloso a que aguante un tratamiento para el que no está listo.",
               "Venga cuando usted también pueda estar en calma. Los niños toman el ánimo de la sala. Si quiere una visita feliz sin tratamiento planeado, dígalo cuando llame."],
              care=("/care/prevention-kids/children/", "/es/cuidado/prevencion-y-ninos/ninos/")),
            T("kids-corner", "rincon-de-ninos", "Kids’ corner", "Rincón de niños",
              "A calmer way to get ready.", "Una forma más tranquila de prepararse.",
              ["If you want to practice before a visit, read the first-visit note, or call and ask for a happy visit. The kids’ room, with its tree house, is there on the day."],
              ["Si quiere practicar antes de una visita, lea la nota de la primera visita, o llame y pida una visita feliz. El cuarto de niños, con su casa del árbol, está ahí el día de la cita."]),
        ],
    },
    {
        "slug": "restorative", "es": "restauracion",
        "title": ("Fillings, crowns, and root canals", "Empastes, coronas y endodoncia"),
        "card": ("How white fillings compare, and what a chip means.", "Cómo se comparan los empastes blancos, y qué significa una astilla."),
        "intro": ("A little more detail before you decide on a repair.",
                  "Un poco más de detalle antes de decidir una reparación."),
        "topics": [
            T("white-fillings", "empastes-blancos", "White fillings and silver fillings", "Empastes blancos y empastes de plata",
              "A plain comparison, without a scare.", "Una comparación clara, sin susto.",
              ["Tooth-colored composite and silver amalgam are both used to fill cavities. Composite matches the tooth and bonds to it. Silver amalgam is a durable choice for a large filling in a back tooth.",
               "Composite is often chosen when the look matters or the repair is in the front. If you want a silver filling changed because of how it looks, that is a choice we can talk about."],
              ["El composite del color del diente y la amalgama de plata se usan para empastar caries. El composite se parece al diente y se adhiere a él. La amalgama de plata es una opción durable para un empaste grande en un molar.",
               "El composite se elige a menudo cuando importa el aspecto o la reparación está adelante. Si quiere cambiar un empaste de plata por cómo se ve, es una elección de la que podemos hablar."],
              care=("/care/restorative/fillings/", "/es/cuidado/restauracion/empastes/")),
            T("chipped-teeth", "dientes-astillados", "Chipped teeth", "Dientes astillados",
              "What usually happens next.", "Lo que suele pasar después.",
              ["Teeth chip for ordinary reasons: a pit that undermined the enamel, a hard bite on something unexpected, or a tooth that was already brittle. Even a painless chip deserves a look, because the edge can wear the tongue or let decay in.",
               "A very small chip may only need smoothing. Bonding can replace a corner. A veneer or a crown is for a break that bonding would not hold. If the tooth is painful, swollen, or the break is large, call the same day."],
              ["Los dientes se astillan por razones comunes: una caries que debilitó el esmalte, un mordisco duro a algo inesperado, o un diente que ya estaba frágil. Incluso una astilla sin dolor merece una mirada, porque el borde puede lastimar la lengua o dejar entrar una caries.",
               "Una astilla muy pequeña puede necesitar solo un alisado. La adhesión puede reponer una esquina. Una carilla o una corona es para una rotura que la adhesión no sostendría. Si el diente duele, está hinchado, o la rotura es grande, llame el mismo día."],
              care=("/care/restorative/chipped-teeth/", "/es/cuidado/restauracion/dientes-astillados/")),
            T("root-canal", "endodoncia", "What to expect with a root canal", "Qué esperar de una endodoncia",
              "The visit, in ordinary words.", "La visita, con palabras comunes.",
              ["The soft center of a tooth can become inflamed or infected. A root canal removes that tissue, cleans the canal, and seals it. The tooth can then stay in place.",
               "The visit is done with numbing, the same way a filling is. Afterward the tooth may be tender for a few days. Many of these teeth need a crown so they do not crack later. Call us and we will tell you how to get through the first night."],
              ["El centro blando de un diente puede inflamarse o infectarse. Una endodoncia retira ese tejido, limpia el conducto y lo sella. El diente puede entonces quedarse en su lugar.",
               "La visita se hace con anestesia, igual que un empaste. Después el diente puede estar sensible por unos días. Muchos de estos dientes necesitan una corona para que no se fracturen después. Llámenos y le diremos cómo pasar la primera noche."],
              care=("/care/restorative/root-canals/", "/es/cuidado/restauracion/endodoncia/")),
        ],
    },
    {
        "slug": "gums", "es": "encias",
        "title": ("Gums", "Encías"),
        "card": ("Why gums bleed, and what the stages mean.", "Por qué sangran las encías y qué significan las etapas."),
        "intro": ("Gum trouble is common, and it is quieter than a toothache. These notes are the map.",
                  "Los problemas de encía son comunes, y son más callados que un dolor de muela. Estas notas son el mapa."),
        "topics": [
            T("gum-disease", "enfermedad", "Gum disease: signs and stages", "Enfermedad de las encías: señales y etapas",
              "From bleeding to a tooth that feels long.", "Del sangrado a un diente que se siente largo.",
              ["Early gum trouble, often called gingivitis, shows up as gums that bleed when you brush and look puffy. At that stage a better cleaning routine and a professional cleaning can turn it around.",
               "If the attachment between gum and tooth is lost, the tooth can feel longer, spaces can open, and the tooth can loosen. That stage needs more than a regular cleaning. We measure pockets, show you the numbers, and talk about a deeper cleaning before we talk about anything else."],
              ["El problema temprano de las encías, a menudo llamado gingivitis, se ve como encías que sangran al cepillarse y se ven inflamadas. En esa etapa, una mejor rutina y una limpieza profesional pueden revertirlo.",
               "Si se pierde la unión entre la encía y el diente, el diente puede sentirse más largo, pueden abrirse espacios y el diente puede aflojarse. Esa etapa necesita más que una limpieza regular. Medimos las bolsas, le mostramos los números y hablamos de una limpieza profunda antes de hablar de cualquier otra cosa."],
              care=("/care/gums/gum-disease/", "/es/cuidado/encias/enfermedad/")),
            T("bleeding", "sangrado", "Why gums bleed", "Por qué sangran las encías",
              "Bleeding is a message, not a reason to stop brushing.", "El sangrado es un mensaje, no una razón para dejar de cepillarse.",
              ["Gums bleed when plaque sits at the edge and the tissue is inflamed. Skipping that spot because it bleeds lets the plaque stay. Gentle, steady cleaning is the usual first step.",
               "Bleeding that comes with swelling, a bad taste, or a tooth that moves is a reason to call. We would rather see it early."],
              ["Las encías sangran cuando la placa se queda en el borde y el tejido está inflamado. Saltarse ese lugar porque sangra deja la placa ahí. Una limpieza suave y constante es el primer paso habitual.",
               "Un sangrado que viene con hinchazón, mal sabor o un diente que se mueve es una razón para llamar. Preferimos verlo temprano."]),
        ],
    },
    {
        "slug": "missing-teeth", "es": "dientes-ausentes",
        "title": ("Missing teeth", "Dientes ausentes"),
        "card": ("Implants, dentures, and wisdom teeth, explained.", "Implantes, dentaduras y muelas del juicio, explicados."),
        "intro": ("Enough detail to ask a better question at your visit.",
                  "Suficiente detalle para hacer una mejor pregunta en su visita."),
        "topics": [
            T("implants", "implantes", "Implants, explained", "Los implantes, explicados",
              "What the stages actually are.", "Cuáles son de verdad las etapas.",
              ["An implant replaces a root. After the post is placed, the bone needs time to hold it. Only then is a tooth attached. Some people need a graft if there is not enough bone. That is a separate step, and we will say so if it applies.",
               "Care afterward is a lot like caring for a tooth: clean around it and come back for checkups. An implant can still get gum trouble if plaque is left there. We will also say if a specialist should place the post. There is no prize for doing every step in one office."],
              ["Un implante reemplaza una raíz. Después de colocar el poste, el hueso necesita tiempo para sostenerlo. Solo entonces se fija un diente. Algunas personas necesitan un injerto si no hay suficiente hueso. Eso es un paso aparte, y lo diremos si aplica.",
               "El cuidado después se parece mucho al de un diente: limpiar alrededor y volver a las revisiones. Un implante también puede tener problemas de encía si se deja placa. También diremos si un especialista debería colocar el poste. No hay premio por hacer cada paso en una sola oficina."],
              care=("/care/missing-teeth/implants/", "/es/cuidado/dientes-ausentes/implantes/")),
            T("dentures", "dentaduras", "Dentures: care and options", "Dentaduras: cuidado y opciones",
              "New, old, and the first weeks.", "Nuevas, viejas y las primeras semanas.",
              ["A new denture feels large at first. Reading aloud and eating soft foods help the mouth adapt. Sore spots are common and are a reason to come back for an adjustment, not a reason to stop wearing it entirely.",
               "Take dentures out at night so the gums can rest, and clean them every day. Do not soak them in hot water or in bleach unless we have told you a specific product is safe. An older denture that rocks or rubs can often be relined. A denture that rests on implants is a different plan, and we will only bring it up if it fits your health and your budget."],
              ["Una dentadura nueva se siente grande al principio. Leer en voz alta y comer cosas suaves ayudan a que la boca se adapte. Los puntos adoloridos son comunes y son una razón para volver a un ajuste, no para dejar de usarla por completo.",
               "Quítese la dentadura de noche para que las encías descansen, y límpiela cada día. No la sumerja en agua caliente ni en cloro salvo que le hayamos dicho que un producto concreto es seguro. Una dentadura vieja que se mueve o roza a menudo se puede rebasar. Una dentadura apoyada en implantes es un plan distinto, y solo lo mencionaremos si encaja con su salud y con su presupuesto."],
              care=("/care/missing-teeth/dentures/", "/es/cuidado/dientes-ausentes/dentaduras/")),
            T("wisdom-teeth", "muelas-del-juicio", "Wisdom teeth: when to remove them", "Muelas del juicio: cuándo sacarlas",
              "Pain and cleaning matter more than the name.", "El dolor y la limpieza importan más que el nombre.",
              ["A wisdom tooth that has come in all the way, that you can clean, and that does not hurt can often stay. A tooth that is trapped under the gum, that decays, or that makes the tooth in front of it hard to clean is the one we talk about removing.",
               "Call us and we will walk through the visit and how to care for the area afterward."],
              ["Una muela del juicio que salió por completo, que usted puede limpiar y que no duele, a menudo puede quedarse. Una muela que está atrapada bajo la encía, que tiene caries o que dificulta limpiar el diente de adelante es la que hablamos de sacar.",
               "Llámenos y repasamos la visita y cómo cuidar el área después."],
              care=("/care/missing-teeth/wisdom-teeth/", "/es/cuidado/dientes-ausentes/muelas-del-juicio/")),
        ],
    },
    {
        "slug": "cosmetic", "es": "estetica",
        "title": ("Cosmetic", "Estética"),
        "card": ("Whitening, veneers, bonding, and white spots.", "Blanqueamiento, carillas, adhesión y manchas blancas."),
        "intro": ("How these choices differ, so the pretty option is not confused with the needed one.",
                  "En qué se diferencian estas opciones, para no confundir lo bonito con lo necesario."),
        "topics": [
            T("whitening", "blanqueamiento", "Whitening: trays, the office, and the store", "Blanqueamiento: férulas, la oficina y la tienda",
              "What each one can and cannot do.", "Lo que cada uno puede y no puede hacer.",
              ["Custom trays hold the gel on your teeth and keep it off the gums. You wear them at home for a stretch of days. In-office whitening is faster and is still something we only do after we have checked that the teeth and gums are ready.",
               "A one-size tray from a store leaks gel and can burn the gums. It also will not change a crown, a filling, or a white spot that is in the enamel itself. If a tooth is sensitive, we pause. The take-home bleaching sheet is linked from Aftercare."],
              ["Las férulas a medida sostienen el gel sobre los dientes y lo mantienen lejos de las encías. Se usan en casa durante unos días. El blanqueamiento en la oficina es más rápido y solo lo hacemos después de comprobar que los dientes y las encías están listos.",
               "Una férula de talla única de la tienda deja escapar el gel y puede irritar las encías. Tampoco cambia una corona, un empaste o una mancha blanca que está en el propio esmalte. Si un diente está sensible, hacemos una pausa. La hoja de blanqueamiento para la casa está en Cuidados posteriores."],
              care=("/care/cosmetic/whitening/", "/es/cuidado/estetica/blanqueamiento/")),
            T("veneers", "carillas", "Veneers and bonding", "Carillas y adhesión",
              "A lab cover, or a chairside repair.", "Una cubierta de laboratorio, o una reparación en el sillón.",
              ["Bonding is done in the chair with a tooth-colored resin. It is kind to the enamel and it is a good answer for a chip or a small gap. It stains more easily than porcelain and it will not last as long on a tooth that takes a heavy bite.",
               "A porcelain veneer is made in a lab. It holds color well. Making room for it usually means removing a thin layer of enamel, which is permanent. We will say which one fits the change you described, and we will not fold a cosmetic veneer into a plan for a tooth that actually needs a filling."],
              ["La adhesión se hace en el sillón con una resina del color del diente. Es amable con el esmalte y es una buena respuesta para una astilla o un espacio pequeño. Se mancha más fácil que la porcelana y no dura tanto en un diente que recibe mucha fuerza al morder.",
               "Una carilla de porcelana se hace en un laboratorio. Mantiene bien el color. Hacerle espacio suele significar quitar una capa delgada de esmalte, y eso es permanente. Le diremos cuál corresponde al cambio que describió, y no vamos a meter una carilla estética en un plan para un diente que en realidad necesita un empaste."],
              care=("/care/cosmetic/veneers/", "/es/cuidado/estetica/carillas/")),
            T("white-spots", "manchas-blancas", "White spots", "Manchas blancas",
              "Three different things that look alike.", "Tres cosas distintas que se parecen.",
              ["Some white spots are early decay: the enamel has lost mineral and can still be helped with fluoride and cleaning. Some are marks from when the tooth formed, including from too much fluoride while the tooth was growing. Some show up after braces, where plaque sat around a bracket.",
               "Whitening can make a spot look more obvious, because the enamel around it gets lighter too. We look with you before anyone sells a treatment. Sometimes the right plan is to watch, to varnish, or to cover the spot with bonding."],
              ["Algunas manchas blancas son una caries temprana: el esmalte perdió mineral y todavía se puede ayudar con flúor y limpieza. Otras son marcas de cuando el diente se formó, incluso por demasiado flúor mientras crecía. Otras aparecen después de los frenos, donde la placa se quedó alrededor de un bracket.",
               "El blanqueamiento puede hacer que una mancha se note más, porque el esmalte de alrededor también se aclara. Miramos con usted antes de que nadie venda un tratamiento. A veces el plan correcto es observar, barnizar o cubrir la mancha con adhesión."],
              care=("/care/cosmetic/white-spots/", "/es/cuidado/estetica/manchas-blancas/")),
        ],
    },
    {
        "slug": "orthodontics", "es": "ortodoncia",
        "title": ("Orthodontics", "Ortodoncia"),
        "card": ("Aligners, braces, and the retainer after.", "Alineadores, frenos y el retenedor después."),
        "intro": ("A bite is more than the front teeth you see in a photo.",
                  "Una mordida es más que los dientes de adelante que se ven en una foto."),
        "topics": [
            T("aligners", "alineadores", "Aligners and braces", "Alineadores y frenos",
              "What is different, in practice.", "Qué es distinto, en la práctica.",
              ["Aligner braces are a set of clear trays you change on a schedule. They are hard to see, and you take them out to eat. They need many hours a day in the mouth or the teeth simply do not move.",
               "Braces stay on. They can steer teeth that trays struggle with, including some bites that are deep or crossed. After an exam we will tell you which one is honest for your mouth. A short “front teeth only” plan is sometimes possible and sometimes a disappointment. We will not put a month-count on it until we have seen you."],
              ["Los alineadores son un juego de férulas transparentes que se cambian según un calendario. Se ven poco, y se quitan para comer. Necesitan muchas horas al día en la boca, o los dientes simplemente no se mueven.",
               "Los frenos se quedan puestos. Pueden guiar dientes con los que las férulas batallan, incluso algunas mordidas profundas o cruzadas. Después de un examen le diremos cuál es honesto para su boca. Un plan corto de “solo los dientes de adelante” a veces es posible y a veces es una decepción. No le pondremos una cantidad de meses hasta haberlo visto."],
              care=("/care/orthodontics/aligners/", "/es/cuidado/ortodoncia/alineadores/")),
            T("retainers", "retenedores", "Retainers", "Retenedores",
              "The part after the straightening.", "La parte de después de alinear.",
              ["Teeth remember where they were. A retainer holds the result. Some are clear trays worn at night. Some are a thin wire glued behind the front teeth.",
               "If a retainer breaks or stops fitting, call. Waiting lets the teeth drift, and the drift is harder to undo than the repair of the retainer. The braces sheet under Aftercare covers the everyday care of brackets."],
              ["Los dientes recuerdan dónde estaban. Un retenedor sostiene el resultado. Algunos son férulas transparentes para la noche. Otros son un alambre delgado pegado detrás de los dientes de adelante.",
               "Si un retenedor se rompe o deja de ajustar, llame. Esperar deja que los dientes se muevan, y ese movimiento es más difícil de deshacer que la reparación del retenedor. La hoja de frenos en Cuidados posteriores cubre el cuidado diario de los brackets."],
              care=("/care/orthodontics/braces/", "/es/cuidado/ortodoncia/frenos/")),
        ],
    },
]


def Em(slug, es, title_en, title_es, card_en, card_es, paras_en, paras_es, bullets_en, bullets_es, more=None):
    return {
        "slug": slug, "es": es,
        "title": (title_en, title_es), "card": (card_en, card_es),
        "paras": (paras_en, paras_es), "bullets": (bullets_en, bullets_es), "more": more,
    }


EMERGENCIES = [
    Em("toothache", "dolor-de-muela", "Toothache", "Dolor de muela",
       "Rinse, floss, and call. Do not put aspirin on the gum.", "Enjuague, use hilo y llame. No ponga aspirina en la encía.",
       ["A toothache can be a cavity, a cracked tooth, or a gum problem. The phone cannot tell which."],
       ["Un dolor de muela puede ser una caries, un diente fracturado o un problema de encía. Por teléfono no se puede saber cuál."],
       ["Rinse with warm water.", "Gently floss to clear trapped food. Do not force it.", "A cold compress on the cheek can ease swelling.", "Do not put aspirin or any other pill against the gum or the tooth.", "Call us. A pain reliever from the pharmacy may help until then, if it is a medicine that is already safe for you. Follow the package."],
       ["Enjuáguese con agua tibia.", "Use hilo con suavidad para sacar comida atrapada. No fuerce.", "Una compresa fría en la mejilla puede calmar la hinchazón.", "No ponga aspirina ni otra pastilla contra la encía o el diente.", "Llámenos. Un analgésico de la farmacia puede ayudar hasta entonces, si es un medicamento que ya es seguro para usted. Siga el empaque."]),
    Em("knocked-out-tooth", "diente-avulsionado", "Knocked-out tooth", "Diente avulsionado",
       "For a permanent tooth, minutes matter.", "En un diente permanente, los minutos importan.",
       ["A tooth that has been knocked completely out of the socket is an emergency. A baby tooth is handled differently from an adult tooth."],
       ["Un diente que salió por completo de su alvéolo es una emergencia. Un diente de leche se maneja distinto de un diente de adulto."],
       ["Pick the tooth up by the crown, the part you chew with, not by the root.", "If it is dirty, rinse it briefly with milk or saline. Do not scrub, and do not use soap.", "If it is a permanent tooth and the person is calm, you may try to slip it back into the socket and have them bite gently on gauze.", "If you cannot replace it, keep it in milk, or in the person’s cheek only if they will not swallow it. Come in right away.", "Do not put a baby tooth back in the socket. Call us."],
       ["Tome el diente por la corona, la parte con la que se mastica, no por la raíz.", "Si está sucio, enjuáguelo un momento con leche o suero. No lo frote y no use jabón.", "Si es un diente permanente y la persona está tranquila, puede intentar colocarlo de nuevo en el alvéolo y pedir que muerda con suavidad una gasa.", "Si no puede reponerlo, guárdelo en leche, o en la mejilla de la persona solo si no va a tragarlo. Venga de inmediato.", "No vuelva a colocar un diente de leche. Llámenos."]),
    Em("broken-tooth", "diente-roto", "Broken or chipped tooth", "Diente roto o astillado",
       "Save the piece and call.", "Guarde el pedazo y llame.",
       ["A broken tooth is usually saved. What we do depends on how deep the break is."],
       ["Un diente roto por lo general se conserva. Lo que hacemos depende de qué tan profunda es la rotura."],
       ["Rinse with warm water.", "Save any pieces you can find.", "A cold compress on the outside of the face limits swelling.", "Avoid chewing on that side.", "Dental wax from a pharmacy can cover a sharp edge until we see you.", "Call us the same day if it hurts, if the break is large, or if the edge is cutting you."],
       ["Enjuáguese con agua tibia.", "Guarde cualquier pedazo que encuentre.", "Una compresa fría por fuera de la cara limita la hinchazón.", "Evite masticar de ese lado.", "La cera dental de la farmacia puede cubrir un borde filoso hasta que lo veamos.", "Llámenos el mismo día si duele, si la rotura es grande o si el borde lo está cortando."]),
    Em("swelling", "hinchazon", "Swelling", "Hinchazón",
       "Swelling of the face needs a call the same day.", "La hinchazón de la cara necesita una llamada el mismo día.",
       ["Swelling can mean an infection. Some swelling can wait until the office opens. Some cannot."],
       ["La hinchazón puede significar una infección. Alguna hinchazón puede esperar a que abra la oficina. Otra no."],
       ["Call us the same day.", "A cold compress on the outside of the cheek may feel better. Do not use heat unless we have told you to.", "Note whether you have a fever or the swelling is spreading.", "If the swelling makes it hard to breathe, swallow, or open the eye, use the red-flag line and do not wait for the office."],
       ["Llámenos el mismo día.", "Una compresa fría por fuera de la mejilla puede sentirse mejor. No use calor salvo que se lo hayamos dicho.", "Note si tiene fiebre o si la hinchazón se está extendiendo.", "Si la hinchazón dificulta respirar, tragar o abrir el ojo, use la línea de alarma y no espere a la oficina."]),
    Em("bleeding", "sangrado", "Bleeding after an extraction", "Sangrado después de una extracción",
       "Pressure, and what is normal.", "Presión, y qué es normal.",
       ["A little oozing and pink saliva are common for a day. Bleeding that will not slow is not."],
       ["Un poco de rezumado y saliva rosada son comunes durante un día. Un sangrado que no disminuye no lo es."],
       ["Fold clean gauze, place it on the spot, and bite with steady pressure for about 30 minutes. Sit up.", "Avoid hard rinsing, spitting, straws, smoking, and hard exercise today.", "If bleeding will not slow after you have held pressure, call us.", "The printed extraction sheet is linked below."],
       ["Doble una gasa limpia, colóquela en el lugar y muerda con presión constante unos 30 minutos. Siéntese erguido.", "Evite hoy los enjuagues fuertes, escupir, los popotes, fumar y el ejercicio fuerte.", "Si el sangrado no disminuye después de mantener la presión, llámenos.", "La hoja impresa de la extracción está enlazada abajo."],
       more=("/learn/after-your-visit/extractions/", "/es/aprender/despues-de-su-visita/extracciones/", "Extraction instructions", "Instrucciones de extracción")),
    Em("lost-crown", "corona-o-empaste", "Lost filling or crown", "Empaste o corona sueltos",
       "Save the crown. Do not use household glue.", "Guarde la corona. No use pegamento de casa.",
       ["A lost crown or filling leaves the tooth sensitive and easy to break further. We can usually see you for a short visit."],
       ["Una corona o un empaste que se sale deja el diente sensible y fácil de romperse más. Por lo general podemos verlo en una visita corta."],
       ["Save the crown if you have it.", "Do not glue it with household glue, including super glue.", "A temporary dental cement from a pharmacy can cover a sensitive spot until we see you. Follow that product’s label.", "Avoid chewing on the tooth.", "Call us."],
       ["Guarde la corona si la tiene.", "No la pegue con pegamento de casa, ni con super glue.", "Un cemento dental temporal de la farmacia puede cubrir un punto sensible hasta que lo veamos. Siga la etiqueta de ese producto.", "Evite masticar sobre ese diente.", "Llámenos."]),
    Em("braces-wire", "alambre-de-frenos", "Braces wire", "Alambre de frenos",
       "Wax first. Call us for the rest.", "Primero la cera. Llámenos para lo demás.",
       ["A poking wire is miserable and it is usually a small repair. Please do not cut the wire unless we have shown you how."],
       ["Un alambre que pica es muy molesto y por lo general es una reparación pequeña. Por favor no corte el alambre salvo que le hayamos mostrado cómo."],
       ["Dry the spot and press a pea-sized piece of orthodontic wax over the end that is poking.", "If a bracket has come off, save it and call.", "Do not cut the wire.", "Call the office so we can tuck it or replace it."],
       ["Seque el lugar y presione un pedacito de cera de ortodoncia, del tamaño de un chícharo, sobre la punta que pica.", "Si un bracket se soltó, guárdelo y llame.", "No corte el alambre.", "Llame a la oficina para que lo acomodemos o lo cambiemos."]),
    Em("jaw-injury", "lesion-de-mandibula", "Jaw injury", "Lesión de la mandíbula",
       "Do not force the jaw back into place.", "No fuerce la mandíbula de vuelta a su lugar.",
       ["A blow to the jaw, a jaw that will not close, or teeth that suddenly hit differently needs an exam."],
       ["Un golpe en la mandíbula, una mandíbula que no cierra, o dientes que de pronto muerden distinto, necesita un examen."],
       ["Do not try to force the jaw back into place.", "Support the jaw and use a cold compress.", "Call us.", "If the injury is major, if teeth were knocked out along with the blow, or if breathing is hard, go to the ER."],
       ["No intente forzar la mandíbula de vuelta a su lugar.", "Sostenga la mandíbula y use una compresa fría.", "Llámenos.", "Si la lesión es grave, si salieron dientes con el golpe, o si cuesta respirar, vaya a urgencias."]),
]


def Po(slug, es, group, title_en, title_es, status_en, status_es, soon=False, paras=None, pdfs=None):
    return {
        "slug": slug, "es": es, "group": group,
        "title": (title_en, title_es),
        "status": (status_en, status_es),
        "soon": soon,
        "paras": paras or ((), ()),
        "pdfs": pdfs or [],
    }


_SHEET = (
    ["This is our printed sheet. Follow it, and call us if you are worried or if something on the sheet does not match what you were told."],
    ["Esta es nuestra hoja impresa. Sígalo, y llámenos si está preocupado o si algo en la hoja no coincide con lo que le dijeron."],
)

POSTOP = [
    Po("extractions", "extracciones", "surgery", "Extractions", "Extracciones", "After the visit", "Después de la visita",
       paras=(
           ["Eat softer foods for the first day. After that, listen to your body."],
           ["Coma alimentos más suaves el primer día. Después, escuche a su cuerpo."],
       ),
       pdfs=[("ExtractionPostOpInstructionsSpanish.pdf", "Extraction instructions (español)", "Instrucciones de extracción (español)")]),
    Po("wisdom-teeth", "muelas-del-juicio", "surgery", "Wisdom teeth", "Muelas del juicio", "After the visit", "Después de la visita",
       paras=(
           ["Eat softer foods for the first day. After that, listen to your body.",
            "After lower wisdom teeth, avoid hard chewing and anything that could hit your jaw for 4 to 6 weeks."],
           ["Coma alimentos más suaves el primer día. Después, escuche a su cuerpo.",
            "Después de las muelas del juicio inferiores, evite masticar cosas duras y cualquier golpe en la mandíbula durante 4 a 6 semanas."],
       )),
    Po("fillings", "empastes", "restore", "After a filling", "Después de un empaste", "After the visit", "Después de la visita",
       paras=(
           ["After a filling, the tooth can feel different for a few days. Call us if something worries you."],
           ["Después de un empaste, el diente puede sentirse distinto por unos días. Llámenos si algo le preocupa."],
       )),
    Po("root-canals", "endodoncia", "restore", "Root canals", "Endodoncia", "Call us with any questions.", "Llámenos si tiene alguna pregunta.", soon=True),
    Po("crowns", "coronas", "restore", "Crowns and temporaries", "Coronas y provisionales", "Call us with any questions.", "Llámenos si tiene alguna pregunta.", soon=True),
    Po("implants", "implantes", "restore", "Implants and bone grafts", "Implantes e injertos de hueso", "After the visit", "Después de la visita",
       paras=(
           ["Take it really easy the first day, then avoid chewing on that area for about a week while the gums heal."],
           ["Tome las cosas con mucha calma el primer día. Después, durante aproximadamente una semana, trate de no masticar en esa parte de la boca mientras sanan las encías."],
       )),
    Po("deep-cleaning", "limpieza-profunda", "gums", "Deep cleaning", "Limpieza profunda", "SCRP / perio sheet", "Hoja de periodoncia",
       paras=_SHEET, pdfs=[("PerioPostOpInstuctions.pdf", "Deep cleaning instructions", "Instrucciones de limpieza profunda")]),
    Po("new-dentures", "dentaduras-nuevas", "dentures", "New and immediate dentures", "Dentaduras nuevas e inmediatas", "Call us with any questions.", "Llámenos si tiene alguna pregunta.", soon=True),
    Po("denture-cleaning", "limpieza-de-dentadura", "dentures", "Denture cleaning", "Limpieza de la dentadura", "Printed sheet", "Hoja impresa",
       paras=_SHEET, pdfs=[("DentureCleaning.pdf", "Denture cleaning", "Limpieza de la dentadura")]),
    Po("veneers", "carillas", "cosmetic", "Veneers and bonding", "Carillas y adhesión", "Call us with any questions.", "Llámenos si tiene alguna pregunta.", soon=True),
    Po("whitening", "blanqueamiento", "cosmetic", "Take-home whitening", "Blanqueamiento para la casa", "Printed sheet", "Hoja impresa",
       paras=_SHEET, pdfs=[("TakeHomeBleachingInstructions.pdf", "Take-home bleaching instructions", "Instrucciones de blanqueamiento para la casa")]),
    Po("braces", "frenos", "ortho", "Braces", "Frenos", "Printed sheet", "Hoja impresa",
       paras=_SHEET, pdfs=[("AboutYourBraces.pdf", "About your braces", "Acerca de sus frenos")]),
    Po("night-guards", "protectores", "ortho", "Night guards", "Protectores nocturnos", "Call us with any questions.", "Llámenos si tiene alguna pregunta.", soon=True),
    Po("sealants", "selladores", "kids", "Sealants and fluoride", "Selladores y flúor", "Call us with any questions.", "Llámenos si tiene alguna pregunta.", soon=True),
]

# Imported by the pay page without a circular import of the constant's value at function time.
PAYMENT_URL = "https://secure.cpteller.com/terminal/portal/?op=1hR6iz21BJHF"

def _wrap(title_en, title_es, desc_en, desc_es):
    def decorator(fn):
        def render(ctx):
            ctx.page_title = title_en if ctx.lang == "en" else title_es
            return fn(ctx)
        render.titles = ({"en": title_en, "es": title_es}, {"en": desc_en, "es": desc_es})
        return render
    return decorator


def P(en, es, section_id, render, crumbs_en, crumbs_es, forms=False, payment=False, form_file=None, prototype=False, noindex=False, ask=False, schedule=False):
    titles, descs = render.titles
    return page(en, es, section_id, titles, descs, {"en": crumbs_en, "es": crumbs_es}, render=render, forms=forms, payment=payment, form_file=form_file, prototype=prototype, noindex=noindex, ask=ask, schedule=schedule)


def render_tools(ctx):
    en = ctx.lang == "en"
    intro = "Request a visit, send a form, pay a bill, or ask the office." if en else "Pida una visita, envíe un formulario, pague una cuenta o pregunte a la oficina."
    label = "Patient tools" if en else "Herramientas para pacientes"
    nodes = {node["en"]: node for node in nav_by_label("Patient tools")["children"]}

    # Short lines under each row. Wording follows the destination page.
    descriptions = {
        "Request a new patient appointment": (
            "Chat with our office to secure a time.",
            "Chatee con nuestra oficina para asegurar una hora.",
        ),
        "New patient form": (
            "Fill this out before your first visit.",
            "Llene esto antes de su primera visita.",
        ),
        "Membership plan": (
            "For patients without dental insurance.",
            "Para pacientes sin seguro dental.",
        ),
        "Modify an appointment": (
            "Tell us what to change.",
            "Díganos qué hay que cambiar.",
        ),
        "Make a payment": (
            "Pay on our secure card page.",
            "Pague en nuestra página segura de tarjetas.",
        ),
        "Chat with our office": (
            "General questions only.",
            "Solo preguntas generales.",
        ),
        "Start a teledental visit": (
            "For urgent dental concerns. Not for routine visits.",
            "Para problemas dentales urgentes. No es para visitas de rutina.",
        ),
        "Emergency help": (
            "General steps, and how to call the office.",
            "Pasos generales, y cómo llamar a la oficina.",
        ),
    }

    def link(key, primary=False):
        node = nodes[key]
        text = node["en"] if en else node["es"]
        desc = descriptions[key][0 if en else 1]
        inner = (
            f'<span class="about-nav-label">{e(text)}</span>'
            f'<span class="about-nav-desc">{e(desc)}</span>'
        )
        classes = "about-nav-link is-primary" if primary else "about-nav-link"
        if node.get("action") == "office-chat":
            return f'<button type="button" class="{classes}" data-open-office-chat>{inner}</button>'
        url = node["en_url"] if en else node["es_url"]
        return f'<a class="{classes}" href="{ctx.a(url)}">{inner}</a>'

    def group(heading, keys, primary=None):
        items = "".join(link(key, primary=(key == primary)) for key in keys)
        return f'<div class="tool-group"><h2>{e(heading)}</h2>{items}</div>'

    if en:
        new_h, old_h, any_h = "New patients", "Already a patient", "Any time"
    else:
        new_h, old_h, any_h = "Pacientes nuevos", "Si ya es paciente", "En cualquier momento"
    sheet = (
        f'<nav class="about-nav" aria-label="{e(label)}">'
        f'<div class="tool-groups">'
        f'{group(new_h, ["Request a new patient appointment", "New patient form", "Membership plan"], "Request a new patient appointment")}'
        f'{group(old_h, ["Modify an appointment", "Make a payment"])}'
        f'{group(any_h, ["Chat with our office", "Start a teledental visit", "Emergency help"])}'
        f'</div></nav>'
    )
    return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(intro)}</div>{sheet}')


def render_np_prototype(ctx):
    if ctx.lang != "en":
        return section(
            '<div class="prose"><h1>Vista previa en inglés</h1>'
            '<p>Esta vista previa del formulario de paciente nuevo está solo en inglés por ahora.</p>'
            f'<p><a class="btn" href="{ctx.a("/forms/new-patient-prototype/")}">Open the English preview</a></p></div>'
        )
    logo = ctx.a("/assets/logo.png")
    return section(
        f'<div class="np-app" id="np-app" data-logo="{logo}">'
        '<p class="np-warn">Preview: do not enter real patient information</p>'
        '<div class="np-split">'
        '<div class="np-left">'
        '<p class="np-progress" id="np-progress" aria-live="polite"></p>'
        '<div id="np-done"></div>'
        '<div id="np-current" aria-live="polite"></div>'
        '<div class="np-nav">'
        '<button type="button" class="btn secondary hit" id="np-back">Back</button>'
        '<button type="button" class="btn hit" id="np-next">Next</button>'
        '</div>'
        '<p class="np-result" id="np-result" hidden>Prototype only. Nothing was sent.</p>'
        '</div>'
        '<aside class="np-side">'
        '<button type="button" class="btn secondary hit np-preview-open" id="np-open">Preview form</button>'
        '<div class="np-thumb" id="np-thumb" tabindex="0" role="button" aria-label="Enlarge the form preview"></div>'
        '</aside></div>'
        '<dialog class="np-sheet" id="np-sheet" aria-labelledby="np-sheet-title">'
        '<div class="np-sheet-bar"><h2 id="np-sheet-title">Form preview</h2>'
        '<button type="button" class="btn secondary hit" id="np-close">Close</button></div>'
        '<div id="np-sheet-host"></div></dialog></div>'
    )


def build_pages():
    pages = []

    def add_simple(en, es, section_id, ten, tes, den, des, cen, ces, fn, **kw):
        wrapped = _wrap(ten, tes, den, des)(fn)
        pages.append(P(en, es, section_id, wrapped, cen, ces, **kw))

    add_simple("/cosmetic/", "/es/cosmetic/", "care",
               "Before and after photos", "Fotos de antes y después",
               "Real results from our own dentists, and an honest talk about what is realistic.",
               "Resultados reales de nuestros propios dentistas, y una conversación honesta sobre lo que es realista.",
               [("Services we provide", "/services/")], [("Servicios que ofrecemos", "/es/servicios/")], render_cosmetic)
    add_simple("/forms/new-patient-prototype/", "/es/formularios/prototipo-paciente-nuevo/", "tools",
               "New patient form (preview)", "Vista previa en inglés",
               "An English preview of a new patient form. Nothing you type is sent.",
               "Una vista previa en inglés. Nada de lo que escriba se envía.",
               [("Patient tools", "/tools/")], [("Herramientas", "/es/herramientas/")],
               render_np_prototype, prototype=True)
    add_simple("/", "/es/", "home",
               "Cascade Family Dental · Payson, Spanish Fork & Springville",
               "Cascade Family Dental · Payson, Spanish Fork y Springville",
               "Family dentistry in Payson, Spanish Fork, and Springville, Utah. Personalized care, explained in plain words.",
               "Odontología familiar en Payson, Spanish Fork y Springville, Utah. Un cuidado personal, explicado con palabras claras.",
               [], [], render_home)
    add_simple("/message/done/", "/es/mensaje/listo/", "home",
               "Message sent", "Mensaje enviado",
               "Your message was emailed to the office. We answer during business hours.",
               "Su mensaje se envió por correo a la oficina. Respondemos en el horario de atención.",
               [], [], render_message_thanks)

    add_simple("/emergency/", "/es/emergencia/", "emergency",
               "Emergency help", "Ayuda de emergencia",
               "General steps for a toothache, a knocked-out tooth, swelling, and other dental urgencies.",
               "Pasos generales para un dolor de muela, un diente avulsionado, hinchazón y otras urgencias dentales.",
               [], [], render_emergency_hub)
    for item in EMERGENCIES:
        fn = _wrap(item["title"][0], item["title"][1], item["card"][0], item["card"][1])(render_emergency(item))
        pages.append(P(
            f'/emergency/{item["slug"]}/', f'/es/emergencia/{item["es"]}/', "emergency", fn,
            [("Emergency help", "/emergency/")], [("Ayuda de emergencia", "/es/emergencia/")],
        ))
    add_simple("/emergency/after-hours/", "/es/emergencia/fuera-de-horario/", "emergency",
               "After hours", "Fuera de horario",
               "Who to call when the office is closed.",
               "A quién llamar cuando la oficina está cerrada.",
               [("Emergency help", "/emergency/")], [("Ayuda de emergencia", "/es/emergencia/")], render_after_hours)

    add_simple("/contact/", "/es/contacto/", "contact",
               "Contact and hours", "Contacto y horarios",
               "Addresses, phones, and hours for Payson, Spanish Fork, and Springville.",
               "Direcciones, teléfonos y horario de Payson, Spanish Fork y Springville.",
               [], [], render_contact)
    for office in OFFICES:
        fn = _wrap(office["name"], office["name"], f'{office["name"]} office of Cascade Family Dental.', f'Oficina de {office["name"]} de Cascade Family Dental.')(render_office(office))
        pages.append(P(
            f'/contact/{office["id"]}/', f'/es/contacto/{office["id"]}/', "contact", fn,
            [("Contact and hours", "/contact/")], [("Contacto y horarios", "/es/contacto/")],
        ))

    add_simple("/pay/", "/es/pagar/", "pay",
               "Make a payment", "Hacer un pago",
               "Pay a Cascade Family Dental bill on the secure card page.",
               "Pague una cuenta de Cascade Family Dental en la página segura de tarjetas.",
               [], [], render_pay, payment=True)

    add_simple("/visit/chat/book/", "/es/visita/chat/reservar/", "visit",
               "Request a new patient appointment", "Solicitar una cita de paciente nuevo",
               "Request a new patient appointment. If live chat is offline, call the office.",
               "Solicite una cita de paciente nuevo. Si el chat en vivo no está disponible, llame a la oficina.",
               [("Patient tools", "/tools/")], [("Herramientas para pacientes", "/es/herramientas/")],
               render_emma_book)
    add_simple("/chat/", "/es/chat/", "tools",
               "Chat with our office", "Chatea con nuestra oficina",
               "General questions for Cascade Family Dental.",
               "Preguntas generales para Cascade Family Dental.",
               [("Patient tools", "/tools/")], [("Herramientas para pacientes", "/es/herramientas/")],
               render_office_chat_page)
    add_simple("/visit/chat/change/", "/es/visita/chat/cambiar/", "visit",
               "Modify an appointment", "Modificar una cita",
               "Ask to modify a visit. We verify your identity by code to your phone or your email.",
               "Pida modificar una visita. Verificamos su identidad mediante un código enviado a su teléfono o correo electrónico.",
               [("Patient tools", "/tools/")], [("Herramientas para pacientes", "/es/herramientas/")],
               render_emma_change)
    add_simple("/visit/forms/", "/es/visita/formularios/", "visit",
               "New patient form", "Formulario para pacientes nuevos",
               "New-patient and membership forms. They are emailed to the office.",
               "Formularios de paciente nuevo y de membresía. Se envían por correo a la oficina.",
               [("Patient tools", "/tools/")], [("Herramientas para pacientes", "/es/herramientas/")], render_forms_hub, forms=True)
    add_simple("/patients/ask/", "/es/pacientes/preguntar/", "visit",
               "Ask a question", "Hacer una pregunta",
               "Questions about appointments, forms, bills, and your care. Choose new or existing, or call.",
               "Preguntas sobre citas, formularios, facturas y su cuidado. Elija paciente nuevo o actual, o llame.",
               [("Patient tools", "/tools/")], [("Herramientas para pacientes", "/es/herramientas/")], render_ask, ask=True)

    def wrapped_form(ten, tes, den, des, renderer):
        return _wrap(ten, tes, den, des)(lambda ctx: f'<section class="section"><div class="wrap">{renderer(ctx)}</div></section>')

    pages.append(P(
        "/visit/forms/new-patient/", "/es/visita/formularios/paciente-nuevo/", "visit",
        wrapped_form("New patient form", "Formulario de paciente nuevo",
                     "Referral, your information, office policies, and a health history.",
                     "Remisión, sus datos, las políticas y la historia de salud.",
                     intake_forms.render_new_patient),
        [("Your Visit", "/visit/"), ("New patient form", "/visit/forms/new-patient/")],
        [("Su visita", "/es/visita/"), ("Formulario para pacientes nuevos", "/es/visita/formularios/paciente-nuevo/")],
        forms=True,
    ))

    def section_pointer(anchor):
        def _render(ctx):
            url = "/visit/forms/new-patient/" if ctx.lang == "en" else "/es/visita/formularios/paciente-nuevo/"
            text = "This section is part of the new-patient form." if ctx.lang == "en" else "Esta sección es parte del formulario de paciente nuevo."
            link = "Open the form" if ctx.lang == "en" else "Abrir el formulario"
            return section(f'<div class="prose"><h1>{e(ctx.page_title)}</h1>{p(text)}<p><a class="btn gold" href="{ctx.a(url)}{anchor}">{e(link)}</a></p></div>')
        return _render

    pages.append(P(
        "/visit/forms/new-patient/commitment/", "/es/visita/formularios/paciente-nuevo/compromiso/", "visit",
        _wrap("Our commitment", "Políticas de oficina",
              "The policies are part of the new-patient form.",
              "Las políticas son parte del formulario de paciente nuevo.")(section_pointer("#policies")),
        [("Your Visit", "/visit/"), ("New patient form", "/visit/forms/new-patient/")],
        [("Su visita", "/es/visita/"), ("Formulario para pacientes nuevos", "/es/visita/formularios/paciente-nuevo/")],
        forms=True,
    ))
    pages.append(P(
        "/visit/forms/new-patient/health/", "/es/visita/formularios/paciente-nuevo/historia/", "visit",
        _wrap("Health history", "Historia de salud",
              "The health history is part of the new-patient form.",
              "La historia de salud es parte del formulario de paciente nuevo.")(section_pointer("#health")),
        [("Your Visit", "/visit/"), ("New patient form", "/visit/forms/new-patient/")],
        [("Su visita", "/es/visita/"), ("Formulario para pacientes nuevos", "/es/visita/formularios/paciente-nuevo/")],
        forms=True,
    ))
    pages.append(P(
        "/visit/forms/new-patient/done/", "/es/visita/formularios/paciente-nuevo/listo/", "visit",
        _wrap("New-patient form sent", "Formulario de paciente nuevo enviado",
              "Your new-patient form was emailed to the office.",
              "Su formulario de paciente nuevo se envió a la oficina.")(intake_forms.render_thanks),
        [("Your Visit", "/visit/"), ("New patient form", "/visit/forms/new-patient/")],
        [("Su visita", "/es/visita/"), ("Formulario para pacientes nuevos", "/es/visita/formularios/paciente-nuevo/")],
    ))
    pages.append(P(
        "/visit/forms/membership/", "/es/visita/formularios/membresia/", "visit",
        wrapped_form("Membership plan", "Plan de membresía",
                     "The membership form for a household that does not have dental insurance. Call for current terms.",
                     "El formulario de membresía para una familia sin seguro dental. Llame para las condiciones vigentes.",
                     render_emma_membership),
        [("Your Visit", "/visit/"), ("New patient form", "/visit/forms/new-patient/")],
        [("Su visita", "/es/visita/"), ("Formulario para pacientes nuevos", "/es/visita/formularios/paciente-nuevo/")],
        forms=True,
    ))
    pages.append(P(
        "/visit/forms/membership/done/", "/es/visita/formularios/membresia/listo/", "visit",
        _wrap("Membership form sent", "Formulario de membresía enviado",
              "Your membership form was emailed to the office.",
              "Su formulario de membresía se envió a la oficina.")(intake_forms.render_thanks),
        [("Your Visit", "/visit/"), ("New patient form", "/visit/forms/new-patient/")],
        [("Su visita", "/es/visita/"), ("Formulario para pacientes nuevos", "/es/visita/formularios/paciente-nuevo/")],
    ))
    add_simple("/visit/video-visits/", "/es/visita/consulta-por-video/", "visit",
               "Cascade Teledental", "Cascade Teledental",
               "Cascade Teledental is for urgent dental concerns during office hours. Not for routine visits.",
               "Cascade Teledental es para problemas dentales urgentes en el horario de la oficina. No es para visitas de rutina.",
               [("Patient tools", "/tools/")], [("Herramientas para pacientes", "/es/herramientas/")], render_video)
    add_simple("/visit/comfort/", "/es/visita/comodidad/", "about",
               "How we are different", "Qué nos hace diferentes",
               "Comfort, value, and excellence.",
               "Comodidad, valor y excelencia.",
               [("About us", "/about/")], [("Sobre nosotros", "/es/nosotros/")], render_comfort)
    add_simple("/about/our-promise/", "/es/nosotros/nuestra-promesa/", "about",
               "Our promise", "Nuestra promesa",
               "The promises Cascade Family Dental makes to every family.",
               "Las promesas que Cascade Family Dental hace a cada familia.",
               [("About us", "/about/")], [("Sobre nosotros", "/es/nosotros/")], render_promise)
    add_simple("/visit/sedation/", "/es/visita/sedacion/", "visit",
               "If you are nervous", "Si está nervioso",
               "Nitrous oxide and how Cascade talks about sedation.",
               "Óxido nitroso y cómo Cascade habla de la sedación.",
               [("Patient tools", "/tools/")], [("Herramientas para pacientes", "/es/herramientas/")], render_sedation)

    for group in CARE:
        for topic in group["topics"]:
            fn = _wrap(topic["title"][0], topic["title"][1], topic["card"][0], topic["card"][1])(render_topic(group, topic, "care"))
            pages.append(P(
                f'/care/{group["slug"]}/{topic["slug"]}/',
                f'/es/cuidado/{group["es"]}/{topic["es"]}/',
                "care", fn,
                [("Services we provide", "/services/")],
                [("Servicios que ofrecemos", "/es/servicios/")],
            ))
    short_pages = [
        ("/care/adult-braces/", "/es/cuidado/frenos-adultos/",
         "Adult 6-month braces", "Frenos para adultos de 6 meses",
         "A shorter braces plan some adults ask about. Any timeline depends on an exam.",
         "Un plan de frenos más corto que algunos adultos piden. Cualquier plazo depende de un examen.",
         (["Adult 6-month braces are a shorter plan some adults ask about, often for the front teeth. Any timeline depends on an exam."],
          ["Los frenos para adultos de 6 meses son un plan más corto que algunos adultos piden, a menudo para los dientes de adelante. Cualquier plazo depende de un examen."])),
        ("/care/cosmetic-dentistry/", "/es/cuidado/odontologia-cosmetica/",
         "Cosmetic dentistry", "Odontología cosmética",
         "Care that changes how teeth look, kept separate from treatment you need for health.",
         "Cuidado que cambia cómo se ven los dientes, aparte del tratamiento que usted necesita por salud.",
         (["Cosmetic dentistry changes how teeth look, such as whitening, veneers, or bonding. It is separate from treatment you need for health."],
          ["La odontología cosmética cambia cómo se ven los dientes, como el blanqueamiento, las carillas o la adhesión. Es aparte del tratamiento que usted necesita por salud."])),
        ("/care/laser/", "/es/cuidado/laser/",
         "Laser treatments", "Tratamientos con láser",
         "Ask the office about laser treatments.",
         "Pregunte en la oficina por los tratamientos con láser.",
         (["Ask the office about laser treatments. After we see you, we will explain what a visit would involve."],
          ["Pregunte en la oficina por los tratamientos con láser. Después de verlo, le explicaremos en qué consistiría una visita."])),
        ("/care/migraine-tmj/", "/es/cuidado/migranas-y-atm/",
         "Migraine and TMJ treatment", "Tratamiento de migrañas y de la ATM",
         "Ask the office about migraine and TMJ treatment.",
         "Pregunte en la oficina por el tratamiento de migrañas y de la ATM.",
         (["Ask the office about migraine and TMJ treatment. We will explain what we can look at after an exam."],
          ["Pregunte en la oficina por el tratamiento de migrañas y de la ATM. Le explicaremos qué podemos revisar después de un examen."])),
        ("/care/restorative-procedures/", "/es/cuidado/procedimientos-restaurativos/",
         "Restorative procedures", "Procedimientos restaurativos",
         "Repairs that keep a tooth, such as a filling, a crown, or a root canal.",
         "Reparaciones para conservar un diente, como un empaste, una corona o un tratamiento de conducto.",
         (["Restorative procedures repair a tooth so you can keep it, such as a filling, a crown, or a root canal. We start with the smallest repair that will hold."],
          ["Los procedimientos restaurativos reparan un diente para que usted pueda conservarlo, como un empaste, una corona o un tratamiento de conducto. Empezamos por la reparación más pequeña que vaya a durar."])),
        ("/care/sleep-apnea/", "/es/cuidado/apnea-del-sueno/",
         "Sleep apnea and sleep study", "Apnea del sueño y estudio del sueño",
         "Ask the office about sleep apnea and a sleep study.",
         "Pregunte en la oficina por la apnea del sueño y el estudio del sueño.",
         (["Ask the office about sleep apnea and a sleep study. We will explain the next step after we see you."],
          ["Pregunte en la oficina por la apnea del sueño y el estudio del sueño. Le explicaremos el siguiente paso después de verlo."])),
    ]
    for en, es, ten, tes, den, des, paragraphs in short_pages:
        add_simple(en, es, "care", ten, tes, den, des,
                   [("Services we provide", "/services/")], [("Servicios que ofrecemos", "/es/servicios/")], render_short(paragraphs))
    add_simple(
        "/care/gums/gum-lift/", "/es/cuidado/encias/contorno/", "care",
        "Gum lift", "Contorno de encía",
        "Gum contouring is offered. We look at the smile and explain the change before you choose.",
        "Ofrecemos el contorno de encía. Miramos la sonrisa y explicamos el cambio antes de que usted elija.",
        [("Services we provide", "/services/")], [("Servicios que ofrecemos", "/es/servicios/")],
        render_short((
            ["We offer gum contouring. At a visit we look at how the gums frame the teeth and explain what a change would involve. There is no promise of a particular shape."],
            ["Ofrecemos el contorno de encía. En una visita miramos cómo las encías enmarcan los dientes y explicamos en qué consistiría un cambio. No prometemos una forma en particular."],
        )),
    )
    add_simple(
        "/tools/", "/es/herramientas/", "tools",
        "Patient tools", "Herramientas para pacientes",
        "Forms, payment, and a request for an appointment.",
        "Formularios, pago y una solicitud de cita.",
        [], [], render_tools,
    )

    add_simple("/services/", "/es/servicios/", "services",
               "Services we provide", "Servicios que ofrecemos",
               "Every dental service Cascade Family Dental provides, each with its own page.",
               "Cada servicio dental que ofrece Cascade Family Dental, cada uno con su página.",
               [], [], render_services_page)
    add_simple("/learn/", "/es/aprender/", "learn",
               "Learn", "Aprender",
               "Plain-language notes from Cascade Family Dental.",
               "Notas en lenguaje claro de Cascade Family Dental.",
               [], [], render_learn_hub)
    add_simple("/learn/after-your-visit/", "/es/aprender/despues-de-su-visita/", "learn",
               "Aftercare", "Cuidados posteriores",
               "Post-operative sheets. Call the office if you are worried.",
               "Hojas postoperatorias. Llame a la oficina si está preocupado.",
               [("Learn", "/learn/")], [("Aprender", "/es/aprender/")], render_postop_hub)
    for item in POSTOP:
        fn = _wrap(
            f'After: {item["title"][0]}', f'Después: {item["title"][1]}',
            f'{item["title"][0]} after a visit. Call the office if you are worried.',
            f'{item["title"][1]} después de una visita. Llame a la oficina si está preocupado.',
        )(render_postop(item))
        pages.append(P(
            f'/learn/after-your-visit/{item["slug"]}/',
            f'/es/aprender/despues-de-su-visita/{item["es"]}/',
            "learn", fn,
            [("Learn", "/learn/"), ("Aftercare", "/learn/after-your-visit/")],
            [("Aprender", "/es/aprender/"), ("Cuidados posteriores", "/es/aprender/despues-de-su-visita/")],
        ))
    for group in LEARN:
        fn = _wrap(group["title"][0], group["title"][1], group["card"][0], group["card"][1])(render_group(group, "learn"))
        pages.append(P(f'/learn/{group["slug"]}/', f'/es/aprender/{group["es"]}/', "learn", fn,
                        [("Learn", "/learn/")], [("Aprender", "/es/aprender/")]))
        for topic in group["topics"]:
            fn = _wrap(topic["title"][0], topic["title"][1], topic["card"][0], topic["card"][1])(render_topic(group, topic, "learn"))
            pages.append(P(
                f'/learn/{group["slug"]}/{topic["slug"]}/',
                f'/es/aprender/{group["es"]}/{topic["es"]}/',
                "learn", fn,
                [("Learn", "/learn/"), (group["title"][0], f'/learn/{group["slug"]}/')],
                [("Aprender", "/es/aprender/"), (group["title"][1], f'/es/aprender/{group["es"]}/')],
            ))
    add_simple("/learn/faq/", "/es/aprender/preguntas/", "learn",
               "Common questions", "Preguntas frecuentes",
               "Insurance, forms, children, Cascade Teledental, and how to pay.",
               "Seguro, formularios, niños, Cascade Teledental y cómo pagar.",
               [("Learn", "/learn/")], [("Aprender", "/es/aprender/")], render_faq)

    add_simple("/cost/", "/es/costos-y-seguros/", "cost",
               "Cost & insurance", "Costos y seguros",
               "Insurance, the membership plan, the Medicare discount, and ways to pay.",
               "Seguro, el plan de membresía, el descuento de Medicare y formas de pagar.",
               [], [], render_cost)
    add_simple("/cost/insurance/", "/es/costos-y-seguros/seguros/", "cost",
               "Insurance", "Seguros",
               "Cascade accepts most dental plans and bills them for you.",
               "Cascade acepta la mayoría de los planes dentales y los factura por usted.",
               [("Cost & insurance", "/cost/")], [("Costos y seguros", "/es/costos-y-seguros/")], render_insurance)
    add_simple("/cost/membership/", "/es/costos-y-seguros/membresia/", "cost",
               "Membership plan", "Plan de membresía",
               "A plan for patients without dental insurance. Call for current terms.",
               "Un plan para pacientes sin seguro dental. Llame para conocer las condiciones vigentes.",
               [("Cost & insurance", "/cost/")], [("Costos y seguros", "/es/costos-y-seguros/")], render_membership)
    add_simple("/cost/medicare/", "/es/costos-y-seguros/medicare/", "cost",
               "Medicare discount plan", "Plan de descuento de Medicare",
               "Ask about a Medicare discount plan. Call for current terms.",
               "Pregunte por un plan de descuento de Medicare. Llame para conocer las condiciones vigentes.",
               [("Cost & insurance", "/cost/")], [("Costos y seguros", "/es/costos-y-seguros/")], render_medicare)
    add_simple("/cost/payment-options/", "/es/costos-y-seguros/formas-de-pago/", "cost",
               "Payment options", "Formas de pago",
               "Cards, CareCredit, cash, and checks.",
               "Tarjetas, CareCredit, efectivo y cheques.",
               [("Cost & insurance", "/cost/")], [("Costos y seguros", "/es/costos-y-seguros/")], render_payment_options)

    add_simple("/about/", "/es/nosotros/", "about",
               "About us", "Sobre nosotros",
               "Cascade Family Dental, founded in Payson in 2008.",
               "Cascade Family Dental, fundada en Payson en 2008.",
               [], [], render_about)
    add_simple("/about/team/", "/es/nosotros/equipo/", "about",
               "Our doctors", "Nuestros doctores",
               "The dentists at each Cascade office.",
               "Los dentistas de cada oficina de Cascade.",
               [("About us", "/about/")], [("Sobre nosotros", "/es/nosotros/")], render_team)
    for item in DOCTORS:
        fn = _wrap(item["name"], item["name"], item["card_en"], item["card_es"])(render_doctor(item))
        pages.append(P(
            f'/about/team/{item["slug"]}/', f'/es/nosotros/equipo/{item["slug"]}/', "about", fn,
            [("About us", "/about/"), ("Our doctors", "/about/team/")],
            [("Sobre nosotros", "/es/nosotros/"), ("Nuestros doctores", "/es/nosotros/equipo/")],
        ))
    add_simple("/about/giving-back/", "/es/nosotros/comunidad/", "about",
               "Giving back", "Comunidad",
               "Community causes Cascade Family Dental has supported.",
               "Causas de la comunidad que Cascade Family Dental ha apoyado.",
               [("About us", "/about/")], [("Sobre nosotros", "/es/nosotros/")], render_giving)
    add_simple("/about/reviews/", "/es/nosotros/resenas/", "about",
               "Reviews", "Reseñas",
               "Patient reviews of Cascade Family Dental in Payson, Spanish Fork, and Springville.",
               "Reseñas de pacientes de Cascade Family Dental en Payson, Spanish Fork y Springville.",
               [("About us", "/about/")], [("Sobre nosotros", "/es/nosotros/")], render_reviews)
    add_simple("/about/careers/", "/es/nosotros/empleo/", "about",
               "Join our team", "Empleo",
               "Write to Cascade Family Dental about working with the team.",
               "Escriba a Cascade Family Dental si quiere trabajar con el equipo.",
               [("About us", "/about/")], [("Sobre nosotros", "/es/nosotros/")], render_careers, noindex=True)
    add_simple("/privacy/", "/es/privacidad/", "about",
               "Privacy", "Privacidad",
               "What this website does and does not collect.",
               "Qué recoge y qué no recoge este sitio.",
               [], [], render_privacy)
    add_simple("/privacy-policy/", "/es/politica-de-privacidad/", "about",
               "Privacy Policy", "Política de privacidad",
               "How Cascade Family Dental collects, uses, and protects patient and website information, including SMS consent.",
               "Cómo Cascade Family Dental recoge, usa y protege la información de pacientes y del sitio, incluido el consentimiento para SMS.",
               [], [], render_privacy_policy)
    add_simple("/sms-opt-in/", "/es/sms-opt-in/", "about",
               "SMS opt-in", "Alta de SMS",
               "Ask Cascade Family Dental to text you. The consent box is optional and starts unchecked.",
               "Pida que Cascade Family Dental le envíe mensajes de texto. La casilla de consentimiento es opcional y empieza sin marcar.",
               [], [], render_sms_opt_in)
    add_simple("/sms-opt-in/done/", "/es/sms-opt-in/listo/", "about",
               "SMS request sent", "Solicitud de SMS enviada",
               "Your text-message request was emailed to the office.",
               "Su solicitud de mensajes de texto se envió por correo a la oficina.",
               [], [], render_sms_opt_in_done, noindex=True)
    add_simple("/sms-terms/", "/es/terminos-sms/", "about",
               "Text Messaging Terms", "Términos de mensajes de texto",
               "Terms for Cascade Family Dental Patient Messages, including opt-in, STOP, HELP, and message rates.",
               "Términos de Cascade Family Dental Patient Messages, incluido cómo aceptar, STOP, HELP y las tarifas.",
               [], [], render_sms_terms)
    return pages


def extract_placeholder(ctx):
    return ""


def not_found_page():
    fn = _wrap("Page not found", "Página no encontrada",
               "That page is not on the Cascade Family Dental site.",
               "Esa página no está en el sitio de Cascade Family Dental.")(render_404)
    titles, descs = fn.titles
    return page("/404.html", "/es/", "home", titles, descs, {"en": [], "es": []}, render=fn)
