# -*- coding: utf-8 -*-
"""Cosmetic dentistry landing page. Review and smile photos are not promises."""
from __future__ import annotations

WINWARD = "https://www.instagram.com/drjosephwinward/"
CLARK = "https://www.instagram.com/drmatthewclarkdds/"
PRACTICE_IG = "https://www.instagram.com/cascadefamily/"
FACEBOOK = "https://www.facebook.com/CascadeFamily"

WINWARD_REELS = [
    "https://www.instagram.com/reel/DYsA4AxRHF_/",
    "https://www.instagram.com/reel/DZ5vMQMpLAs/",
    "https://www.instagram.com/reel/DZX0lrGxRT2/",
    "https://www.instagram.com/reel/Da5fR-hBiiu/",
    "https://www.instagram.com/reel/DbbMVy9NJwn/",
    "https://www.instagram.com/reel/DdH8CkNvFXz/",
]
CLARK_POSTS = [
    "https://www.instagram.com/reel/De2bBWGSg9w/",
    "https://www.instagram.com/reel/C8ZzS0IsAns/",
    "https://www.instagram.com/reel/DFdzNkWBdOH/",
    "https://www.instagram.com/reel/DKfE25rsJp6/",
    "https://www.instagram.com/p/DWKBqjdmPJZ/",
    "https://www.instagram.com/reel/DeQOrMkxJVK/",
]
SMILES = [
    ("veneer0a.jpg", "veneer0b.jpg"),
    ("veneer1a.jpg", "veneer1b.jpg"),
    ("veneer2a.jpg", "veneer2b.jpg"),
    ("bondinga.jpg", "bondingb.jpg"),
    ("whiten1a.jpg", "whiten1b.jpg"),
    ("whitespota.jpg", "whitespotb.jpg"),
]


def render(ctx, e, book, offices) -> str:
    en = ctx.lang == "en"
    services = [
        ("/care/cosmetic/whitening/", "/es/cuidado/estetica/blanqueamiento/",
         "Teeth whitening", "Blanqueamiento",
         "Trays at home, or whitening in the office. It does not change the color of crowns or fillings.",
         "Férulas en casa, o blanqueamiento en la oficina. No cambia el color de las coronas ni de los empastes."),
        ("/care/cosmetic/veneers/", "/es/cuidado/estetica/carillas/",
         "Veneers", "Carillas",
         "Porcelain or resin, including no-prep when that fits the tooth. We say what has to change before you choose.",
         "Porcelana o resina, incluso sin tallado cuando el diente lo permite. Decimos qué hay que cambiar antes de que usted elija."),
        ("/care/cosmetic/bonding/", "/es/cuidado/estetica/adhesion/",
         "Bonding", "Adhesión dental",
         "A tooth-colored repair for a chip, a small gap, or a shape, often in one visit.",
         "Una reparación del color del diente para una astilla, un espacio pequeño o una forma, a menudo en una visita."),
        ("/care/cosmetic/white-spots/", "/es/cuidado/estetica/manchas-blancas/",
         "White spot treatment", "Manchas blancas",
         "We look first. Whitening alone does not always blend a chalky patch.",
         "Primero miramos. El blanqueamiento solo no siempre iguala una mancha blanca."),
        ("/care/orthodontics/aligners/", "/es/cuidado/ortodoncia/alineadores/",
         "Clear aligners (Invisalign)", "Alineadores transparentes (Invisalign)",
         "A series of clear trays, if the bite allows it. They only work when they are worn.",
         "Una serie de férulas transparentes, si la mordida lo permite. Solo funcionan si se usan."),
        ("/care/gums/gum-lift/", "/es/cuidado/encias/contorno/",
         "Gum lift", "Contorno de encía",
         "Gum contouring is offered. We explain the change before you choose.",
         "Ofrecemos el contorno de encía. Explicamos el cambio antes de que usted elija."),
        ("/care/missing-teeth/implants/", "/es/cuidado/dientes-ausentes/implantes/",
         "Implants", "Implantes",
         "Replace a missing tooth with a post in the bone, then a tooth, after the area has healed.",
         "Reemplazar un diente ausente con un poste en el hueso y después un diente, cuando la zona ha sanado."),
        ("/care/restorative/crowns/", "/es/cuidado/restauracion/coronas/",
         "Crowns", "Coronas",
         "A cover for a cracked or heavily filled tooth that needs more than a filling.",
         "Una cubierta para un diente fracturado o muy restaurado que necesita más que un empaste."),
    ]
    cards = []
    for en_url, es_url, title_en, title_es, text_en, text_es in services:
        url = en_url if en else es_url
        title = title_en if en else title_es
        text = text_en if en else text_es
        cards.append(f'<a class="card" href="{ctx.a(url)}"><h3>{e(title)}</h3><p>{e(text)}</p></a>')

    if en:
        hero_h = "A smile you're glad to share"
        hero_p = "These are real results from our own dentists. We will tell you what is realistic for your teeth before you choose."
        gallery_h = "From our dentists"
        gallery_p = "Real smiles from our own dentists. Every smile is different and your results will be your own."
        more = "See more on Instagram"
        view = "View on Instagram"
        watch = "Watch on Instagram"
        smiles_h = "Smiles from our offices"
        before, after = "Before", "After"
        follow_h = "Follow along"
        follow_p = "See more of the work, and the offices, on Instagram and Facebook."
        faq_h = "Common questions"
        faqs = [
            ("Does insurance cover cosmetic work?", "Often it does not. A part of the plan that treats a damaged tooth, such as a crown, may be partly covered. We check your plan and talk about the cost before we start."),
            ("Does whitening hurt?", "Some teeth feel sensitive for a few days. That usually fades."),
            ("How long do veneers or bonding last?", "It depends on the material, your bite, and habits such as grinding or what you drink. We will say what we expect for your teeth. We do not promise a number of years."),
            ("Will my result look like the photos?", "The photos show what is possible. Your result will be your own. They are not a promise."),
            ("How do I start?", "Book a visit. There is no pressure to decide that day."),
        ]
        cta_h = "Start with a visit"
        cta_p = "Call the office that is easiest, or request an appointment. Payson, Springville, and Spanish Fork."
        winward_credit = "Cosmetic dentist, Fellow of the Academy of General Dentistry"
        clark_credit = "Cosmetic dentistry and no-prep veneers, Springville"
    else:
        hero_h = "Una sonrisa que le alegra compartir"
        hero_p = "Son resultados reales de nuestros propios dentistas. Le diremos qué es realista para sus dientes antes de que elija."
        gallery_h = "De nuestros dentistas"
        gallery_p = "Sonrisas reales de nuestros propios dentistas. Cada sonrisa es distinta y su resultado será el suyo."
        more = "Ver más en Instagram"
        view = "Ver en Instagram"
        watch = "Ver en Instagram"
        smiles_h = "Sonrisas de nuestras oficinas"
        before, after = "Antes", "Después"
        follow_h = "Síganos"
        follow_p = "Vea más del trabajo, y de las oficinas, en Instagram y en Facebook."
        faq_h = "Preguntas frecuentes"
        faqs = [
            ("¿El seguro cubre el trabajo estético?", "A menudo no. Una parte del plan que trata un diente dañado, como una corona, puede cubrirse en parte. Revisamos su plan y hablamos del costo antes de empezar."),
            ("¿Duele el blanqueamiento?", "Algunos dientes se sienten sensibles por unos días. Eso suele pasar."),
            ("¿Cuánto duran las carillas o la adhesión?", "Depende del material, de su mordida y de hábitos como apretar los dientes o lo que bebe. Le diremos qué esperamos para sus dientes. No prometemos un número de años."),
            ("¿Mi resultado se verá como las fotos?", "Las fotos muestran lo que es posible. Su resultado será el suyo. No son una promesa."),
            ("¿Cómo empiezo?", "Reserve una visita. No hay presión para decidir ese día."),
        ]
        cta_h = "Empiece con una visita"
        cta_p = "Llame a la oficina que le quede más fácil, o pida una cita. Payson, Springville y Spanish Fork."
        winward_credit = "Dentista de estética, Fellow of the Academy of General Dentistry"
        clark_credit = "Odontología estética y carillas sin tallado, Springville"

    faq = "".join(
        f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs
    )
    phones = "".join(
        f'<a class="btn" href="tel:{office["tel"]}">{e(office["name"])} {e(office["phone"])}</a>'
        for office in offices
    )
    doctors = [
        ("Dr. Joe Winward", WINWARD, winward_credit, WINWARD_REELS),
        ("Dr. Matt Clark", CLARK, clark_credit, CLARK_POSTS),
    ]
    blocks = []
    for name, profile, credit, posts in doctors:
        grid = "".join(
            f'<article class="meet-clip">{_embed(e, url, view)}'
            f'<a class="btn secondary" href="{e(url)}" target="_blank" rel="noopener">{e(watch)}</a></article>'
            for url in posts
        )
        blocks.append(
            f'<h3>{e(name)}</h3>'
            f'<p>{e(credit)} <a href="{e(profile)}" target="_blank" rel="noopener">{e(profile)}</a></p>'
            f'<div class="meet-row">{grid}</div>'
            f'<p class="ctas"><a class="btn" href="{e(profile)}" target="_blank" rel="noopener">{e(more)}</a></p>'
        )
    pairs = []
    for left, right in SMILES:
        pairs.append(
            f'<figure class="ba">'
            f'<img src="{ctx.a("/assets/smiles/" + left)}" alt="{e(before)}" width="500" height="281" loading="lazy" decoding="async">'
            f'<img src="{ctx.a("/assets/smiles/" + right)}" alt="{e(after)}" width="500" height="281" loading="lazy" decoding="async">'
            f'<figcaption><span>{e(before)}</span><span>{e(after)}</span></figcaption>'
            f'</figure>'
        )
    follow = (
        f'<p class="ctas">'
        f'<a class="btn gold" href="{PRACTICE_IG}" target="_blank" rel="noopener">Instagram</a>'
        f'<a class="btn" href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a>'
        f'<a class="btn" href="{WINWARD}" target="_blank" rel="noopener">Dr. Joe Winward</a>'
        f'<a class="btn" href="{CLARK}" target="_blank" rel="noopener">Dr. Matt Clark</a>'
        f'</p>'
    )
    return (
        f'<section class="section"><div class="wrap"><div class="prose"><h1>{e(hero_h)}</h1><p>{e(hero_p)}</p></div>'
        f'<div class="grid cards">{"".join(cards)}</div></div></section>'
        f'<section class="section" data-ig-gallery><div class="wrap"><div class="prose"><h2>{e(gallery_h)}</h2><p>{e(gallery_p)}</p></div>'
        f'{"".join(blocks)}</div></section>'
        f'<section class="section"><div class="wrap"><h2>{e(smiles_h)}</h2><div class="ba-grid">{"".join(pairs)}</div></div></section>'
        f'<section class="section"><div class="wrap"><div class="prose"><h2>{e(follow_h)}</h2><p>{e(follow_p)}</p>{follow}</div></div></section>'
        f'<section class="section"><div class="wrap"><div class="prose"><h2>{e(faq_h)}</h2>{faq}</div></div></section>'
        f'<section class="section"><div class="wrap"><div class="prose"><h2>{e(cta_h)}</h2><p>{e(cta_p)}</p>{book(ctx)}'
        f'<div class="ctas">{phones}</div></div></div></section>'
        f'{_ig_loader()}'
    )


def _embed(e, url: str, view: str) -> str:
    return (
        f'<blockquote class="instagram-media" data-instgrm-permalink="{e(url)}" data-instgrm-version="14">'
        f'<a href="{e(url)}" target="_blank" rel="noopener">{e(view)}</a>'
        f'</blockquote>'
    )


def _ig_loader() -> str:
    return """
<script>
(function () {
  var root = document.querySelector("[data-ig-gallery]");
  if (!root) return;
  var started = false;
  function load() {
    if (started) return;
    started = true;
    var script = document.createElement("script");
    script.async = true;
    script.src = "https://www.instagram.com/embed.js";
    document.body.appendChild(script);
  }
  if (!("IntersectionObserver" in window)) {
    load();
    return;
  }
  var watcher = new IntersectionObserver(function (entries) {
    if (entries.some(function (entry) { return entry.isIntersecting; })) {
      load();
      watcher.disconnect();
    }
  }, {rootMargin: "240px"});
  watcher.observe(root);
})();
</script>
"""
