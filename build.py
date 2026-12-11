#!/usr/bin/env python3
"""Static site generator for INSIDE — Dental Center.

Edit the content below (prices, contacts, texts) and run:
    python3 build.py
It regenerates index.html, prices.html, contacts.html and 404.html.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
SITE_URL = "https://nevnineug.github.io/insidecenter/"  # change when a custom domain is connected

# --------------------------------------------------------------------------- #
# Business facts (taken from the original site)                               #
# --------------------------------------------------------------------------- #
PHONE_TEL = "+380961310682"
PHONE = "+38 (096) 131-06-82"
PHONE_SHORT = "096 131 06 82"
EMAIL = "inside.center.lviv@gmail.com"
INSTAGRAM = "https://instagram.com/inside.center"
INSTAGRAM_HANDLE = "inside.center"
FACEBOOK = "https://www.facebook.com/profile.php?id=100063778913870"
MAPS_URL = ("https://www.google.com.ua/maps/place/Inside+Dental+Center/@49.8037622,23.9743397,17z/"
            "data=!3m1!4b1!4m6!3m5!1s0x473ae75b7b72592d:0xce8eecb8dccfa21!8m2!3d49.8037588!4d23.9792052!16s%2Fg%2F11qn79d7c_")
MAPS_EMBED = "https://maps.google.com/maps?q=Inside%20Dental%20Center%2C%20%D0%9A%D1%83%D0%BB%D1%8C%D0%BF%D0%B0%D1%80%D0%BA%D1%96%D0%B2%D1%81%D1%8C%D0%BA%D0%B0%20230%D0%B0%2C%20%D0%9B%D1%8C%D0%B2%D1%96%D0%B2&ll=49.8037588,23.9792052&z=16&output=embed"
ADDRESS = "вул. Кульпарківська, 230а"
ADDRESS_FULL = "м. Львів, вул. Кульпарківська, 230а, ЖК «Фамілія»"
LANDMARK = "ЖК «Фамілія», орієнтир — 8 корпус"
HOURS = [("Пн–Пт", "9:00–19:00"), ("Сб", "9:00–14:00")]
HOURS_INLINE = "Пн–Пт 9:00–19:00 · Сб 9:00–14:00"

# --------------------------------------------------------------------------- #
# Price list (verbatim from the original "Ціни на послуги" page;              #
# only obvious typos were corrected)                                          #
# --------------------------------------------------------------------------- #
PRICES = [
    ("consultation", "Консультація", "Консультація та діагностика", [
        ("Консультація — огляд, складання плану лікування, попередній кошторис", "700 грн"),
        ("Рентген-знімок (Rtg)", "150 грн"),
    ]),
    ("prevention", "Профілактика", "Профілактика та гігієна", [
        ("Професійна гігієна ротової порожнини", "1 700 грн"),
        ("Профілактична гігієна з брекет-системою", "1 900 грн"),
        ("Профілактична гігієна після брекет-системи", "1 900 грн"),
        ("Ремінералізуюча аплікація Fluor Protector (дві щелепи)", "1 800 грн"),
        ("Ремінералізуюча аплікація Fluor Protector (1 зуб)", "300 грн"),
        ("Відбілювання зубів (дві щелепи)", "5 000 грн"),
        ("Капа (1 щелепа)", "1 800 грн"),
    ]),
    ("therapy", "Лікування зубів", "Лікування зубів", [
        ("Лікування карієсу (пломба)", "1 700–2 300 грн"),
        ("Художня реставрація переднього зуба", "2 900 грн"),
        ("Анестезія", "250 грн"),
        ("Кофердам", "100 грн"),
        ("Роторозширювач OptraGate", "100 грн"),
    ]),
    ("endo", "Ендодонтія", "Лікування кореневих каналів", [
        ("Первинна ендодонтія 1-канального зуба", "3 200 грн"),
        ("Первинна ендодонтія 2-канального зуба", "4 200 грн"),
        ("Первинна ендодонтія 3-канального зуба", "5 200 грн"),
        ("Вторинна ендодонтія 1-канального зуба", "3 900 грн"),
        ("Вторинна ендодонтія 2-канального зуба", "4 900 грн"),
        ("Вторинна ендодонтія 3-канального зуба", "5 900 грн"),
    ]),
    ("kids", "Дитяча", "Дитяча стоматологія", [
        ("Профілактична гігієна (дитяча)", "1 000 грн"),
        ("Дитяча гігієна (змінний прикус)", "1 100 грн"),
        ("Ремінералізуюча аплікація Fluor Protector (дві щелепи)", "1 100 грн"),
        ("Герметизація фісур", "950 грн"),
        ("Фотополімерна пломба, 1 рівень складності", "1 000 грн"),
        ("Фотополімерна пломба, 2 рівень складності", "1 200 грн"),
        ("Пломбування 1 кореневого каналу тимчасового зуба", "700 грн"),
        ("Пломбування кореневих каналів тимчасового моляра", "1 500 грн"),
        ("Видалення тимчасового зуба просте", "600 грн"),
        ("Видалення тимчасового зуба ускладнене", "900 грн"),
        ("Кофердам", "100 грн"),
        ("Роторозширювач OptraGate", "100 грн"),
        ("Аплікаційна анестезія", "100 грн"),
        ("Анестезія", "250 грн"),
    ]),
    ("ortho", "Ортодонтія", "Ортодонтичне лікування", [
        ("Консультація", "500 грн"),
        ("Консультація зі складанням плану лікування", "700 грн"),
        ("Брекет-система металева, лігатурна", "520 $"),
        ("Брекет-система металева, самолігуюча", "720 $"),
        ("Брекет-система керамічна, лігатурна", "650 $"),
        ("Брекет-система керамічна, самолігуюча", "850 $"),
        ("Контрольний огляд (активація)", "400 грн"),
        ("Зняття брекет-системи", "2 000 грн"),
        ("Фіксація ретейнера", "1 300 грн"),
        ("Ретенційна капа", "1 800 грн"),
    ]),
    ("prosthetics", "Протезування", "Протезування", [
        ("Коронка тимчасова CAD/CAM (фрезерована)", "1 500 грн"),
        ("Коронка металокерамічна", "4 700 грн"),
        ("Коронка цирконієва", "200 €"),
        ("Коронка цирконієва (художня робота з керамічним нанесенням)", "260 €"),
        ("Коронка керамічна E-max", "290 €"),
        ("Вінір", "290 €"),
        ("Протез повний знімний «Vertex»", "9 000 грн"),
        ("Протез частковий знімний «Vertex»", "7 500 грн"),
        ("Протез бюгельний", "540 $"),
        ("Протез акриловий", "7 900 грн"),
    ]),
    ("surgery", "Хірургія", "Хірургія та імплантація", [
        ("Видалення зуба", "1 400 грн"),
        ("Видалення зуба ускладнене", "1 800 грн"),
        ("Видалення 8 зуба", "2 100 грн"),
        ("Видалення 8 зуба ускладнене", "2 900 грн"),
        ("Видалення 8 зуба атипове", "3 900 грн"),
        ("Імплантація «Osstem» (1 етап, 1 імплантат)", "400 €"),
        ("Імплантація «Osstem» (2 етап: формувач + абатмент)", "80 €"),
        ("Коронка цирконієва на імплант", "220 €"),
        ("Імплантація «Straumann» (1 етап, 1 імплантат)", "700 €"),
        # NB: the original site lists this line as «Osstem»; most likely it refers to Straumann — confirm with the clinic.
        ("Імплантація «Osstem» (2 етап: формувач + абатмент)", "130 €"),
    ]),
]

# Home "services index": short descriptions are built only from the price list
SERVICES = [
    ("consultation", "Консультація та діагностика", "Огляд, складання плану лікування, попередній кошторис, рентген-знімок.", "Консультація", "700 грн"),
    ("prevention", "Профілактика та гігієна", "Професійна гігієна, ремінералізація Fluor Protector, відбілювання, гігієна з брекетами.", "Гігієна", "1 700 грн"),
    ("therapy", "Лікування зубів", "Лікування карієсу, художня реставрація переднього зуба, робота з кофердамом.", "Від", "1 700 грн"),
    ("endo", "Лікування кореневих каналів", "Первинна та вторинна ендодонтія 1-, 2- та 3-канальних зубів.", "Від", "3 200 грн"),
    ("kids", "Дитяча стоматологія", "Гігієна, герметизація фісур, лікування та видалення тимчасових зубів.", "Від", "950 грн"),
    ("ortho", "Ортодонтія", "Металеві та керамічні брекет-системи — лігатурні й самолігуючі, ретейнери, капи.", "Брекети від", "520 $"),
    ("prosthetics", "Протезування", "Цирконієві, металокерамічні та E-max коронки, вініри, знімні протези Vertex.", "Коронка від", "1 500 грн"),
    ("surgery", "Хірургія та імплантація", "Видалення зубів, зокрема зубів мудрості; імплантація Osstem та Straumann.", "Імплант від", "400 €"),
]
SERVICE_OPTIONS = [s[1] for s in SERVICES]

SERVICE_ICONS = {"consultation": "consult", "prevention": "sparkle", "therapy": "tooth", "endo": "root",
                 "kids": "child", "ortho": "braces", "prosthetics": "crown", "surgery": "implant"}

# --------------------------------------------------------------------------- #
# Icons (line icons, 24px grid)                                               #
# --------------------------------------------------------------------------- #
ICONS = {
    "phone": '<path d="M5 4h3.2l1.6 4-2 1.3a11 11 0 0 0 5 5l1.3-2 4 1.6V17a2 2 0 0 1-2 2A15 15 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "pin": '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "mail": '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="m4 7.5 8 5.5 8-5.5"/>',
    "instagram": '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="3.8"/><circle cx="17.2" cy="6.8" r=".7" fill="currentColor"/>',
    "facebook": '<path d="M14 8.5h2.5V5H14a3.5 3.5 0 0 0-3.5 3.5V11H8v3.5h2.5V21H14v-6.5h2.5L17 11h-3V9a.5.5 0 0 1 .5-.5z"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-ne": '<path d="M7 17 17 7M8 7h9v9"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    "shield": '<path d="M12 3.5 5 6v5.5c0 4.4 3 7.9 7 9 4-1.1 7-4.6 7-9V6l-7-2.5z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
    "protocol": '<rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M9 3.5V5h6V3.5M8.5 10h7M8.5 13.5h7M8.5 17h4"/>',
    "team": '<circle cx="9" cy="8.5" r="3"/><path d="M3.5 19c.5-3.3 2.7-5 5.5-5s5 1.7 5.5 5"/><circle cx="16.5" cy="9.5" r="2.4"/><path d="M15.5 14.2c2.6-.3 4.6 1.2 5 4.3"/>',
    "card": '<rect x="3" y="6" width="18" height="12.5" rx="2.5"/><path d="M3 10h18M7 15h4"/>',
    "layers": '<path d="m12 4 8.5 4.5L12 13 3.5 8.5 12 4z"/><path d="m3.5 12.5 8.5 4.5 8.5-4.5M3.5 16.5 12 21l8.5-4.5"/>',
    "heart": '<path d="M12 19.5s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 7.5 2.5c0 5.4-7.5 10-7.5 10z"/>',
    "tooth": '<path d="M8 3.8c1.6 0 2.4.8 4 .8s2.4-.8 4-.8c2.6 0 4 2 4 4.7 0 2.4-1 4-1.6 6.2-.6 2.4-.8 5.6-2.4 5.6-1.9 0-1.5-5-4-5s-2.1 5-4 5c-1.6 0-1.8-3.2-2.4-5.6C5 12.5 4 10.9 4 8.5 4 5.8 5.4 3.8 8 3.8z"/>',
    "root": '<path d="M8 3.8c1.6 0 2.4.8 4 .8s2.4-.8 4-.8c2.6 0 4 2 4 4.7 0 2.4-1 4-1.6 6.2-.6 2.4-.8 5.6-2.4 5.6-1.9 0-1.5-5-4-5s-2.1 5-4 5c-1.6 0-1.8-3.2-2.4-5.6C5 12.5 4 10.9 4 8.5 4 5.8 5.4 3.8 8 3.8z"/><path d="M10 8.5v3.5M14 8.5v3.5"/>',
    "consult": '<rect x="5" y="4" width="14" height="17" rx="2.5"/><path d="M9 4V3h6v1M9 12.5l2 2 4-4"/>',
    "sparkle": '<path d="M11 3.5l1.7 4.8 4.8 1.7-4.8 1.7L11 16.5l-1.7-4.8-4.8-1.7 4.8-1.7z"/><path d="M18 15l.7 1.8 1.8.7-1.8.7L18 20l-.7-1.8-1.8-.7 1.8-.7z"/>',
    "braces": '<rect x="3" y="7" width="18" height="10" rx="5"/><path d="M3 12h18M8 9.5v5M12 9.5v5M16 9.5v5"/>',
    "crown": '<path d="M4 18h16M5.2 18 4 8l4.5 3.5L12 5l3.5 6.5L20 8l-1.2 10"/>',
    "implant": '<path d="M8 3.5h8l-1 4H9z"/><path d="M9.5 7.5h5M9.8 10.5h4.4M10.2 13.5h3.6M10.6 16.5h2.8M12 16.5V20.5"/>',
    "child": '<circle cx="12" cy="6" r="2.6"/><path d="M7 12.5c1.5-2 3-2.7 5-2.7s3.5.7 5 2.7M9.5 21l.5-6.5h4l.5 6.5"/>',
    "car": '<path d="M5 16.5V12l1.8-4.5h10.4L19 12v4.5M3.5 12h17v4.5h-17z"/><circle cx="7.5" cy="17.5" r="1.5"/><circle cx="16.5" cy="17.5" r="1.5"/>',
    "bus": '<rect x="5" y="3.5" width="14" height="14" rx="2.5"/><path d="M5 11h14M8 17.5V20M16 17.5V20"/><circle cx="8.5" cy="14.3" r=".7" fill="currentColor"/><circle cx="15.5" cy="14.3" r=".7" fill="currentColor"/>',
    "chat": '<path d="M20 12a8 8 0 0 1-11.7 7.1L4 20l1-4.1A8 8 0 1 1 20 12z"/>',
}


def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()) + "</defs></svg>"

BRAND_LINE_PATH = ("M-20 210 C 140 120, 260 262, 420 190 S 700 58, 860 150 C 930 190, 985 205, 1015 172 "
                   "C 1042 142, 1012 104, 982 126 C 952 148, 978 198, 1045 200 C 1105 202, 1160 178, 1230 140")


def brand_line():
    return (f'<svg class="brand-line draw" viewBox="0 0 1200 300" aria-hidden="true" focusable="false">'
            f'<path d="{BRAND_LINE_PATH}"/></svg>')


def pic(name, alt, sizes, eager=False, w=1600, h=1200):
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    srcset = f"assets/img/{name}-480.webp 480w, assets/img/{name}-960.webp 960w, assets/img/{name}-1600.webp 1600w"
    return (f'<img src="assets/img/{name}-960.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{escape(alt)}" {loading}>')


def btn(label, cls="btn-primary", book=None, href=None, bubble=True, size="", ext=False, arrow="arrow"):
    b = f'<span class="bubble">{icon(arrow)}</span>' if bubble else ""
    c = f"btn {cls} {size}".strip()
    if href:
        target = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a class="{c}" href="{href}"{target}><span class="btn-label">{label}</span>{b}</a>'
    data = f' data-book="{escape(book)}"' if book else " data-book"
    return f'<button class="{c}" type="button"{data}><span class="btn-label">{label}</span>{b}</button>'


# --------------------------------------------------------------------------- #
# Shared chrome                                                                #
# --------------------------------------------------------------------------- #
NAV = [("index.html#services", "Послуги", "services"), ("index.html#about", "Про центр", "about"),
       ("prices.html", "Ціни", "prices"), ("contacts.html", "Контакти", "contacts")]


def head(title, desc, page, preload_img=None):
    jsonld = {
        "@context": "https://schema.org", "@type": "Dentist",
        "name": "INSIDE — Центр стоматології", "alternateName": "Inside Dental Center",
        "url": SITE_URL, "image": SITE_URL + "assets/img/og-image.jpg", "logo": SITE_URL + "assets/img/icon-512.png",
        "telephone": PHONE_TEL, "email": EMAIL, "priceRange": "₴₴", "currenciesAccepted": "UAH",
        "address": {"@type": "PostalAddress", "streetAddress": "вул. Кульпарківська, 230а (ЖК «Фамілія»)",
                    "addressLocality": "Львів", "addressCountry": "UA"},
        "geo": {"@type": "GeoCoordinates", "latitude": 49.8037588, "longitude": 23.9792052},
        "hasMap": MAPS_URL,
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "19:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "14:00"}],
        "sameAs": [INSTAGRAM, FACEBOOK], "medicalSpecialty": ["Dentistry"],
    }
    url = SITE_URL + ("" if page == "home" else f"{page}.html")
    pre = (f'\n  <link rel="preload" as="image" href="assets/img/{preload_img}-960.webp" imagesrcset="assets/img/{preload_img}-480.webp 480w, '
           f'assets/img/{preload_img}-960.webp 960w, assets/img/{preload_img}-1600.webp 1600w" imagesizes="(min-width: 1040px) 42vw, 100vw">') if preload_img else ""
    robots = '\n  <meta name="robots" content="noindex">' if page == "404" else ""
    return f'''<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}">{robots}
  <meta name="theme-color" content="#f4f7f9">
  <meta name="format-detection" content="telephone=no">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="uk_UA">
  <meta property="og:site_name" content="INSIDE — Центр стоматології">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE_URL}assets/img/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="assets/img/favicon-64.png">
  <link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
  <link rel="manifest" href="site.webmanifest">
  <link rel="preload" href="assets/fonts/onest-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/onest-latin.woff2" as="font" type="font/woff2" crossorigin>{pre}
  <link rel="stylesheet" href="assets/css/fonts.css">
  <link rel="stylesheet" href="assets/css/main.css">
  <script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>'''


def header(page):
    items = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if key == page else ""}>{label}</a></li>' for href, label, key in NAV)
    mm = "".join(f'<a href="{href}">{label}{icon("arrow")}</a>' for href, label, _ in NAV)
    return f'''<body>
{SPRITE}
<a class="skip-link" href="#main">Перейти до вмісту</a>
<header class="site-header">
  <div class="container">
    <div class="header-inner">
      <a class="brand" href="index.html" aria-label="INSIDE Dental Center — на головну">
        <img src="assets/img/logo-h-ink.png" width="640" height="174" alt="INSIDE Dental Center">
      </a>
      <nav class="main-nav" aria-label="Головне меню"><ul>{items}</ul></nav>
      <div class="header-actions">
        <a class="header-phone" href="tel:{PHONE_TEL}" aria-label="Зателефонувати {PHONE}">{icon("phone")}<span>{PHONE_SHORT}</span></a>
        <a class="icon-call" href="tel:{PHONE_TEL}" aria-label="Зателефонувати {PHONE}">{icon("phone")}</a>
        {btn("Записатися", size="btn-sm", bubble=False)}
        <button class="burger" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Відкрити меню"><span></span></button>
      </div>
    </div>
  </div>
</header>
<div class="mm-overlay" aria-hidden="true"></div>
<div class="mobile-menu" id="mobile-menu" aria-hidden="true">
  <nav aria-label="Мобільне меню">{mm}</nav>
  <div class="mm-foot">
    <div class="mm-contact"><span>{HOURS_INLINE}</span><a href="tel:{PHONE_TEL}">{PHONE}</a><span>{ADDRESS}, {LANDMARK}</span></div>
    {btn("Записатися на консультацію", size="btn-block")}
  </div>
</div>
'''


def lead_form(fid, title=None, sub=None, comment=True):
    opts = "".join(f'<option value="{escape(o)}">{escape(o)}</option>' for o in SERVICE_OPTIONS)
    comment_html = f'''
      <div class="field">
        <label for="{fid}-comment">Коментар <span class="muted">(необов’язково)</span></label>
        <textarea class="textarea" id="{fid}-comment" name="comment" rows="3" placeholder="Що турбує або який час вам зручний"></textarea>
      </div>''' if comment else ""
    heading = f'<h3>{title}</h3><p class="sub">{sub}</p>' if title else ""
    return f'''<div class="form-wrap">
    {heading}
    <form class="form" data-lead aria-label="Запис на прийом">
      <div class="form-row">
        <div class="field">
          <label for="{fid}-name">Ваше ім’я <span class="req" aria-hidden="true">*</span></label>
          <input class="input" id="{fid}-name" name="name" type="text" autocomplete="name" required placeholder="Як до вас звертатися" aria-describedby="{fid}-name-err">
          <span class="error" id="{fid}-name-err" role="alert"></span>
        </div>
        <div class="field">
          <label for="{fid}-phone">Телефон <span class="req" aria-hidden="true">*</span></label>
          <input class="input" id="{fid}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="+38 (0__) ___-__-__" aria-describedby="{fid}-phone-err">
          <span class="error" id="{fid}-phone-err" role="alert"></span>
        </div>
      </div>
      <div class="field">
        <label for="{fid}-service">Послуга</label>
        <select class="select" id="{fid}-service" name="service">
          <option value="Ще не знаю — потрібна консультація">Ще не знаю — потрібна консультація</option>{opts}
        </select>
      </div>{comment_html}
      <input type="text" name="_honey" tabindex="-1" autocomplete="off" class="sr-only" aria-hidden="true">
      <div class="form-status" aria-live="polite"></div>
      <button class="btn btn-primary btn-lg btn-block" type="submit"><span class="btn-label">Надіслати заявку</span><span class="bubble">{icon("arrow")}</span></button>
      <p class="consent">Натискаючи кнопку, ви погоджуєтеся на обробку персональних даних для зв’язку з вами.</p>
      <p class="form-alt">Або зателефонуйте: <a href="tel:{PHONE_TEL}">{PHONE}</a></p>
    </form>
    <div class="form-success" aria-live="polite">
      <div class="tick">{icon("check")}</div>
      <h3>Дякуємо<span data-success-name></span>!</h3>
      <p>Заявку отримано. Ми зателефонуємо вам, щоб підібрати зручний час візиту. Графік роботи: {HOURS_INLINE}.</p>
    </div>
  </div>'''


def booking_section(fid="booking"):
    hours = " · ".join(f"{d} {t}" for d, t in HOURS)
    return f'''<section class="section" id="booking" aria-labelledby="booking-title">
  <div class="container">
    <div class="booking-panel on-brand" data-reveal>
      {brand_line()}
      <div class="booking-info">
        <span class="label">Запис на прийом</span>
        <h2 class="h2" id="booking-title">Почніть з <em>консультації</em> — отримайте зрозумілий план лікування</h2>
        <p class="lead">Залиште заявку — ми передзвонимо, підберемо зручний час і відповімо на запитання. На консультації лікар проведе огляд, складе план лікування та попередній кошторис.</p>
        <ul class="contact-list">
          <li><span class="ic">{icon("phone")}</span><div><span class="k">Телефон</span><a class="v" href="tel:{PHONE_TEL}">{PHONE}</a></div></li>
          <li><span class="ic">{icon("clock")}</span><div><span class="k">Графік роботи</span><span class="v">{hours}</span></div></li>
          <li><span class="ic">{icon("pin")}</span><div><span class="k">Адреса</span><a class="v" href="{MAPS_URL}" target="_blank" rel="noopener">{ADDRESS}, {LANDMARK}</a></div></li>
        </ul>
      </div>
      <div class="form-card">
        {lead_form(fid, title="Записатися на консультацію", sub="Заповнення займе менше хвилини.")}
      </div>
    </div>
  </div>
</section>'''


def footer():
    nav = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l, _ in NAV)
    svc = "".join(f'<li><a href="prices.html#{k}">{t}</a></li>' for k, t, *_ in SERVICES[:6])
    hours = "".join(f"<li><span>{d}: {t}</span></li>" for d, t in HOURS)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="assets/img/logo-h-ink.png" width="640" height="174" alt="INSIDE Dental Center" loading="lazy">
        <p>Центр стоматології у Львові. Лікування за європейськими протоколами та стандартами МОЗ.</p>
        <div class="socials">
          <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram INSIDE">{icon("instagram")}</a>
          <a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook INSIDE">{icon("facebook")}</a>
          <a href="mailto:{EMAIL}" aria-label="Написати на e-mail">{icon("mail")}</a>
        </div>
      </div>
      <div class="footer-col"><h3>Навігація</h3><ul>{nav}</ul></div>
      <div class="footer-col"><h3>Послуги</h3><ul>{svc}</ul></div>
      <div class="footer-col">
        <h3>Контакти</h3>
        <ul>
          <li><a class="big" href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{MAPS_URL}" target="_blank" rel="noopener">{ADDRESS_FULL}</a></li>
          {hours}
        </ul>
      </div>
    </div>
    <div class="footer-word" aria-hidden="true">INSIDE</div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Центр стоматології INSIDE</span>
      <a href="#main">Нагору ↑</a>
    </div>
  </div>
</footer>
<div class="action-bar" role="region" aria-label="Швидкі дії">
  <a class="btn btn-call" href="tel:{PHONE_TEL}" aria-label="Зателефонувати">{icon("phone")}</a>
  {btn("Записатися на прийом")}
</div>
<dialog class="dialog" id="book-dialog" aria-labelledby="dlg-title">
  <div class="dialog-head">
    <h2 id="dlg-title">Запис на прийом</h2>
    <p>Залиште контакти — ми передзвонимо та підберемо зручний час.</p>
    <button class="dialog-close" type="button" data-close aria-label="Закрити">{icon("close")}</button>
  </div>
  <div class="dialog-body">
    {lead_form("dlg")}
  </div>
</dialog>
<script src="assets/js/config.js"></script>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''


# --------------------------------------------------------------------------- #
# Pages                                                                        #
# --------------------------------------------------------------------------- #
def page_home():
    k0, t0, d0, pl0, p0 = SERVICES[0]
    cards = "".join(f'''
      <a class="svc-card" href="prices.html#{k}" data-reveal style="--d:{(i % 4) * 0.05:.2f}s">
        <div class="top"><span class="ic">{icon(SERVICE_ICONS[k])}</span><span class="circle-btn" aria-hidden="true">{icon("arrow-ne")}</span></div>
        <h3>{t}</h3>
        <p>{d}</p>
        <div class="price"><small>{pl.lower() if pl.lower().startswith("від") or pl.endswith("від") else pl.lower()}</small><b>{p}</b></div>
      </a>''' for i, (k, t, d, pl, p) in enumerate(SERVICES[1:]))

    faq = [
        ("Скільки коштує консультація?",
         "<p>Консультація коштує <b>700 грн</b> і включає огляд, складання плану лікування та попередній кошторис. Рентген-знімок (Rtg) — 150 грн.</p>"
         "<p>Консультація ортодонта — 500 грн, зі складанням плану лікування — 700 грн.</p>"),
        ("Чи можна оплатити лікування частинами?",
         "<p>Так. Доступні сервіси «Оплата частинами» та «Покупка частинами» від monobank — 0% без переплат, до 6 платежів.</p>"),
        ("Чи лікуєте ви дітей?",
         "<p>Так. Перший похід до стоматолога надзвичайно важливий — від нього залежить усе подальше лікування дитини. Ми знаємо, як створити атмосферу безпеки і стати для дитини не тільки хорошим лікарем, а й другом.</p>"
         "<p>Дитяча гігієна — від 1 000 грн, герметизація фісур — 950 грн. <a href=\"prices.html#kids\">Усі ціни на дитячу стоматологію</a></p>"),
        ("Які імпланти та брекет-системи ви встановлюєте?",
         "<p>Імплантація — системами <b>Osstem</b> (від 400 €) та <b>Straumann</b> (від 700 €). Брекет-системи — металеві та керамічні, лігатурні й самолігуючі (від 520 $).</p>"),
        ("Як забезпечується безпека лікування?",
         "<p>Лікування проводиться за європейськими протоколами та стандартами МОЗ. Ми дотримуємося 8 рівнів стерилізації та дезінфекції — ваше здоров’я та безпека для нас пріоритет.</p>"),
        ("Де ви знаходитесь і як вас знайти?",
         f"<p>{ADDRESS_FULL}, орієнтир — 8 корпус. Працюємо: {HOURS_INLINE}.</p><p><a href=\"contacts.html#route\">Схема проїзду та карта</a></p>"),
    ]
    faq_html = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div class="ans">{a}</div></details>'
        for i, (q, a) in enumerate(faq))
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a.replace('<p>', '').replace('</p>', ' ').replace('<b>', '').replace('</b>', '')}}
        for q, a in faq]}

    body = f'''<main id="main">
<section class="hero" aria-labelledby="hero-title">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="container hero-grid">
    <div class="hero-copy">
      <span class="label on-white" data-reveal>Центр стоматології у Львові</span>
      <h1 class="h1" id="hero-title" data-reveal style="--d:.05s">Лікуємо зуби за<span class="h-img" aria-hidden="true"><img src="assets/img/doctor-480.webp" width="480" height="347" alt=""></span> <em>європейськими</em> протоколами</h1>
      <p class="lead" data-reveal style="--d:.1s">Команда вузькоспрямованих спеціалістів комплексно підходить до лікування і пропонує найкращі варіанти вирішення проблеми — від профілактики та дитячої стоматології до ортодонтії, протезування й імплантації.</p>
      <div class="hero-cta" data-reveal style="--d:.15s">
        {btn("Записатися на консультацію", book="Консультація та діагностика", size="btn-lg")}
        {btn("Ціни на послуги", cls="btn-secondary", href="prices.html", bubble=False, size="btn-lg")}
      </div>
      <div class="hero-meta" data-reveal style="--d:.2s">
        <span class="chip">{icon("clock")}<b>Пн–Пт</b> 9:00–19:00 · <b>Сб</b> 9:00–14:00</span>
        <span class="chip">{icon("card")}Оплата частинами <b>0%</b></span>
      </div>
    </div>
    <div class="hero-visual" data-reveal="fade" style="--d:.1s">
      <div class="hero-photo">
        {pic("hero", "Лікар центру INSIDE пояснює пацієнту результати рентгенівського знімка", "(min-width: 1040px) 42vw, 100vw", eager=True)}
      </div>
      <div class="float-card fc-price">
        <span class="k">Консультація</span>
        <span class="v">700 грн</span>
        <span class="s">Огляд, план лікування та попередній кошторис</span>
      </div>
      <div class="float-card fc-badge"><span class="ic">{icon("shield")}</span><span>Стандарти МОЗ та<br>європейські протоколи</span></div>
      <a class="float-card fc-loc" href="contacts.html#route">
        <span class="ic">{icon("pin")}</span>
        <span class="txt"><b>{ADDRESS}</b><span>{LANDMARK}</span></span>
        <span class="circle-btn" aria-hidden="true">{icon("arrow-ne")}</span>
      </a>
    </div>
  </div>
</section>

<section class="section-sm" aria-label="Наші переваги" style="padding-top:0">
  <div class="container">
    <ul class="stats">
      <li class="stat" data-reveal><span class="ic">{icon("protocol")}</span><div><b>Європейські протоколи</b><span>та стандарти МОЗ у кожному лікуванні</span></div></li>
      <li class="stat" data-reveal style="--d:.05s"><span class="ic">{icon("team")}</span><div><b>Вузькоспрямовані спеціалісти</b><span>кожен напрям веде профільний лікар</span></div></li>
      <li class="stat" data-reveal style="--d:.1s"><span class="ic">{icon("shield")}</span><div><b>8 рівнів стерилізації</b><span>та дезінфекції — безпека понад усе</span></div></li>
      <li class="stat" data-reveal style="--d:.15s"><span class="ic">{icon("card")}</span><div><b>Оплата частинами</b><span>0% без переплат, до 6 платежів</span></div></li>
    </ul>
  </div>
</section>

<section class="section" id="services" aria-labelledby="services-title" style="padding-top:clamp(2rem,3vw,3.5rem)">
  <div class="container">
    <div class="section-head split">
      <div class="head-main"><span class="label" data-reveal>Напрями лікування</span>
      <h2 class="h2" id="services-title" data-reveal>Уся стоматологія — <em>в одному центрі</em></h2></div>
      <p class="lead" data-reveal>Оберіть напрям, щоб побачити детальні ціни, або почніть з консультації — лікар підкаже оптимальне рішення.</p>
    </div>
    <div class="svc-grid">
      <div class="svc-card svc-feature" data-reveal>
        {brand_line()}
        <div>
          <div class="top"><span class="ic">{icon(SERVICE_ICONS[k0])}</span></div>
          <h3>Почніть з консультації та діагностики</h3>
        </div>
        <div style="display:grid;gap:1.1rem">
          <div class="incl"><span>Огляд</span><span>План лікування</span><span>Попередній кошторис</span><span>Рентген-знімок — 150 грн</span></div>
          <div class="price"><b>{p0}</b><small>консультація</small></div>
          <div class="actions">
            {btn("Записатися", cls="btn-white", book=t0)}
            {btn("Детальніше", cls="btn-glass", href="prices.html#consultation", bubble=False)}
          </div>
        </div>
      </div>{cards}
      <a class="svc-card svc-cta" href="prices.html" data-reveal style="--d:.15s">
        <div class="top"><span class="ic">{icon("search")}</span><span class="circle-btn" aria-hidden="true">{icon("arrow-ne")}</span></div>
        <h3>Повний прайс-лист</h3>
        <p>Понад 60 позицій із цінами та пошуком по послугах.</p>
      </a>
    </div>
  </div>
</section>

<section class="section bg-soft" id="about" aria-labelledby="about-title">
  <div class="container about">
    <figure class="about-media" data-reveal="fade">
      <div class="ph">{pic("doctor", "Лікарка центру INSIDE під час прийому пацієнта", "(min-width: 980px) 45vw, 100vw", w=1600, h=1157)}</div>
      <figcaption class="quote-card"><span class="ic">{icon("heart")}</span><p>Ваше здоров’я — наша найбільша цінність</p></figcaption>
    </figure>
    <div class="about-copy">
      <span class="label on-white" data-reveal>Про центр INSIDE</span>
      <h2 class="h2" id="about-title" data-reveal>Комплексний підхід і <em>команда</em> профільних лікарів</h2>
      <p class="body" data-reveal>Лікування проводиться за європейськими протоколами та стандартами МОЗ. Запорукою успішної роботи є команда вузькоспрямованих спеціалістів. Завдяки професійній команді ми комплексно підходимо до лікування і пропонуємо найкращі варіанти для вирішення проблеми.</p>
      <ul class="principles" data-reveal>
        <li>{icon("protocol")}<b>Європейські протоколи</b><span>Лікування за європейськими протоколами та стандартами МОЗ.</span></li>
        <li>{icon("team")}<b>Вузькоспрямовані спеціалісти</b><span>Команда, у якій кожен лікар — фахівець свого напряму.</span></li>
        <li>{icon("layers")}<b>Комплексний підхід</b><span>Розглядаємо проблему цілісно та пропонуємо найкращі варіанти її вирішення.</span></li>
        <li>{icon("heart")}<b>Увага до пацієнта</b><span>Враховуємо всі потреби пацієнтів — тому нам довіряють своє здоров’я.</span></li>
      </ul>
      <div data-reveal>{btn("Записатися на прийом")}</div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="std-title">
  <div class="container">
    <div class="section-head split">
      <div class="head-main"><span class="label" data-reveal>Стандарти INSIDE</span>
      <h2 class="h2" id="std-title" data-reveal>Безпека, комфорт і <em>точна діагностика</em></h2></div>
      <p class="lead" data-reveal>Те, що ви не завжди бачите під час візиту, але від чого залежить результат лікування.</p>
    </div>
    <div class="bento">
      <article class="photo-card b-1" data-reveal>
        {pic("sterile", "Стерилізація інструментів в автоклаві", "(min-width: 900px) 40vw, 100vw", w=1600, h=1600)}
        <div class="glass"><span class="n">01 — БЕЗПЕКА</span><h3>8 рівнів стерилізації та дезінфекції</h3><p>Ваше здоров’я та безпека — наш пріоритет.</p></div>
      </article>
      <article class="photo-card b-2" data-reveal style="--d:.08s">
        {pic("comfort", "Затишна зона очікування в центрі INSIDE", "(min-width: 900px) 56vw, 100vw", w=1600, h=1600)}
        <div class="glass"><span class="n">02 — КОМФОРТ</span><h3>Комфорт, який потрібен кожному</h3><p>Ми дбаємо про ваш спокій.</p></div>
      </article>
      <article class="photo-card b-3" data-reveal style="--d:.16s">
        {pic("diagnostics", "Лікар аналізує цифровий знімок зубів", "(min-width: 900px) 56vw, 100vw", w=1600, h=1600)}
        <div class="glass"><span class="n">03 — ДІАГНОСТИКА</span><h3>Якісна діагностика</h3><p>Запорука правильного лікування.</p></div>
      </article>
    </div>
  </div>
</section>

<section class="section bg-soft" aria-labelledby="duo-title">
  <div class="container">
    <div class="section-head center">
      <span class="label on-white" data-reveal>Профілактика та діти</span>
      <h2 class="h2" id="duo-title" data-reveal>Здорові зуби — <em>з перших років</em></h2>
    </div>
    <div class="duo">
      <article class="duo-card" data-reveal>
        <div class="ph">{pic("prevention", "Жінка чистить зуби перед дзеркалом", "(min-width: 900px) 48vw, 100vw", w=1600, h=899)}<span class="label">Профілактика</span></div>
        <div class="body">
          <h3 class="h3">Попередити — простіше, ніж лікувати</h3>
          <p>Ми навчаємо, як попередити захворювання зубів та ясен, і підбираємо індивідуальні засоби для ефективного домашнього догляду.</p>
          <ul class="mini-prices">
            <li><span>Професійна гігієна ротової порожнини</span><span>1 700 грн</span></li>
            <li><span>Ремінералізуюча аплікація Fluor Protector</span><span>1 800 грн</span></li>
            <li><span>Відбілювання зубів (дві щелепи)</span><span>5 000 грн</span></li>
          </ul>
          <div class="actions">{btn("Записатися на гігієну", book="Профілактика та гігієна")}<a class="link-arrow" href="prices.html#prevention">Усі ціни{icon("arrow")}</a></div>
        </div>
      </article>
      <article class="duo-card" data-reveal style="--d:.08s">
        <div class="ph">{pic("kids", "Мама з малюком у ванній кімнаті", "(min-width: 900px) 48vw, 100vw", w=1600, h=899)}<span class="label">Для дітей</span></div>
        <div class="body">
          <h3 class="h3">Лікар, який стає другом для дитини</h3>
          <p>Перший похід до стоматолога надзвичайно важливий — від нього залежить усе подальше лікування дитини. Ми знаємо, як створити атмосферу безпеки і стати не тільки хорошим лікарем, а й другом для вашої дитини.</p>
          <ul class="mini-prices">
            <li><span>Профілактична гігієна (дитяча)</span><span>1 000 грн</span></li>
            <li><span>Герметизація фісур</span><span>950 грн</span></li>
            <li><span>Фотополімерна пломба</span><span>від 1 000 грн</span></li>
          </ul>
          <div class="actions">{btn("Записати дитину", book="Дитяча стоматологія")}<a class="link-arrow" href="prices.html#kids">Усі ціни{icon("arrow")}</a></div>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="steps-title">
  <div class="container">
    <div class="section-head split">
      <div class="head-main"><span class="label" data-reveal>Перший візит</span>
      <h2 class="h2" id="steps-title" data-reveal>Чотири кроки до <em>здорової усмішки</em></h2></div>
      <div data-reveal>{btn("Записатися зараз")}</div>
    </div>
    <ol class="steps">
      <li class="step" data-reveal><span class="num">01</span><h3>Заявка або дзвінок</h3><p>Залиште заявку на сайті чи зателефонуйте — підберемо зручний час.</p></li>
      <li class="step" data-reveal style="--d:.06s"><span class="num">02</span><span class="tag">700 грн</span><h3>Консультація</h3><p>Огляд і, за потреби, рентген-знімок для точної діагностики.</p></li>
      <li class="step" data-reveal style="--d:.12s"><span class="num">03</span><h3>План і кошторис</h3><p>Лікар складає план лікування та попередній кошторис — ви знаєте вартість наперед.</p></li>
      <li class="step final" data-reveal style="--d:.18s"><span class="num">04</span><h3>Лікування</h3><p>Профільний спеціаліст проводить лікування. За бажанням — оплата частинами.</p></li>
    </ol>
  </div>
</section>

<section class="section-sm" aria-labelledby="pay-title" style="padding-top:0">
  <div class="container">
    <div class="pay" data-reveal>
      <div class="pay-copy">
        <span class="label on-white">Оплата частинами</span>
        <h2 class="h2" id="pay-title">Лікування зараз — <em>оплата частинами</em></h2>
        <p>Не відкладайте здоров’я на потім: розділіть вартість лікування на кілька платежів без переплат.</p>
        {btn("Дізнатися деталі", book="Ще не знаю — потрібна консультація")}
      </div>
      <div class="pay-logos">
        <div class="pay-logo"><img src="assets/img/pay-privat.png" width="572" height="166" alt="Оплата частинами" loading="lazy"><span>Сервіс «Оплата частинами»</span></div>
        <div class="pay-logo"><img src="assets/img/pay-mono.png" width="534" height="214" alt="Покупка частинами monobank" loading="lazy"><span><b>0%</b>monobank: без переплат, 6 платежів</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section bg-soft" aria-labelledby="faq-title">
  <div class="container faq-grid">
    <div class="faq-aside">
      <span class="label on-white" data-reveal>Питання та відповіді</span>
      <h2 class="h2" id="faq-title" data-reveal>Часті <em>запитання</em></h2>
      <div class="help-card" data-reveal>
        <div class="row"><span class="ic">{icon("chat")}</span><div><b>Не знайшли відповідь?</b><span>Зателефонуйте — підкажемо</span></div></div>
        {btn(PHONE, cls="btn-secondary", href="tel:" + PHONE_TEL, bubble=False)}
      </div>
    </div>
    <div class="faq" data-reveal>{faq_html}</div>
  </div>
</section>

{booking_section()}
</main>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
'''
    return (head("INSIDE — центр стоматології у Львові | Кульпарківська, 230а",
                 "Центр стоматології INSIDE у Львові: лікування за європейськими протоколами, гігієна, дитяча стоматологія, брекети, імплантація. Консультація — 700 грн.",
                 "home", preload_img="hero")
            + header("") + body + footer())


def page_prices():
    nav = "".join(f'<li><a href="#{k}">{short}</a></li>' for k, short, *_ in PRICES)
    cats = []
    for k, short, title, rows in PRICES:
        lis = "".join(f'<li><span class="nm">{escape(n)}</span><span class="pr">{escape(p)}</span></li>' for n, p in rows)
        svc_name = next((s[1] for s in SERVICES if s[0] == k), "")
        cats.append(f'''
      <section class="price-cat" id="{k}" data-name="{escape(title)} {escape(short)}" aria-labelledby="{k}-t">
        <div class="price-cat-head">
          <h2 id="{k}-t"><span class="ic">{icon(SERVICE_ICONS[k])}</span>{title} <span class="cnt">{len(rows)}</span></h2>
          {btn("Записатися", cls="btn-soft", book=svc_name, bubble=False, size="btn-sm")}
        </div>
        <ul class="price-rows">{lis}</ul>
      </section>''')

    body = f'''<main id="main">
<section class="page-hero" aria-labelledby="page-title">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="container">
    <ol class="crumbs" aria-label="Навігаційний ланцюжок"><li><a href="index.html">Головна</a></li><li aria-current="page">Ціни</li></ol>
    <div class="page-hero-row">
      <h1 class="h1" id="page-title" data-reveal>Ціни на <em>послуги</em></h1>
      <div class="page-hero-side" data-reveal>
        <p class="lead">Прозорий прайс-лист за всіма напрямами. Точний план лікування та попередній кошторис лікар складає на консультації.</p>
        <div class="btns">{btn("Записатися на консультацію", book="Консультація та діагностика")}</div>
      </div>
    </div>
  </div>
</section>

<section class="price-section" style="padding-bottom:clamp(3rem,2rem+3vw,5rem)">
  <div class="container">
    <div class="price-toolbar">
      <div class="bar">
        <nav class="cat-nav" aria-label="Категорії послуг"><ul>{nav}</ul></nav>
        <div class="price-search" role="search">
          {icon("search")}
          <label class="sr-only" for="price-search">Пошук послуги</label>
          <input id="price-search" type="search" placeholder="Знайти послугу…" autocomplete="off">
          <button class="clear" type="button" aria-label="Очистити пошук">{icon("close")}</button>
        </div>
      </div>
    </div>
    <div class="price-layout">
      <div class="price-list" data-prices>
        <p id="price-count" class="small muted" aria-live="polite" style="min-height:0;margin:0"></p>
        {"".join(cats)}
        <div class="price-empty">
          <p>За вашим запитом нічого не знайдено.</p>
          {btn("Запитати адміністратора", cls="btn-soft", bubble=False, size="btn-sm")}
        </div>
        <p class="price-note">Вартість окремих послуг вказана в доларах ($) або євро (€). Остаточна вартість лікування залежить від клінічної ситуації та визначається на консультації.</p>
      </div>
      <aside class="aside-sticky" aria-label="Запис і оплата">
        <div class="aside-card brand on-brand">
          <span class="label">Почніть з консультації</span>
          <span class="big">700 грн</span>
          <p>Огляд, складання плану лікування та попередній кошторис.</p>
          {btn("Записатися", cls="btn-white btn-block", book="Консультація та діагностика")}
          <a class="tel" href="tel:{PHONE_TEL}">або {PHONE}</a>
        </div>
        <div class="aside-card light">
          <b>Оплата частинами</b>
          <div class="row-logos"><img src="assets/img/pay-privat.png" width="572" height="166" alt="Оплата частинами" loading="lazy"><img src="assets/img/pay-mono.png" width="534" height="214" alt="Покупка частинами monobank" loading="lazy"></div>
          <p>monobank «Покупка частинами» — 0% без переплат, 6 платежів.</p>
        </div>
      </aside>
    </div>
  </div>
</section>

{booking_section()}
</main>
'''
    return (head("Ціни на стоматологічні послуги — INSIDE, Львів",
                 "Ціни INSIDE у Львові: консультація 700 грн, гігієна 1 700 грн, лікування карієсу, ендодонтія, брекети, коронки, імплантація Osstem і Straumann.",
                 "prices")
            + header("prices") + body + footer())


def page_contacts():
    hours = "".join(f"<dt>{d}</dt><dd>{t}</dd>" for d, t in HOURS)
    arrow = f'<span class="circle-btn" aria-hidden="true">{icon("arrow-ne")}</span>'
    body = f'''<main id="main">
<section class="page-hero" aria-labelledby="page-title">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="container">
    <ol class="crumbs" aria-label="Навігаційний ланцюжок"><li><a href="index.html">Головна</a></li><li aria-current="page">Контакти</li></ol>
    <div class="page-hero-row">
      <h1 class="h1" id="page-title" data-reveal>Наші <em>контакти</em></h1>
      <div class="page-hero-side" data-reveal>
        <p class="lead">Ми знаходимося у Львові: {ADDRESS_FULL} — орієнтир 8 корпус.</p>
        <div class="btns">
          {btn("Записатися на прийом")}
          {btn("Прокласти маршрут", cls="btn-secondary", href=MAPS_URL, ext=True, arrow="arrow-ne", bubble=False)}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section-sm" style="padding-top:0">
  <div class="container">
    <div class="contact-grid">
      <a class="c-card primary" href="tel:{PHONE_TEL}" data-reveal><div class="top"><span class="ic">{icon("phone")}</span>{arrow}</div><span class="k">Телефон</span><span class="v">{PHONE}</span><span class="s">Дзвоніть у робочий час</span></a>
      <div class="c-card" data-reveal style="--d:.05s"><div class="top"><span class="ic">{icon("clock")}</span></div><span class="k">Графік роботи</span><dl class="hours">{hours}</dl></div>
      <a class="c-card" href="{MAPS_URL}" target="_blank" rel="noopener" data-reveal style="--d:.1s"><div class="top"><span class="ic">{icon("pin")}</span>{arrow}</div><span class="k">Адреса</span><span class="v">{ADDRESS}</span><span class="s">{LANDMARK}</span></a>
      <a class="c-card" href="mailto:{EMAIL}" data-reveal><div class="top"><span class="ic">{icon("mail")}</span>{arrow}</div><span class="k">E-mail</span><span class="v" style="font-size:1.0625rem">{EMAIL}</span></a>
      <a class="c-card" href="{INSTAGRAM}" target="_blank" rel="noopener" data-reveal style="--d:.05s"><div class="top"><span class="ic">{icon("instagram")}</span>{arrow}</div><span class="k">Instagram</span><span class="v">@{INSTAGRAM_HANDLE}</span><span class="s">Новини та роботи центру</span></a>
      <a class="c-card" href="{FACEBOOK}" target="_blank" rel="noopener" data-reveal style="--d:.1s"><div class="top"><span class="ic">{icon("facebook")}</span>{arrow}</div><span class="k">Facebook</span><span class="v">INSIDE</span><span class="s">Сторінка центру</span></a>
    </div>
  </div>
</section>

<section class="section-sm" id="route" aria-labelledby="route-title">
  <div class="container route">
    <div class="route-copy" data-reveal>
      <span class="label on-white">Як дістатися</span>
      <h2 class="h2" id="route-title">Шлях до <em>INSIDE</em></h2>
      <ul class="route-steps">
        <li><span class="ic">{icon("pin")}</span><span>Центр розташований у ЖК «Фамілія» на вул. Кульпарківській, 230а. Орієнтир — <b>8 корпус</b>.</span></li>
        <li><span class="ic">{icon("bus")}</span><span>Пішки від зупинки біля ТЦ «Вікторія Гарденс» — повз ЖК «Місто Трав» до ЖК «Фамілія» (див. схему).</span></li>
        <li><span class="ic">{icon("car")}</span><span>Автомобілем — з вул. Кульпарківської, поруч із автомийкою та ЖК «Гелікон».</span></li>
      </ul>
      {btn("Відкрити в Google Maps", href=MAPS_URL, ext=True, arrow="arrow-ne")}
    </div>
    <div class="route-media" data-reveal="fade">
      <figure class="route-map-img">
        <img src="assets/img/route-map-960.webp" srcset="assets/img/route-map-480.webp 480w, assets/img/route-map-960.webp 960w" sizes="(min-width: 980px) 26vw, 100vw" width="1242" height="911" alt="Схема проїзду до центру INSIDE: від ТЦ «Вікторія Гарденс» та з вул. Кульпарківської до ЖК «Фамілія»" loading="lazy">
      </figure>
      <div class="gmap" data-src="{MAPS_EMBED}">
        <div class="gmap-facade">
          <span class="pin">{icon("pin")}</span>
          <p>Інтерактивна карта Google завантажиться після натискання.</p>
          <button class="btn btn-secondary btn-sm" type="button" data-map-load>Показати карту</button>
        </div>
      </div>
    </div>
  </div>
</section>

{booking_section()}
</main>
'''
    return (head("Контакти та як дістатися — INSIDE, Львів, Кульпарківська 230а",
                 f"INSIDE: Львів, {ADDRESS}, {LANDMARK}. Тел. {PHONE}. {HOURS_INLINE}. Схема проїзду та запис онлайн.",
                 "contacts")
            + header("contacts") + body + footer())


def page_404():
    body = f'''<main id="main">
<section class="nf">
  <div class="hero-bg" aria-hidden="true" style="position:absolute;inset:0;z-index:-1;background:radial-gradient(50% 60% at 50% 30%, rgba(143,178,195,.35), transparent 70%), linear-gradient(180deg,#f4f7f9,#fff)"></div>
  <div class="container inner">
    <p class="big">404</p>
    <h1 class="h2">Сторінку <em>не знайдено</em></h1>
    <p class="lead">Можливо, її було переміщено. Поверніться на головну або запишіться на прийом.</p>
    <div style="display:flex;gap:.6rem;flex-wrap:wrap;justify-content:center">
      {btn("На головну", href="index.html")}
      {btn("Записатися", cls="btn-secondary", bubble=False)}
    </div>
  </div>
</section>
</main>
'''
    return head("Сторінку не знайдено — INSIDE", "Сторінку не знайдено. Центр стоматології INSIDE, Львів.", "404") + header("") + body + footer()


def main():
    pages = {"index.html": page_home(), "prices.html": page_prices(), "contacts.html": page_contacts(), "404.html": page_404()}
    for name, html in pages.items():
        (ROOT / name).write_text(html, encoding="utf-8")
        print("built", name, len(html))
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE_URL}{p}</loc></url>\n" for p in ("", "prices.html", "contacts.html"))
        + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    main()
