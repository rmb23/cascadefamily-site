# -*- coding: utf-8 -*-
"""Online patient forms. Field names are English snake_case in both languages."""
from __future__ import annotations

import html
import json
import re

ORIGIN = "https://cascadefamily.com"
EMAIL = "03e06ee6a3c779ac70cccf70e4fc678d"
VERSION = "1"

# Open Dental has no HQ clinic. Every form uses these three offices.
OFFICES = [
    ("payson", "Payson"),
    ("springville", "Springville"),
    ("spanish_fork", "Spanish Fork"),
]
NEW_PATIENT_OFFICES = OFFICES

SHARED_KEYS = [
    "form_type", "form_version", "language", "office",
    "last_name", "first_name", "middle_initial", "preferred_name",
    "dob", "sex", "phone_mobile", "phone_home", "email",
    "address_street", "address_city", "address_state", "address_zip",
    "emergency_contact_name", "emergency_contact_relationship", "emergency_contact_phone",
    "responsible_party_name", "responsible_party_relationship",
    "responsible_party_address_street", "responsible_party_address_city",
    "responsible_party_address_state", "responsible_party_address_zip",
    "responsible_party_phone", "responsible_party_phone_secondary",
    "responsible_party_email",
    "insurance_primary_carrier", "insurance_primary_subscriber_name",
    "insurance_primary_subscriber_dob", "insurance_primary_relationship",
    "insurance_primary_member_id", "insurance_primary_group",
    "insurance_primary_employer",
    "insurance_secondary_carrier", "insurance_secondary_subscriber_name",
    "insurance_secondary_subscriber_dob", "insurance_secondary_relationship",
    "insurance_secondary_member_id", "insurance_secondary_group",
    "insurance_secondary_employer",
    "sms_consent",
]


def e(text: str) -> str:
    return html.escape(text, quote=True)


def L(lang: str, en: str, es: str) -> str:
    return en if lang == "en" else es


def hidden(name: str, value: str) -> str:
    return f'<input type="hidden" name="{e(name)}" value="{e(value)}">'


def text_field(name: str, label: str, kind: str = "text", required: bool = False) -> str:
    req = " required" if required else ""
    star = " *" if required else ""
    if kind == "textarea":
        control = f'<textarea name="{e(name)}"{req}></textarea>'
    else:
        control = f'<input type="{e(kind)}" name="{e(name)}" autocomplete="on"{req}>'
    return f'<label class="f"><span>{e(label)}{star}</span>{control}</label>'


def select_field(name: str, label: str, options: list[tuple[str, str]], required: bool = False) -> str:
    req = " required" if required else ""
    star = " *" if required else ""
    opts = "".join(f'<option value="{e(v)}">{e(lab)}</option>' for v, lab in options)
    return f'<label class="f"><span>{e(label)}{star}</span><select name="{e(name)}"{req}>{opts}</select></label>'


def yn(lang: str, name: str, label: str) -> str:
    yes, no = ("Yes", "No") if lang == "en" else ("Sí", "No")
    return (
        f'<div class="q"><p>{e(label)}</p><div class="seg" role="radiogroup">'
        f'<label><input type="radio" name="{e(name)}" value="yes"><span>{yes}</span></label>'
        f'<label><input type="radio" name="{e(name)}" value="no"><span>{no}</span></label>'
        f'</div></div>'
    )


def check(name: str, label: str) -> str:
    return (
        f'<label class="agree"><input type="checkbox" name="{e(name)}" value="yes">'
        f'<span>{e(label)}</span></label>'
    )


def sms_consent_html(lang: str, privacy_href: str, terms_href: str) -> str:
    """Optional SMS opt-in. Never required to submit a form."""
    if lang == "en":
        lead = (
            "I agree to receive text messages from Cascade Family Dental, including appointment reminders, "
            "verification links, care follow-ups and account notifications. Message frequency varies. "
            "Message and data rates may apply. Reply STOP to opt out, HELP for help. "
            "Consent is not a condition of any purchase or service. See our "
        )
        terms_label, privacy_label, joiner, end = "SMS Terms", "Privacy Policy", " and ", "."
    else:
        lead = (
            "Acepto recibir mensajes de texto de Cascade Family Dental, incluidos recordatorios de citas, "
            "enlaces de verificación, seguimientos de cuidado y avisos de cuenta. "
            "La frecuencia de los mensajes varía. Pueden aplicar tarifas de mensajes y datos. "
            "Responda STOP para cancelar, HELP para ayuda. "
            "El consentimiento no es condición de ninguna compra o servicio. Vea nuestros "
        )
        terms_label, privacy_label, joiner, end = "términos de SMS", "política de privacidad", " y la ", "."
    return (
        f'<label class="agree sms-consent"><input type="checkbox" name="sms_consent" value="yes">'
        f'<span>{lead}<a href="{e(terms_href)}">{e(terms_label)}</a>{joiner}'
        f'<a href="{e(privacy_href)}">{e(privacy_label)}</a>{end}</span></label>'
    )


def sms_links(ctx) -> tuple[str, str]:
    if ctx.lang == "en":
        return ctx.a("/privacy-policy/"), ctx.a("/sms-terms/")
    return ctx.a("/es/politica-de-privacidad/"), ctx.a("/es/terminos-sms/")


OFFICE_GUARD = """    var office = form.querySelector('[name="office"]');
    if (office && !(office.value || "").trim()) {
      event.preventDefault();
      if (office.reportValidity) office.reportValidity();
      office.focus();
      return;
    }
"""


def mark_sections(inner: str) -> str:
    parts = re.split(r'(?=<h2 class="sec")', inner)
    out = []
    number = 0
    for part in parts:
        if not part.strip():
            continue
        out.append(f'<section class="q-section" data-q-section="{number}" tabindex="-1">{part}</section>')
        number += 1
    return "".join(out)


def form_preview_pages(ctx, kind: str, title: str, sizes: list) -> list:
    """Page images rendered from the office PDFs. kind is new-patient or membership."""
    code = "en" if ctx.lang == "en" else "es"
    pages = []
    total = len(sizes)
    for index, (width, height) in enumerate(sizes, start=1):
        src = ctx.a(f"/assets/forms/{kind}-{code}-{index}.webp")
        if ctx.lang == "en":
            alt = f"{title}, page {index} of {total}"
        else:
            alt = f"{title}, página {index} de {total}"
        pages.append((src, alt, width, height))
    return pages


def shell(lang: str, form_id: str, subject_base: str, next_path: str, keys: list[str], inner: str, form_type: str, version: str = VERSION, aliases: dict | None = None, hold_prefixes: list[str] | None = None, hold_names: list[str] | None = None, multipart: bool = False, offices: list | None = None, file_guard: bool = False, office_guard: bool = False, guided: bool = False, leaf: str = "", preview_pages: list | None = None, office_gate: bool = False, lead: str = "") -> str:
    yes_office = L(lang, "Choose an office", "Elija una oficina")
    keys_json = json.dumps(keys)
    # FormSubmit skips captcha, _next, and the email when a post has far more
    # fields than the forms that already deliver. Held fields are copied into
    # payload_json, then disabled so they are not posted a second time.
    script = f"""
<script>
(function () {{
  var form = document.getElementById({json.dumps(form_id)});
  if (!form) return;
  var keys = {keys_json};
  var aliases = {json.dumps(aliases or {})};
  var holdPrefixes = {json.dumps(hold_prefixes or [])};
  var holdNames = {json.dumps(hold_names or [])};
  function valueOf(name) {{
    var nodes = form.querySelectorAll('[name="' + name + '"]');
    if (!nodes.length) return "";
    var el = nodes[0];
    if (el.type === "radio") {{
      var picked = form.querySelector('[name="' + name + '"]:checked');
      return picked ? picked.value : "";
    }}
    if (el.type === "checkbox") return el.checked ? (el.value || "yes") : "no";
    return el.value || "";
  }}
  function held(name) {{
    if (holdNames.indexOf(name) !== -1) return true;
    for (var i = 0; i < holdPrefixes.length; i++) {{
      if (name.indexOf(holdPrefixes[i]) === 0) return true;
    }}
    return false;
  }}
  form.addEventListener("submit", {"function (event)" if file_guard or office_guard else "function ()"} {{
{OFFICE_GUARD if office_guard and not file_guard else ""}{"" if not file_guard else """    var office = form.querySelector('[name="office"]');
    if (office && !(office.value || "").trim()) {
      event.preventDefault();
      if (office.reportValidity) office.reportValidity();
      office.focus();
      return;
    }
    var total = 0;
    form.querySelectorAll('input[type="file"]').forEach(function (input) {
      var files = input.files || [];
      for (var i = 0; i < files.length; i++) total += files[i].size || 0;
    });
    var note = form.querySelector("[data-file-note]");
    if (total > 10 * 1024 * 1024) {
      event.preventDefault();
      if (note) note.hidden = false;
      if (note && note.scrollIntoView) note.scrollIntoView({block: "nearest"});
      return;
    }
    if (note) note.hidden = true;
"""}    var last = (form.last_name && form.last_name.value || "").trim();
    var first = (form.first_name && form.first_name.value || "").trim();
    var who = last && first ? last + ", " + first : (last || first);
    var base = form.getAttribute("data-subject-base") || "";
    var subject = form.querySelector('[name="_subject"]');
    if (subject) subject.value = who ? base + " - [" + who + "]" : base;
    var payload = {{}};
    keys.forEach(function (key) {{ payload[key] = valueOf(key); }});
    Object.keys(aliases).forEach(function (hx) {{ payload[hx] = valueOf(aliases[hx]); }});
{"" if not file_guard else """    ["insurance_card_front", "insurance_card_back"].forEach(function (name) {
      var input = form.querySelector('[name="' + name + '"]');
      var file = input && input.files && input.files[0];
      payload[name + "_filename"] = file ? file.name : "";
    });
"""}    var box = form.querySelector('[name="payload_json"]');
    // FormSubmit drops the submission, skips captcha, and skips _next when the
    // posted body contains "botox". The JSON text spells that key with a
    // unicode escape; JSON.parse restores hx_interest_botox.
    if (box) box.value = JSON.stringify(payload).replace(/b[oó]tox/gi, "bo\\\\u0074ox");
    form.querySelectorAll("input, textarea, select").forEach(function (el) {{
      if (el.name && held(el.name)) el.disabled = true;
    }});
  }});
}})();
</script>
"""
    office_pairs = offices if offices is not None else OFFICES
    office_opts = [( "", yes_office )] + list(office_pairs)
    enc = ' enctype="multipart/form-data"' if multipart else ""
    office_html = select_field("office", L(lang, "Office", "Oficina"), office_opts, required=True)
    if office_gate:
        # Sections are already wrapped. Office stays above them so the step
        # list can appear after an office is chosen.
        fields = f'{lead}<div class="office-gate">{office_html}</div>{inner}'
    else:
        fields = office_html + inner
        if guided:
            fields = mark_sections(fields)
    form = (
        f'<div class="paper"><form id="{e(form_id)}" method="POST"{enc} '
        f'action="https://formsubmit.co/{EMAIL}" data-subject-base="{e(subject_base)}">'
        f'{hidden("_subject", subject_base)}'
        f'{hidden("_template", "table")}'
        f'{hidden("_captcha", "true")}'
        f'{hidden("_next", ORIGIN + next_path)}'
        f'<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">'
        f'{hidden("form_type", form_type)}'
        f'{hidden("form_version", version)}'
        f'{hidden("language", lang)}'
        f'<textarea name="payload_json" hidden></textarea>'
        f'{fields}'
        f'<button class="btn" type="submit">{e(L(lang, "Send this form", "Enviar este formulario"))}</button>'
        f'<p class="intro">{e(L(lang, "Required fields are marked with *.", "Los campos obligatorios están marcados con *."))}</p>'
        f'</form>{script}</div>'
    )
    if not guided:
        return form
    back = L(lang, "Back", "Atrás")
    nxt = L(lang, "Next", "Siguiente")
    preview = L(lang, "Form preview", "Vista del formulario")
    if preview_pages:
        sheets = "".join(
            f'<img class="pdf-page" src="{e(src)}" alt="{e(alt)}" width="{width}" height="{height}">'
            for src, alt, width, height in preview_pages
        )
        panel = f'<div class="pdf-pages">{sheets}</div>'
    else:
        panel = (
            f'<div class="sheet" data-sheet aria-hidden="true">'
            f'<header class="sheet-head"><img src="{e(leaf)}" alt=""><p>Cascade Family Dental</p></header>'
            f'<div data-sheet-sections></div>'
            f'</div>'
        )
    aside = (
        f'<aside class="guided-preview" aria-label="{e(preview)}">'
        f'<details class="sheet-fold" data-sheet-fold open>'
        f'<summary>{e(preview)}</summary>'
        f'{panel}</details></aside>'
    )
    gate_attr = " data-office-gate" if office_gate else ""
    print_label = L(lang, "Click here to print", "Haga clic aquí para imprimir")
    fill_label = L(lang, "Fill it out here below", "Llenarlo aquí abajo")
    options_label = L(lang, "Form options", "Opciones del formulario")
    # Third option, "Text me a link", stays out until Robert confirms how the SMS should be sent.
    option_bar = (
        f'<nav class="form-option-bar" aria-label="{e(options_label)}">'
        f'<button type="button" class="btn secondary" data-print-form>{e(print_label)}</button>'
        f'<a class="btn secondary" href="#{e(form_id)}" data-fill-form>{e(fill_label)}</a>'
        f'</nav>'
    )
    return (
        f'<div class="guided" data-guided{gate_attr}>'
        f'{option_bar}'
        f'<div class="guided-ask" id="online-form">'
        f'{form}'
        f'<div class="guided-moves">'
        f'<button type="button" class="btn secondary" data-section-back>{e(back)}</button>'
        f'<button type="button" class="btn secondary" data-section-next>{e(nxt)}</button>'
        f'</div>'
        f'</div>'
        f'{aside}</div>'
    )


def identity_block(lang: str, ctx=None) -> str:
    privacy_href, terms_href = sms_links(ctx) if ctx is not None else (
        ("/privacy-policy/", "/sms-terms/") if lang == "en" else ("/es/politica-de-privacidad/", "/es/terminos-sms/")
    )
    return (
        f'<div class="row3">'
        f'{text_field("last_name", L(lang, "Last name", "Apellido"), required=True)}'
        f'{text_field("first_name", L(lang, "First name", "Nombre"), required=True)}'
        f'{text_field("middle_initial", L(lang, "Middle initial", "Inicial"))}'
        f'</div>'
        f'<div class="row2">'
        f'{text_field("preferred_name", L(lang, "Preferred name", "Nombre preferido"))}'
        f'{text_field("dob", L(lang, "Birth date", "Fecha de nacimiento"), "date")}'
        f'</div>'
        f'<div class="row2">'
        f'{select_field("sex", L(lang, "Sex", "Sexo"), [("", L(lang, "Select", "Seleccione")), ("female", L(lang, "Female", "Femenino")), ("male", L(lang, "Male", "Masculino")), ("other", L(lang, "Other", "Otro")), ("prefer_not_to_say", L(lang, "Prefer not to say", "Prefiero no decir"))])}'
        f'{text_field("ssn", L(lang, "SS# (optional)", "SS# (opcional)"))}'
        f'</div>'
        f'<fieldset><legend>{e(L(lang, "Marital status", "Estado civil"))}</legend><div class="chips">'
        + "".join(
            f'<label><input type="radio" name="marital_status" value="{val}"><span>{e(lab)}</span></label>'
            for val, lab in (
                ("married", L(lang, "Married", "Casado")),
                ("single", L(lang, "Single", "Soltero")),
                ("child", L(lang, "Child", "Niño/a")),
                ("widowed", L(lang, "Widowed", "Viudo")),
                ("divorced", L(lang, "Divorced", "Divorciado")),
                ("foster_child", L(lang, "Foster child", "Hijo de crianza")),
            )
        )
        + '</div></fieldset>'
        f'<div class="row2">'
        f'{text_field("phone_mobile", L(lang, "Wireless phone (for text reminders)", "Teléfono móvil"), "tel", True)}'
        f'{text_field("phone_home", L(lang, "2nd phone (optional)", "Teléfono de casa"), "tel")}'
        f'</div>'
        f'{sms_consent_html(lang, privacy_href, terms_href)}'
        f'{text_field("email", L(lang, "Family email", "Correo electrónico"), "email")}'
        f'<div class="row2">'
        f'{text_field("address_street", L(lang, "Street", "Dirección"))}'
        f'{text_field("address_city", L(lang, "City", "Ciudad"))}'
        f'</div>'
        f'<div class="row2">'
        f'{text_field("address_state", L(lang, "State", "Estado"))}'
        f'{text_field("address_zip", L(lang, "Zip code", "Código postal"))}'
        f'</div>'
    )


def responsible_block(lang: str) -> str:
    return (
        f'<h2 class="sec">{e(L(lang, "Responsible party", "Información sobre el hogar"))}</h2>'
        f'<p>{e(L(lang, "Person who is financially responsible. You only need to complete this section once per family.", "Sólo es necesario completar esta sección una vez por familia."))}</p>'
        f'<div class="row2">'
        f'{text_field("responsible_party_name", L(lang, "Name", "Guardián"))}'
        f'{text_field("responsible_party_relationship", L(lang, "Relationship", "Relación"))}'
        f'</div>'
        f'{text_field("responsible_party_address_street", L(lang, "Address", "Dirección"))}'
        f'<div class="row3">'
        f'{text_field("responsible_party_address_city", L(lang, "City", "Ciudad"))}'
        f'{text_field("responsible_party_address_state", L(lang, "State", "Estado"))}'
        f'{text_field("responsible_party_address_zip", L(lang, "Zip code", "Código postal"))}'
        f'</div>'
        f'<div class="row2">'
        f'{text_field("responsible_party_phone", L(lang, "Wireless phone", "Teléfono móvil"), "tel")}'
        f'{text_field("responsible_party_phone_secondary", L(lang, "2nd phone", "Teléfono de trabajo"), "tel")}'
        f'</div>'
        f'{text_field("responsible_party_email", L(lang, "Email", "Correo electrónico"), "email")}'
        f'<div class="row3">'
        f'{text_field("emergency_contact_name", L(lang, "Emergency contact", "Contacto de emergencia"))}'
        f'{text_field("emergency_contact_relationship", L(lang, "Relationship", "Relación"))}'
        f'{text_field("emergency_contact_phone", L(lang, "Phone", "Teléfono"), "tel")}'
        f'</div>'
    )


def insurance_set(lang: str, which: str, title: str) -> str:
    p = f"insurance_{which}_"
    return (
        f'<h2 class="sub">{e(title)}</h2>'
        f'<div class="row2">'
        f'{text_field(p + "subscriber_name", L(lang, "Subscriber’s name", "Nombre del suscriptor"))}'
        f'{text_field(p + "carrier", L(lang, "Insurance carrier", "Aseguradora"))}'
        f'</div>'
        f'<div class="row2">'
        f'{text_field(p + "subscriber_dob", L(lang, "Subscriber’s birthday", "Fecha de nacimiento del suscriptor"), "date")}'
        f'{text_field(p + "relationship", L(lang, "Relationship to patient", "Relación con el paciente"))}'
        f'</div>'
        f'<div class="row2">'
        f'{text_field(p + "member_id", L(lang, "SS / subscriber ID", "ID del suscriptor"))}'
        f'{text_field(p + "group", L(lang, "Group number", "Número de grupo"))}'
        f'</div>'
        f'{text_field(p + "employer", L(lang, "Employer", "Empleador"))}'
    )


def card_uploads(lang: str) -> str:
    def one(name: str, en: str, es: str) -> str:
        return (
            f'<label class="photo"><b>{e(L(lang, en, es))}</b>'
            f'<small>{e(L(lang, "Photo or PDF. Optional.", "Foto o PDF. Opcional."))}</small>'
            f'<input type="file" name="{e(name)}" accept="image/*,.heic,.pdf"></label>'
        )
    note = L(
        lang,
        "These files are over 10 MB together. Please use smaller photos or a PDF.",
        "Estos archivos juntos pasan de 10 MB. Use fotos más pequeñas o un PDF.",
    )
    return (
        one("insurance_card_front", "Insurance card, front", "Tarjeta del seguro, frente")
        + one("insurance_card_back", "Insurance card, back", "Tarjeta del seguro, reverso")
        + f'<p class="file-note" data-file-note hidden>{e(note)}</p>'
    )


# Printed left column, then the Spanish-only cardiac-arrest line, then the printed right column.
# cond_* names stay on the form. Matching hx_* keys are written only into payload_json.
CONDITION_ROWS = [
    ("cond_heart_problems", "hx_heart_problems", "Heart problems", "Problemas del corazón", "cond_heart_problems_detail", "hx_heart_problems_detail"),
    ("cond_blood_disorders", "hx_blood_disorders", "Blood disorders", "Trastornos de la sangre", "cond_blood_disorders_detail", "hx_blood_disorders_detail"),
    ("cond_high_blood_pressure", "hx_high_blood_pressure", "High blood pressure", "Presión alta", None, None),
    ("cond_angina", "hx_angina", "Angina / chest pain", "Angina / dolor en el pecho", None, None),
    ("cond_heart_attack", "hx_heart_attack", "Heart attack (when?)", "Ataque al corazón (¿cuándo?)", "cond_heart_attack_when", "hx_heart_attack_when"),
    ("cond_stroke", "hx_stroke", "Stroke (when?)", "Derrame (¿cuándo?)", "cond_stroke_when", "hx_stroke_when"),
    ("cond_antibiotic_premed", "hx_antibiotic_premed", "Require antibiotic premedication", "Requiere antibióticos antes del tratamiento dental", None, None),
    ("cond_rheumatic_fever", "hx_rheumatic_fever", "Rheumatic fever", "Fiebre reumática", None, None),
    ("cond_prosthetic_heart_valves", "hx_prosthetic_heart_valves", "Prosthetic heart valves", "Válvulas cardíacas artificiales", None, None),
    ("cond_pacemaker", "hx_pacemaker", "Pacemaker", "Marcapasos", None, None),
    ("cond_artificial_joints", "hx_artificial_joints", "Artificial joints (when?)", "Articulaciones artificiales (¿dónde?)", "cond_artificial_joints_detail", "hx_artificial_joints_detail"),
    ("cond_bruise_easily", "hx_bruise_easily", "Bruise easily", "Se hace moretones fácilmente", None, None),
    ("cond_hepatitis", "hx_hepatitis", "Hepatitis or liver disease", "Hepatitis o enfermedad del hígado", "cond_hepatitis_type", "hx_hepatitis_type"),
    ("cond_hiv", "hx_hiv", "HIV or AIDS", "VIH o SIDA", None, None),
    ("cond_cancer", "hx_cancer", "Cancer (type?)", "Cáncer (tipo?)", "cond_cancer_type", "hx_cancer_type"),
    ("cond_asthma", "hx_asthma", "Asthma (last attack?)", "Asma (último ataque?)", "cond_asthma_detail", "hx_asthma_detail"),
    ("cond_diabetes", "hx_diabetes", "Diabetes (type?)", "Diabetes (tipo?)", "cond_diabetes_type", "hx_diabetes_type"),
    ("cond_tuberculosis", "hx_tuberculosis", "Tuberculosis (when?)", "Tuberculosis (¿cuándo?)", "cond_tuberculosis_when", "hx_tuberculosis_when"),
    ("cond_psychiatric", "hx_psychiatric", "Psychiatric treatment", "Tratamiento psiquiátrico", "cond_psychiatric_detail", "hx_psychiatric_detail"),
    ("cond_kidney_disease", "hx_kidney_disease", "Kidney disease", "Enfermedad de riñón", None, None),
    ("cond_fainting_seizures", "hx_fainting_seizures", "Fainting or seizures", "Desmayos o convulsiones", None, None),
    ("cond_arthritis", "hx_arthritis", "Arthritis (type?)", "Artritis (tipo?)", "cond_arthritis_type", "hx_arthritis_type"),
    ("cond_tobacco", "hx_tobacco", "Tobacco / vape products", "Productos de tabaco", "cond_tobacco_detail", "hx_tobacco_detail"),
    ("cond_alcohol", "hx_alcohol", "Alcohol (how often?)", "Alcohol (¿con qué frecuencia?)", "cond_alcohol_detail", "hx_alcohol_detail"),
    ("cond_recreational_drugs", "hx_recreational_drugs", "Recreational drugs (i.e. narcotics)", "Drogas de recreo (i.e. narcóticos)", None, None),
    ("cond_osteoporosis_meds", "hx_osteoporosis_meds", "Take medications for osteoporosis", "Toma medicamentos para la osteoporosis", "cond_osteoporosis_meds_detail", "hx_osteoporosis_meds_detail"),
    ("cond_tmj", "hx_tmj", "Click in jaw / TMJ / neck pain", "Ruido en la mandíbula", None, None),
    ("cond_migraine", "hx_migraine", "Migraine / headaches", "Dolores de cabeza", None, None),
    ("cond_sleep_apnea", "hx_sleep_apnea", "Snoring, sleep apnea, or use CPAP", "Ronquidos, apnea del sueño o usa CPAP", None, None),
    ("cond_cold_sores", "hx_cold_sores", "Cold sores / mouth ulcers", "Aftas o herpes", None, None),
    ("cond_dry_mouth", "hx_dry_mouth", "Dry mouth, typical with medications", "Boca seca, típico con medicamentos", None, None),
    ("cond_sinus", "hx_sinus", "Regular sinus problems", "Historia de sinusitis", None, None),
    ("cond_other", "hx_other", "Other", "Otro", "cond_other_detail", "hx_other_detail"),
]

# English printed left column, then Spanish "Paro cardiaco", which the English sheet does not list.
LEFT_COND = [
    "cond_heart_problems", "cond_blood_disorders", "cond_high_blood_pressure", "cond_angina",
    "cond_heart_attack", "hx_cardiac_arrest", "cond_stroke", "cond_antibiotic_premed",
    "cond_rheumatic_fever", "cond_prosthetic_heart_valves", "cond_pacemaker",
    "cond_artificial_joints", "cond_bruise_easily", "cond_hepatitis", "cond_hiv", "cond_cancer",
]
RIGHT_COND = [
    "cond_asthma", "cond_diabetes", "cond_tuberculosis", "cond_psychiatric", "cond_kidney_disease",
    "cond_fainting_seizures", "cond_arthritis", "cond_tobacco", "cond_alcohol", "cond_recreational_drugs",
    "cond_osteoporosis_meds", "cond_tmj", "cond_migraine", "cond_sleep_apnea", "cond_cold_sores",
    "cond_dry_mouth", "cond_sinus", "cond_other",
]


def _condition_lookup() -> dict:
    by_name = {row[0]: row for row in CONDITION_ROWS}
    by_name["hx_cardiac_arrest"] = (
        "hx_cardiac_arrest", "hx_cardiac_arrest",
        "Cardiac arrest (when?)", "Paro cardiaco (¿cuándo?)",
        "hx_cardiac_arrest_when", "hx_cardiac_arrest_when",
    )
    return by_name


def condition_rows(lang: str, names: list[str]) -> str:
    by_name = _condition_lookup()
    parts = []
    for name in names:
        cond_name, hx_name, en, es, detail, hx_detail = by_name[name]
        label = L(lang, en, es)
        extra = text_field(detail, L(lang, "Detail", "Detalle")) if detail else ""
        parts.append(
            f'<div class="qrow"><span class="t">{e(label)}</span>'
            f'<div class="seg" role="radiogroup">'
            f'<label><input type="radio" name="{e(cond_name)}" value="yes"><span>{e(L(lang, "Yes", "Sí"))}</span></label>'
            f'<label><input type="radio" name="{e(cond_name)}" value="no"><span>No</span></label>'
            f'</div>{extra}</div>'
        )
    return "".join(parts)


def condition_halves(names: list[str]) -> tuple[list[str], list[str]]:
    mid = (len(names) + 1) // 2
    return names[:mid], names[mid:]


def new_patient_keys() -> list[str]:
    extra = [
        "ssn", "marital_status",
        "referral_from_person", "referral_who", "referral_from_ad", "referral_ad_which",
        "referral_from_location", "referral_location", "referral_from_other", "referral_other",
        "hx_physician_care", "hx_physician_care_detail", "hx_physician_name", "hx_physician_phone",
        "hx_medications", "hx_medications_list",
        "hx_allergies", "hx_allergy_latex", "hx_allergy_antibiotics", "hx_allergy_metal",
        "hx_allergy_anesthetic", "hx_allergy_other",
        "hx_pregnant", "hx_pregnant_due", "hx_dental_pain", "hx_dental_pain_detail", "hx_nervous",
        "hx_interest_cosmetic", "hx_interest_botox", "hx_interest_orthodontics",
        "hx_gum_disease", "hx_gum_disease_detail", "hx_replace_missing", "hx_replace_missing_detail",
        "hx_last_dental_visit", "hx_other_info",
        "cond_heart_problems", "cond_heart_problems_detail", "hx_heart_problems", "hx_heart_problems_detail",
        "cond_blood_disorders", "cond_blood_disorders_detail", "hx_blood_disorders", "hx_blood_disorders_detail",
        "cond_high_blood_pressure", "hx_high_blood_pressure",
        "cond_angina", "hx_angina",
        "cond_heart_attack", "cond_heart_attack_when", "hx_heart_attack", "hx_heart_attack_when",
        "hx_cardiac_arrest", "hx_cardiac_arrest_when",
        "cond_stroke", "cond_stroke_when", "hx_stroke", "hx_stroke_when",
        "cond_antibiotic_premed", "hx_antibiotic_premed",
        "cond_rheumatic_fever", "hx_rheumatic_fever",
        "cond_prosthetic_heart_valves", "hx_prosthetic_heart_valves",
        "cond_pacemaker", "hx_pacemaker",
        "cond_artificial_joints", "cond_artificial_joints_detail", "hx_artificial_joints", "hx_artificial_joints_detail",
        "cond_bruise_easily", "hx_bruise_easily",
        "cond_hepatitis", "cond_hepatitis_type", "hx_hepatitis", "hx_hepatitis_type",
        "cond_hiv", "hx_hiv",
        "cond_cancer", "cond_cancer_type", "hx_cancer", "hx_cancer_type",
        "cond_asthma", "cond_asthma_detail", "hx_asthma", "hx_asthma_detail",
        "cond_diabetes", "cond_diabetes_type", "hx_diabetes", "hx_diabetes_type",
        "cond_tuberculosis", "cond_tuberculosis_when", "hx_tuberculosis", "hx_tuberculosis_when",
        "cond_psychiatric", "cond_psychiatric_detail", "hx_psychiatric", "hx_psychiatric_detail",
        "cond_kidney_disease", "hx_kidney_disease",
        "cond_fainting_seizures", "hx_fainting_seizures",
        "cond_arthritis", "cond_arthritis_type", "hx_arthritis", "hx_arthritis_type",
        "cond_tobacco", "cond_tobacco_detail", "hx_tobacco", "hx_tobacco_detail",
        "cond_alcohol", "cond_alcohol_detail", "hx_alcohol", "hx_alcohol_detail",
        "cond_recreational_drugs", "hx_recreational_drugs",
        "cond_osteoporosis_meds", "cond_osteoporosis_meds_detail", "hx_osteoporosis_meds", "hx_osteoporosis_meds_detail",
        "cond_tmj", "hx_tmj",
        "cond_migraine", "hx_migraine",
        "cond_sleep_apnea", "hx_sleep_apnea",
        "cond_cold_sores", "hx_cold_sores",
        "cond_dry_mouth", "hx_dry_mouth",
        "cond_sinus", "hx_sinus",
        "cond_other", "cond_other_detail", "hx_other", "hx_other_detail",
        "consent_policies", "guarantor_signature_name", "guarantor_signature_date", "guarantor_relationship",
        "hx_certified", "signature_name", "signature_date",
        "insurance_card_front_filename", "insurance_card_back_filename",
    ]
    return SHARED_KEYS + extra


def policies(lang: str) -> str:
    if lang == "en":
        body = """
<h3>Warranty</h3>
<p>We guarantee all of our work and will replace anything resulting from technique or material error at no cost to you if you maintain regular 6 month maintenance visits and complete all necessary work. Not doing these things will jeopardize the success of the work we perform. We offer this because we use the best materials and techniques available.</p>
<h3>Privacy Policy</h3>
<p>We are committed to keeping all of your information private and will not discuss or share personal information except with those authorized by you. Your email is kept private. We fully comply with all provisions of HIPAA.</p>
<h3>Consent to Procedures</h3>
<p>You authorize the doctors and/or the staff at Cascade Family Dental to perform those procedures agreed upon and within the standard of care on you (or at your request, to your minor child or ward). We commit to informing you about all procedures. We encourage you to diligently ask us if you have any questions about any procedures or their necessity, for we want you completely comfortable through the entire process.</p>
<h3>Payment Policy</h3>
<ul>
<li>You agree to be responsible for your own dental bill and to keep us updated of your current insurance information.</li>
<li>We will bill your insurance as a courtesy; however, you are ultimately responsible for all services performed and charges received whether covered or not.</li>
<li>All copayments are due at time of service.</li>
<li>We accept cash, credit cards, and checks. We offer 4 and 12 month payment plans, some at 0% interest OAC.</li>
<li>We charge $75 for all missed appointments without 24 hour notice, or if an appointment does not go forward because of inability to pay at time of service.</li>
<li>You agree to pay $30 in late fees and interest charges assessed if your account becomes past due. If your account must be turned over to collections, you agree to pay up to a 40% collection fee and any legal fees incurred on any unpaid balance in accordance with Utah Code Annotated, sec 12-1-11.</li>
</ul>
"""
    else:
        body = """
<h3>Garantía</h3>
<p>Garantizamos nuestro trabajo de ser sin errores de técnicas y materiales. Reemplazaremos nuestro trabajo gratis si mantiene las limpiezas y completa todo el tratamiento.</p>
<h3>Política de privacidad</h3>
<p>Estamos comprometidos a mantener toda su información como privado y no discutir o compartir información personal con excepción de los autorizados por usted. Su dirección de correo electrónico se mantiene como privado. Estamos totalmente dispuestos a cumplir con todas las disposiciones de HIPAA.</p>
<h3>Consentimiento a los procedimientos</h3>
<p>Usted autoriza a los doctores y el personal en Cascade Family Dental para llevar a cabo los procedimientos acordados y en el nivel de atención en usted (o en su solicitud, a su menor hijo o pupilo). Nos comprometemos a informarle acerca de todos los procedimientos.</p>
<h3>Política de pago</h3>
<ul>
<li>Usted se compromete a ser responsable de su propia cuenta dental.</li>
<li>Todos los copagos tienen que ser pagados en el momento del servicio.</li>
<li>Se acepta efectivo, tarjetas de crédito y cheques.</li>
<li>Se cobran $75 por las citas perdidas sin aviso de 48 horas, o si no puede pagar al tiempo de servicio.</li>
</ul>
"""
    return f'<div class="policy">{body}</div>'


def _pane(lang: str, body: str, pill_en: str, pill_es: str) -> str:
    pill = pill_en if lang == "en" else pill_es
    return f'<section class="q-section" tabindex="-1" data-step-label="{e(pill)}">{body}</section>'


def _headed(lang: str, title_en: str, title_es: str, body: str, pill_en: str, pill_es: str, heading_id: str = "") -> str:
    ident = f' id="{heading_id}"' if heading_id else ""
    title = f'<h2 class="sec"{ident}>{e(L(lang, title_en, title_es))}</h2>'
    return _pane(lang, title + body, pill_en, pill_es)


def render_new_patient(ctx) -> str:
    lang = ctx.lang
    intro = L(
        lang,
        "Thank you for selecting us to provide for your oral health needs. We promise our best in providing you with Excellence, Value, and Care in dentistry.",
        "Gracias por seleccionarnos para proveer sus necesidades orales de salud. Prometemos proporcionarle lo mejor con Excelencia, Valor y el Cuidado en la odontología.",
    )
    physician = (
        text_field("hx_physician_care_detail", L(lang, "If yes, explain", "Si la respuesta es sí, explique"), "textarea")
        + f'<div class="row2">{text_field("hx_physician_name", L(lang, "Physician’s name", "Nombre del médico"))}'
        f'{text_field("hx_physician_phone", L(lang, "Physician’s phone", "Teléfono del médico"), "tel")}</div>'
    )
    allergies = (
        '<div class="chips">'
        + check("hx_allergy_latex", "Latex")
        + check("hx_allergy_antibiotics", L(lang, "Antibiotics", "Antibióticos"))
        + check("hx_allergy_metal", L(lang, "Metal", "Metal"))
        + check("hx_allergy_anesthetic", L(lang, "Local anesthetic", "Anestesia local"))
        + "</div>"
        + text_field("hx_allergy_other", L(lang, "Other allergy", "Otra alergia"))
    )
    questions_1_2 = (
        yn(lang, "hx_physician_care", L(lang, "1. Have you been under a physician’s care or had any health problems in recent years?", "1. ¿Ha estado bajo atención médica o ha tenido algún problema de salud en los últimos años?"))
        + physician
        + yn(lang, "hx_medications", L(lang, "2. Do you take any medications now?", "2. ¿Toma algún medicamento ahora?"))
        + text_field("hx_medications_list", L(lang, "Name and purpose of medications", "Nombre y propósito de los medicamentos"), "textarea")
    )
    questions_3_4 = (
        yn(lang, "hx_allergies", L(lang, "3. Do you have any allergies?", "3. ¿Tiene alergias?"))
        + allergies
        + yn(lang, "hx_pregnant", L(lang, "4. (Women) Are you pregnant or trying to get pregnant?", "4. (Mujer) ¿Está embarazada o tratando de quedar embarazada?"))
        + text_field("hx_pregnant_due", L(lang, "Due date", "Fecha probable"), "date")
    )
    questions_5_8 = (
        yn(lang, "hx_dental_pain", L(lang, "5. Do you have any dental pain now?", "5. ¿Tiene algún dolor dental ahora?"))
        + text_field("hx_dental_pain_detail", L(lang, "Where does it hurt?", "¿Dónde duele?"))
        + yn(lang, "hx_nervous", L(lang, "6. Does dental treatment make you nervous?", "6. ¿El tratamiento dental lo pone nervioso?"))
        + yn(lang, "hx_interest_cosmetic", L(lang, "7. Are you interested in cosmetic procedures (bleaching, veneers)?", "7. ¿Está interesado en procedimientos cosméticos (blanqueamiento, carillas)?"))
        + yn(lang, "hx_interest_q8", L(lang, "8. Are you interested in Botox (therapeutic or cosmetic)?", "8. ¿Está interesado en bótox (terapéutico o cosmético)?"))
        + yn(lang, "hx_interest_orthodontics", L(lang, "Are you interested in braces or aligner braces (adults and teens)?", "¿Está interesado en frenos o frenos con alineadores (adultos y jóvenes)?"))
    )
    questions_9_12 = (
        yn(lang, "hx_gum_disease", L(lang, "9. Do you have a history of gum disease?", "9. ¿Ha tenido problemas de las encías?"))
        + text_field("hx_gum_disease_detail", L(lang, "Explain", "Explique"))
        + yn(lang, "hx_replace_missing", L(lang, "10. Do you want missing teeth replaced?", "10. ¿Quiere que se reemplacen los dientes que faltan?"))
        + text_field("hx_replace_missing_detail", L(lang, "Which teeth?", "¿Cuáles?"))
        + text_field("hx_last_dental_visit", L(lang, "11. When was your last dental visit?", "11. ¿Cuándo fue su última visita dental?"))
        + text_field("hx_other_info", L(lang, "12. Other information the dentist should know", "12. Otra información que el dentista debe saber"), "textarea")
    )
    health_sign = (
        check("hx_certified", L(lang, "I certify that my answers are accurate, and I will tell the dentist if my health or medications change.", "Certifico que mis respuestas son exactas y avisaré al dentista si cambia mi salud o mis medicamentos."))
        + f'<div class="row2">'
        + text_field("signature_name", L(lang, "Signature (patient, guardian, or agent)", "Firma (paciente, guardián o agente)"), required=True)
        + text_field("signature_date", L(lang, "Date", "Fecha"), "date", True)
        + "</div>"
    )
    left_a, left_b = condition_halves(LEFT_COND)
    right_a, right_b = condition_halves(RIGHT_COND)
    condition_note = L(
        lang,
        "Do you have or have you had any of the following?",
        "¿Tiene o ha tenido alguno de los siguientes?",
    )
    condition_steps = []
    quarters = (
        (left_a, "Health history: yes/no, part 1", "Historia de salud: sí/no, parte 1", "Conditions 1", "Condiciones 1", "health"),
        (left_b, "Health history: yes/no, part 2", "Historia de salud: sí/no, parte 2", "Conditions 2", "Condiciones 2", ""),
        (right_a, "Health history: yes/no, part 3", "Historia de salud: sí/no, parte 3", "Conditions 3", "Condiciones 3", ""),
        (right_b, "Health history: yes/no, part 4", "Historia de salud: sí/no, parte 4", "Conditions 4", "Condiciones 4", ""),
    )
    for names, title_en, title_es, pill_en, pill_es, heading_id in quarters:
        condition_steps.append(_headed(
            lang, title_en, title_es,
            f'<p>{e(condition_note)}</p>{condition_rows(lang, names)}',
            pill_en, pill_es, heading_id,
        ))
    referral = _headed(
        lang,
        "Referral information",
        "Información de remisión",
        f'<p class="intro">{e(intro)}</p><p>{e(L(lang, "What brought you to visit us?", "¿Qué le convenció a que nos visite?"))}</p>'
        f'<div class="cols2">'
        f'{check("referral_from_person", L(lang, "Referral", "Remisión"))}{text_field("referral_who", L(lang, "Who?", "¿Quién?"))}'
        f'{check("referral_from_ad", L(lang, "Advertisement", "Publicidad"))}{text_field("referral_ad_which", L(lang, "Which one?", "¿Cuál?"))}'
        f'{check("referral_from_location", L(lang, "Location", "Ubicación"))}{text_field("referral_location", L(lang, "Where?", "¿Dónde?"))}'
        f'{check("referral_from_other", L(lang, "Other", "Otro"))}{text_field("referral_other", L(lang, "Please describe", "Por favor describa"))}'
        f'</div>',
        "Referral",
        "Remisión",
    )
    patient = _headed(
        lang, "Patient information", "Información del paciente",
        identity_block(lang, ctx), "Patient", "Paciente",
    )
    insurance_note = L(
        lang,
        "Only fill this out if you do not have a card we can scan. Secondary insurance is optional.",
        "Complételo si no trae la tarjeta. El seguro secundario es opcional.",
    )
    insurance_primary = _headed(
        lang, "Insurance information", "Información del seguro",
        f'<p>{e(insurance_note)}</p>{insurance_set(lang, "primary", L(lang, "Primary insurance", "Seguro primario"))}',
        "Insurance", "Seguro",
    )
    insurance_secondary = _headed(
        lang, "Insurance information, continued", "Información del seguro, continuación",
        f'{insurance_set(lang, "secondary", L(lang, "Secondary insurance", "Seguro secundario"))}{card_uploads(lang)}',
        "Insurance 2", "Seguro 2",
    )
    signature_policies = _headed(
        lang, "Signature", "Firma",
        f'{policies(lang)}'
        f'{check("consent_policies", L(lang, "I have read the warranty, privacy, consent, and payment policies above.", "He leído la garantía, la privacidad, el consentimiento y la política de pago."))}',
        "Signature", "Firma", "policies",
    )
    signature_fields = _headed(
        lang, "Signature, continued", "Firma, continuación",
        f'<div class="row3">'
        f'{text_field("guarantor_signature_name", L(lang, "Guarantor signature (type your name)", "Firma del responsable (escriba su nombre)"), required=True)}'
        f'{text_field("guarantor_signature_date", L(lang, "Date", "Fecha"), "date", True)}'
        f'{text_field("guarantor_relationship", L(lang, "Relationship to patient", "Relación con el paciente"))}'
        f'</div>',
        "Sign", "Firmar",
    )
    inner = "".join([
        referral,
        patient,
        _pane(lang, responsible_block(lang), "Responsible party", "Responsable"),
        insurance_primary,
        insurance_secondary,
        signature_policies,
        signature_fields,
        *condition_steps,
        _headed(lang, "Health history: questions 1–2", "Historia de salud: preguntas 1–2", questions_1_2, "Questions 1–2", "Preguntas 1–2"),
        _headed(lang, "Health history: questions 3–4", "Historia de salud: preguntas 3–4", questions_3_4, "Questions 3–4", "Preguntas 3–4"),
        _headed(lang, "Health history: questions 5–8", "Historia de salud: preguntas 5–8", questions_5_8, "Questions 5–8", "Preguntas 5–8"),
        _headed(lang, "Health history: questions 9–12", "Historia de salud: preguntas 9–12", questions_9_12, "Questions 9–12", "Preguntas 9–12"),
        _headed(lang, "Health history signature", "Firma de la historia de salud", health_sign, "Health sign", "Firma salud"),
    ])
    next_path = "/visit/forms/new-patient/done/" if lang == "en" else "/es/visita/formularios/paciente-nuevo/listo/"
    aliases = {}
    for cond_name, hx_name, _en, _es, detail, hx_detail in CONDITION_ROWS:
        if hx_name != cond_name:
            aliases[hx_name] = cond_name
        if hx_detail and detail and hx_detail != detail:
            aliases[hx_detail] = detail
    # Question 8 stays hx_interest_botox inside payload_json. The control name
    # cannot contain that word, or FormSubmit discards the post.
    aliases["hx_interest_botox"] = "hx_interest_q8"
    lead = (
        f'<p class="form-fill-prompt">{e(L(lang, "Type below and we’ll fill in the form for you", "Escribe abajo y llenaremos el formulario por ti"))}</p>'
    )
    return shell(
        lang, "new-patient-form", "New Patient Intake", next_path, new_patient_keys(), inner,
        "new_patient_intake", version="3", aliases=aliases,
        hold_prefixes=["hx_", "cond_"], hold_names=["signature_name", "signature_date"],
        multipart=True, offices=NEW_PATIENT_OFFICES, file_guard=True,
        guided=True, leaf=ctx.a("/assets/leaf.png"),
        preview_pages=form_preview_pages(ctx, "new-patient", "New patient form" if lang == "en" else "Formulario de paciente nuevo", [(1224, 1584), (1224, 1584)]),
        office_gate=True, lead=lead,
    )


def membership_keys() -> list[str]:
    deps = []
    for i in range(1, 7):
        deps += [f"dependent_{i}_name", f"dependent_{i}_dob", f"dependent_{i}_relationship"]
    return SHARED_KEYS + ["ssn", "marital_status", "plan_size", "billing", "agree_membership", "signature_name", "signature_date"] + deps


def render_membership(ctx) -> str:
    lang = ctx.lang
    if lang == "en":
        terms = """
<h2 class="sec">Purpose</h2>
<p>To give patients without insurance the same discounted dental prices that patients with insurance get. The plan is for people who will come for cleanings every six months. The price is set to cover preventive care such as exams, x-rays, and cleanings.</p>
<h2 class="sub">Plan benefits</h2>
<div class="benefit"><span>Exams, x-rays, and cleanings (every 6 months)</span><b>No charge</b></div>
<div class="benefit"><span>Other procedures</span><b>30% discount</b></div>
<h2 class="sec">Membership plan rates</h2>
"""
        sizes = [("1", "1 member — $29/mo or $348/yr"), ("2", "2 members (couple) — $45/mo or $540/yr"), ("3-4", "3–4 members — $59/mo or $708/yr"), ("5-6", "5–6 members — $71/mo or $852/yr"), ("7+", "7 or more — $83/mo or $996/yr")]
        limits = "There is no yearly maximum and no waiting period on the printed sheet. There is a $75 one-time setup fee. It is a yearly contract that renews unless you tell us otherwise. You can be released at six-month intervals if you are not satisfied, get other insurance, or move away. Copays are due at the time of service. CareCredit may be available. Discounts apply only to work done in this office."
    else:
        terms = """
<h2 class="sec">Propósito</h2>
<p>Dar a los pacientes sin seguro dental los mismos descuentos que reciben los pacientes con seguro, si vienen a las limpiezas cada seis meses. El precio cubre tratamientos preventivos como exámenes, radiografías y limpiezas.</p>
<h2 class="sub">Plan de beneficios</h2>
<div class="benefit"><span>Limpiezas y exámenes (cada 6 meses)</span><b>Sin cargo</b></div>
<div class="benefit"><span>Otros procedimientos</span><b>30% de descuento</b></div>
<h2 class="sec">Plan de miembros</h2>
"""
        sizes = [("1", "1 miembro — $29 al mes o $348 al año"), ("2", "2 miembros (pareja) — $45 o $540"), ("3-4", "3–4 miembros — $59 o $708"), ("5-6", "5–6 miembros — $71 o $852"), ("7+", "7 o más — $83 o $996")]
        limits = "En la hoja impresa no hay máximo anual ni período de espera. Hay $75 para registrar. Es un contrato anual que se renueva salvo que usted avise. Puede dejar el plan en intervalos de 6 meses si no está satisfecho, obtiene otro seguro o se muda. El copago se paga al tiempo del servicio."
    rates = '<div class="rates">' + "".join(
        f'<label><input type="radio" name="plan_size" value="{e(v)}"><span>{e(lab)}</span></label>' for v, lab in sizes
    ) + "</div>"
    deps = []
    for i in range(1, 7):
        deps.append(
            f'<div class="dep"><h3>{e(L(lang, f"Dependent {i}", f"Dependiente {i}"))}</h3><div class="row3">'
            f'{text_field(f"dependent_{i}_name", L(lang, "Name", "Nombre"))}'
            f'{text_field(f"dependent_{i}_dob", L(lang, "Birth date", "Fecha de nacimiento"), "date")}'
            f'{text_field(f"dependent_{i}_relationship", L(lang, "Relationship", "Relación"))}'
            f'</div></div>'
        )
    inner = (
        f'{terms}{rates}'
        f'<fieldset><legend>{e(L(lang, "Pay", "Pago"))}</legend><div class="chips">'
        f'<label><input type="radio" name="billing" value="monthly"><span>{e(L(lang, "Monthly", "Mensual"))}</span></label>'
        f'<label><input type="radio" name="billing" value="yearly"><span>{e(L(lang, "Yearly", "Anual"))}</span></label>'
        f'</div></fieldset>'
        f'<h2 class="sec">{e(L(lang, "Terms", "Condiciones"))}</h2>'
        f'<p>{e(limits)}</p>'
        f'<h2 class="sec">{e(L(lang, "Patient", "Paciente"))}</h2>{identity_block(lang, ctx)}'
        f'{responsible_block(lang)}'
        f'<h2 class="sec">{e(L(lang, "Insurance, if you have a card", "Seguro, si tiene tarjeta"))}</h2>'
        f'{insurance_set(lang, "primary", L(lang, "Primary insurance", "Seguro primario"))}'
        f'{insurance_set(lang, "secondary", L(lang, "Secondary insurance", "Seguro secundario"))}'
        f'<h2 class="sec">{e(L(lang, "Registration", "Registro"))}</h2>'
        f'<p>{e(L(lang, "List covered dependents.", "Liste los dependientes cubiertos."))}</p>'
        + "".join(deps)
        + check("agree_membership", L(lang, "I agree to the terms and limitations of the membership discount plan.", "Estoy de acuerdo con los términos y limitaciones del plan."))
        + f'<div class="row2">{text_field("signature_name", L(lang, "Print name / signature", "Nombre / firma"), required=True)}'
        f'{text_field("signature_date", L(lang, "Date", "Fecha"), "date", True)}</div>'
    )
    next_path = "/visit/forms/membership/done/" if lang == "en" else "/es/visita/formularios/membresia/listo/"
    return shell(
        lang, "membership-form", "Membership Plan", next_path, membership_keys(), inner,
        "membership", version="2", office_guard=True, guided=True, leaf=ctx.a("/assets/leaf.png"),
        preview_pages=form_preview_pages(ctx, "membership", "Membership plan" if lang == "en" else "Plan de membresía", [(1224, 1584), (1584, 1224)]),
    )


def render_thanks(ctx) -> str:
    if ctx.lang == "en":
        text = "Thank you. Your form was emailed to the office. If you need us sooner, please call."
    else:
        text = "Gracias. Su formulario se envió por correo a la oficina. Si nos necesita antes, por favor llame."
    calls = ctx.calls()
    return f'<section class="section"><div class="wrap"><div class="prose"><h1>{html.escape(ctx.page_title)}</h1><p>{e(text)}</p>{calls}</div></div></section>'
