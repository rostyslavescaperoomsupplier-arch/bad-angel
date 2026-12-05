#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator statycznej strony Salon Urody BAD ANGEL.
Tworzy: styles.css, index.html, strony usług (usluga-*.html),
strony mastrów (mistrz-*.html) oraz README z listą potrzebnych zdjęć.
Rezerwacja: Booksy albo (gdy BOOKSY_ON = False) Instagram salonu.
"""
import os
import re
import glob
import json
from datetime import date
from i18n import LANGS, LANG_LABEL, HTML_KEYS, REVIEWS, flat as _i18n_flat
from seo_content import SEO as CAT_SEO
from landing_content import LANDINGS

_ROOT = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_ROOT, "site_data.json"), encoding="utf-8") as _f:
    SITE_DATA = json.load(_f)
REVIEWS_COUNT = str(SITE_DATA["reviews"])
# Ocena i liczba opinii pochodza z profilu Booksy salonu (business 353903) i
# trafiaja tu przez sync_reviews.py. Nigdy nie wpisujemy ich na sztywno: te
# same liczby ida do znacznikow AggregateRating, a Google karze rozjazd miedzy
# tym, co deklaruje strona, a tym, co widzi klient przy rezerwacji.
RATING = str(SITE_DATA.get("rating", ""))
# Gwiazdki przy ocenie ogolnej rysujemy z tej samej liczby. Piec pelnych
# gwiazdek obok "4.4" to obietnica, ktorej dane nie potwierdzaja — zaokraglamy
# do najblizszej pelnej, tak jak robi to Booksy.
STARS = ("★" * round(float(RATING)) + "☆" * (5 - round(float(RATING)))) if RATING else "★★★★★"

def _fill_rating(obj):
    """{RATING} w tekstach landingow — ta sama liczba co w reszcie serwisu."""
    if isinstance(obj, str):
        return obj.replace("{RATING}", RATING).replace("{REVIEWS}", REVIEWS_COUNT)
    if isinstance(obj, list):
        return [_fill_rating(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _fill_rating(v) for k, v in obj.items()}
    return obj


LANDINGS = _fill_rating(LANDINGS)

I18N = _i18n_flat()
for _key, _langs in I18N.items():
    for _lang, _text in _langs.items():
        if isinstance(_text, str):
            _langs[_lang] = (_text.replace("{REVIEWS}", REVIEWS_COUNT)
                                  .replace("{RATING}", RATING))

# Jezyk aktualnie generowanej strony. Polski jest jezykiem glownym: lezy
# w korzeniu (te same nazwy plikow co dotad, zeby nie stracic zaindeksowanych
# adresow), reszta w /uk/, /ru/, /en/.
CUR = "pl"
OG_LOCALE = {"pl": "pl_PL", "uk": "uk_UA", "ru": "ru_RU", "en": "en_US"}


def P(key):
    """Tekst w jezyku aktualnie budowanej strony (z fallbackiem na polski)."""
    e = I18N.get(key)
    if not e:
        return ""
    return e.get(CUR) or e.get("pl", "")


def T(d):
    """Tekst z gotowego slownika {pl,uk,ru,en} w jezyku budowanej strony.

    Dluzsze akapity SEO nie ida do translations.js — kazdy jezyk ma wlasny
    URL, wiec nie ma czego podmieniac w przegladarce, a plik JS zostaje maly.
    """
    return d.get(CUR) or d.get("pl", "")


def U(page=""):
    """Adres strony w aktualnym jezyku, np. U('portfolio.html') -> /uk/portfolio.html"""
    return ("/" if CUR == "pl" else f"/{CUR}/") + page


def U_lang(lang, page=""):
    return ("/" if lang == "pl" else f"/{lang}/") + page


def A(path):
    """Zasoby sa wspolne dla wszystkich jezykow, wiec zawsze absolutnie."""
    return "/" + path.lstrip("/")

ROOT = os.path.dirname(os.path.abspath(__file__))
VER = "22"  # cache-busting wersja dla styles.css / translations.js / app.js
BOOKSY = "https://badangel86.booksy.com/a/"
# Numer telefonu — mocny sygnal lokalny (NAP) dla Google. Uzupelnic!
PHONE = ""
IG = "https://www.instagram.com/badangel_wyzwolenia"
# Booksy tymczasowo wylaczone (2026-12-05): przyciski rezerwacji prowadza na
# Instagram, link "Booksy" w stopce i przycisk "Wszystkie opinie" znikaja.
# Zeby wrocic: BOOKSY_ON = True, przywrocic teksty z commita "Booksy off"
# (i18n.py, seo_content.py, landing_content.py) i przebudowac.
BOOKSY_ON = False
BOOK = BOOKSY if BOOKSY_ON else IG
FB = "https://www.facebook.com/"

# Domena własna: badangelsalonpiękności.pl (punycode dla DNS/GitHub Pages).
DOMAIN = "xn--badangelsalonpiknoci-iwc96l.pl"
SITE_URL = f"https://{DOMAIN}" if DOMAIN else "https://rostyslavescaperoomsupplier-arch.github.io/bad-angel"
OG_IMAGE = f"{SITE_URL}/assets/feature-nails.jpg"

# ---------------------------------------------------------------------------
# DANE
# ---------------------------------------------------------------------------

# Kategorie usług. slug -> plik usluga-<slug>.html, zdjęcie assets/usluga-<slug>.jpg
CATEGORIES = [
    dict(slug="manicure", name="Manicure", tag="Dłonie",
         lead="Precyzyjne dłonie na każdą okazję",
         intro="Manicure klasyczny, hybrydowy i japoński oraz przedłużanie żelem w każdej długości. "
               "Dbałość o skórki, trwałość koloru i wykończenie dopracowane w detalu.",
         items=[
             ("Manicure klasyczny", "Opiłowanie, odsunięcie i usunięcie skórek, emulsja zmiękczająca.", "1 g", "od 90 zł"),
             ("Manicure + lakier", "Obrobienie skórek, baza i lakier hybrydowy.", "1 g 30 min", "od 99 zł"),
             ("Manicure higieniczny", "", "1 g 30 min", "99 zł"),
             ("Manicure męski", "", "1 g 30 min", "99 zł"),
             ("Manicure japoński", "Pielęgnacja odżywcza pastą i pudrem.", "1 g 30 min", "108 zł"),
             ("Manicure hybryda", "Opracowanie skórek, skrócenie paznokci, odżywka proteinowa.", "1 g 30 min", "od 117 zł"),
             ("Manicure hybrydowy", "", "2 g", "60 zł"),
             ("Żel na naturalną płytkę", "Wzmocnienie i wyrównanie naturalnej płytki żelem.", "2 g 30 min", "80 zł"),
             ("Odnowa żelowa długość 1/2", "", "2 g", "od 135 zł"),
             ("Odnowa żelowa długość 3/4", "Skórki, utwardzenie żelowe, lakier hybrydowy.", "2 g 30 min", "od 153 zł"),
             ("Przedłużanie paznokci długość 1", "Utwardzenie żelem i lakier hybrydowy.", "1 g 30 min", "od 153 zł"),
             ("Przedłużenie paznokci długość 2/3", "", "2 g", "171 zł"),
             ("Przedłużenie paznokci długość 3/4", "", "2 g 30 min", "180 zł"),
             ("Przedłużenie paznokci długość 4/5", "", "3 g", "189 zł"),
             ("Rekonstrukcja jednego paznokcia", "Piłowanie, utwardzanie, polerowanie, lakier hybrydowy.", "15 min", "od 9 zł"),
         ]),
    dict(slug="pedicure", name="Pedicure", tag="Stopy",
         lead="Zadbane stopy od pierwszego kroku",
         intro="Opracowanie stóp i paznokci w komfortowej atmosferze. "
               "Od klasyki po pełny zabieg hybrydowy z pielęgnacją pięt.",
         items=[
             ("Pedicure klasyczny z obramieniem skórek", "Opracowanie palców i skórek.", "1 g", "od 99 zł"),
             ("Pedicure męski", "", "1 g", "108 zł"),
             ("Pedicure z lakierem klasycznym", "", "1 g 20 min", "od 108 zł"),
             ("Pedicure hybrydowy (bez pięt)", "", "1 g 20 min", "od 135 zł"),
             ("Pedicure hybrydowy ze stopą", "Pełne opracowanie z pielęgnacją pięt.", "1 g 30 min", "od 153 zł"),
             ("Pedicure higieniczny", "", "1 g", "50 zł"),
             ("Pedicure hybrydowy z opracowaniem stopy", "", "2 g 30 min", "120 zł"),
             ("Pedicure hybryda (bez stóp)", "", "2 g 30 min", "100 zł"),
         ]),
    dict(slug="rzesy", name="Przedłużanie rzęs", tag="Spojrzenie",
         lead="Spojrzenie, które przyciąga uwagę",
         intro="Przedłużanie rzęs w objętościach od 1:1 do 5:1. "
               "Naturalny lub wyrazisty efekt dobrany do kształtu oka.",
         items=[
             ("Metoda 1:1", "Efekt naturalny.", "1 g 50 min", "135 zł"),
             ("Metoda 2:1", "", "2 g", "144 zł"),
             ("Metoda 3:1", "", "2 g 15 min", "153 zł"),
             ("Metoda 4:1", "", "2 g 30 min", "od 162 zł"),
             ("Metoda 5:1", "Efekt maksymalnej objętości.", "2 g 30 min", "171 zł"),
             ("Uzupełnienie 1:1 (do 3 tygodni)", "", "1 g 50 min", "126 zł"),
             ("Ściągnięcie rzęs (bez założenia)", "", "15 min", "od 36 zł"),
         ]),
    dict(slug="brwi", name="Brwi i rzęsy", tag="Brwi & Laminacja",
         lead="Naturalna oprawa oka",
         intro="Regulacja, geometria i koloryzacja brwi henną pudrową oraz laminacja z botoksem. "
               "Podkreślamy urodę, dbając o kondycję włosków.",
         items=[
             ("Regulacja brwi + geometria", "Wosk lub pęseta, korekta kształtu.", "20 min", "od 45 zł"),
             ("Regulacja brwi + geometria + farbka", "Henna marokańska / pudrowa.", "45 min", "od 72 zł"),
             ("Korekta brwi (bez farbowania)", "Geometria bez regulacji.", "25 min", "od 45 zł"),
             ("Laminacja brwi + botox", "", "1 g", "od 90 zł"),
             ("Laminacja brwi + botox + koloryzacja", "Stylizacja i regeneracja włosków.", "1 g", "od 117 zł"),
             ("Laminacja rzęs", "", "1 g 30 min", "144 zł"),
         ]),
    dict(slug="masaz", name="Masaż", tag="Ciało & Relaks",
         lead="Chwila wytchnienia dla ciała",
         intro="Masaże relaksacyjne, lecznicze i pielęgnacyjne. "
               "Od kręgosłupa po twarz, dopasowane do Twoich potrzeb.",
         items=[
             ("Masaż kręgosłupa (kobiety)", "", "30 min", "72 zł"),
             ("Masaż kręgosłupa (mężczyźni)", "", "45 min", "117 zł"),
             ("Masaż całego ciała (kobiety)", "", "1 g 30 min", "162 zł"),
             ("Masaż całego ciała (mężczyźni)", "", "1 g 30 min", "207 zł"),
             ("Masaż miodem", "Detoksykacja i ujędrnienie.", "30 min", "117 zł"),
             ("Masaż twarzy + peeling + maska + krem", "", "50 min", "144 zł"),
             ("Masaż antycellulitowy", "", "1 g", "162 zł"),
             ("Masaż karku, głowy i szyi", "", "30 min", "72 zł"),
             ("Masaż stóp", "", "20 min", "72 zł"),
             ("Masaż rąk", "", "20 min", "72 zł"),
             ("Masaż twarzy", "", "30 min", "81 zł"),
         ]),
    dict(slug="spa", name="SPA dłoni i stóp", tag="Pielęgnacja",
         lead="Regeneracja dla zmęczonych dłoni",
         intro="Zabiegi parafinowe i SPA głęboko nawilżają, wygładzają i poprawiają krążenie. "
               "Idealne dla suchej, zmęczonej skóry dłoni.",
         items=[
             ("SPA parafinowe po innej usłudze", "Kąpiel parafinowa i krem regenerujący.", "30 min", "od 72 zł"),
             ("SPA (peeling, parafina, masaż, krem)", "Pełny rytuał pielęgnacyjny dłoni.", "50 min", "od 90 zł"),
         ]),
    dict(slug="blizny", name="Blizny i rozstępy", tag="Zabiegi specjalne",
         lead="Skóra gładsza po zabiegu",
         intro="Profesjonalna redukcja blizn i rozstępów. "
               "Zauważalny efekt już po pierwszym zabiegu, dobierany indywidualnie.",
         items=[
             ("Redukcja blizn do 5 cm", "", "45 min", "359,10 zł"),
             ("Redukcja blizn do 10 cm", "", "1 g", "449,10 zł"),
             ("Redukcja blizn większych", "", "1 g 30 min", "539,10 zł"),
             ("Redukcja rozstępów biustu", "", "45 min", "449,10 zł"),
             ("Redukcja rozstępów pośladki", "", "1 g 30 min", "490,50 zł"),
             ("Redukcja rozstępów ręce", "", "1 g", "494,10 zł"),
             ("Redukcja rozstępów uda", "", "1 g 10 min", "584,10 zł"),
             ("Redukcja rozstępów boki", "", "1 g 30 min", "629,10 zł"),
             ("Redukcja rozstępów brzucha", "", "1 g 30 min", "670,50 zł"),
             ("Redukcja rozstępów brzuch + boki", "", "2 g 30 min", "989,10 zł"),
         ]),
    dict(slug="makijaz", name="Makijaż i włosy", tag="Stylizacja",
         lead="Gotowa na swoje wydarzenie",
         intro="Makijaż dzienny, okolicznościowy i ślubny, loki i fale oraz przedłużanie "
               "włosów naturalnych i bio proteinowych.",
         items=[]),
]

# Cennik jest edytowalny przez bota Telegram: site_data.json["services"] nadpisuje
# inline'owe items (te wyżej to tylko wartości startowe / fallback).
for _c in CATEGORIES:
    if _c["slug"] in SITE_DATA.get("services", {}):
        _c["items"] = [tuple(_i) for _i in SITE_DATA["services"][_c["slug"]]]

def _masters_from_site_data():
    out = []
    for m in SITE_DATA["masters"]:
        m = dict(m)
        m.setdefault("gen", m["name"])
        m.setdefault("bio", [])
        m.setdefault("serves", [])
        m.setdefault("works", "")
        out.append(m)
    return out

# Mastrzy. slug -> mistrz-<slug>.html, zdjęcie assets/mistrz-<slug>.jpg
MASTERS = [
    dict(slug="weronika", name="Weronika", gen="Weroniki", role="Manicure, pedicure, brwi, SPA i depilacja",
         serves=["manicure", "pedicure", "brwi", "spa"],
         bio=[
             "Mistrzyni manicure i pedicure oraz stylistka brwi. Stawia na estetyczny, naturalny "
             "efekt i komfort podczas każdej wizyty. Wykonuje także zabiegi SPA dłoni i depilację.",
             "Manicure i pedicure wykonuje od dwóch lat, a od roku zajmuje się laminacją i "
             "koloryzacją brwi — z dbałością o detal i kondycję włosków.",
             "Do każdej klientki podchodzi indywidualnie, dobierając pielęgnację i stylizację do "
             "jej potrzeb.",
         ]),
    dict(slug="natasha", name="Natasha", gen="Natashy", role="Stylistka paznokci",
         serves=["manicure", "pedicure"], bio=[]),
    dict(slug="wiktoria", name="Wiktoria", gen="Wiktorii", role="Mikroneedling i blizny",
         serves=["blizny"],
         bio=[
             "Specjalistka mikroneedlingu po szkoleniach w Akademii LIBRO w Warszawie. Skupia się "
             "na terapii regeneracyjnej blizn, rozstępów, śladów po trądziku i przebarwień oraz "
             "poprawie jakości i gęstości skóry.",
             "Posiada międzynarodową akredytację KCCK z wyróżnieniem oraz certyfikat Global "
             "Creative Masters. Stale podnosi kwalifikacje — m.in. egzosomy i polinukleotydy w mikroneedlingu.",
             "Każdy etap zabiegu dokładnie wyjaśnia, a efekty jej pracy widoczne są już po "
             "pierwszej wizycie.",
         ]),
    dict(slug="fabian", name="Fabian", gen="Fabiana", role="Fizjoterapeuta, masażysta",
         serves=["masaz"], bio=[]),
    dict(slug="emilia", name="Emilia", gen="Emilii", role="Stylizacja paznokci, brwi i rzęs",
         serves=["manicure", "pedicure", "brwi", "rzesy"], bio=[]),
    dict(slug="elena", name="Elena", gen="Eleny", role="Stylistka przedłużania rzęs",
         serves=["rzesy"], bio=[]),
]

# Mistrzynie też edytowalne przez bota: site_data.json["masters"] nadpisuje listę wyżej.
if "masters" in SITE_DATA:
    MASTERS = _masters_from_site_data()

# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------
# Arkusz stylow zyje w theme_css.py (redesign 2026-12-05).
from theme_css import CSS  # noqa: E402

# ---------------------------------------------------------------------------
# SZABLONY
# ---------------------------------------------------------------------------
# Forum (rzymskie kapitaliki, "anielskie" napisy) + Manrope — oba z cyrylica
# i latin-ext, bo strona jest po polsku, ukrainsku i rosyjsku.
_FONT_CSS = ("https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400"
             "&family=Manrope:wght@400;500;600&display=swap")
# Arkusz z Google Fonts blokowal pierwsze malowanie strony (LCP). Ladujemy go
# asynchronicznie: media="print" -> przegladarka nie czeka, onload wlacza go dla ekranu.
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         f'<link rel="stylesheet" href="{_FONT_CSS}" media="print"'
         ' onload="this.media=\'all\'">'
         f'<noscript><link rel="stylesheet" href="{_FONT_CSS}"></noscript>')


SALON_ID = SITE_URL + "/#salon"


def salon_ld(rating=False):
    d = {
        "@context": "https://schema.org", "@type": "BeautySalon",
        "@id": SALON_ID, "name": "Salon Urody BAD ANGEL",
        "alternateName": ["BAD ANGEL Szczecin", "Salon Urody BAD ANGEL Szczecin"],
        "url": SITE_URL + "/",
        "image": f"{SITE_URL}/assets/feature-nails.jpg",
        "logo": f"{SITE_URL}/assets/emblem.png",
        "address": {"@type": "PostalAddress", "streetAddress": "aleja Wyzwolenia 5/10",
                    "postalCode": "70-552", "addressLocality": "Szczecin",
                    "addressRegion": "zachodniopomorskie", "addressCountry": "PL"},
        "geo": {"@type": "GeoCoordinates", "latitude": 53.4337, "longitude": 14.5518},
        "hasMap": "https://www.google.com/maps/search/?api=1&query="
                  "Salon+Urody+BAD+ANGEL+aleja+Wyzwolenia+5%2F10+Szczecin",
        "areaServed": [{"@type": "City", "name": "Szczecin"},
                       {"@type": "AdministrativeArea", "name": "województwo zachodniopomorskie"}],
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday",
                          "Friday", "Saturday", "Sunday"],
            "opens": "09:00", "closes": "20:00"}],
        "priceRange": "50-600 PLN",
        "currenciesAccepted": "PLN",
        "paymentAccepted": "Gotówka, karta płatnicza",
        "availableLanguage": [{"@type": "Language", "name": n} for n in
                              ("Polski", "Українська", "Русский", "English")],
        "knowsAbout": [c["name"] for c in CATEGORIES],
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {
                "@type": "Service", "name": f"{c['name']} Szczecin",
                "url": f"{SITE_URL}/usluga-{c['slug']}.html"}}
            for c in CATEGORIES],
        "sameAs": [BOOKSY if BOOKSY_ON else IG],
        "potentialAction": {"@type": "ReserveAction", "target": BOOK,
                            "name": "Rezerwacja online"},
    }
    if PHONE:
        d["telephone"] = PHONE
    if rating:
        d["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": RATING,
                                "reviewCount": REVIEWS_COUNT, "bestRating": "5"}
    return d


def head(title, desc, page="", extra="", alt_langs=True, canonical=None):
    canonical = canonical or (SITE_URL + U(page))
    # hreflang dla wszystkich wersji + x-default na polska (jezyk glowny).
    # Strony jednojezyczne (landingi na polskie frazy) daja alt_langs=False.
    if alt_langs:
        alts = "".join(
            f'<link rel="alternate" hreflang="{l}" href="{SITE_URL}{U_lang(l, page)}">\n'
            for l in LANGS)
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{U_lang("pl", page)}">'
    else:
        alts = '<link rel="alternate" hreflang="pl" href="' + canonical + '">'
    return f"""<!DOCTYPE html>
<html lang="{CUR}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
{alts}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="theme-color" content="#08080a">
<meta name="geo.region" content="PL-ZP">
<meta name="geo.placename" content="Szczecin">
<meta name="geo.position" content="53.4337;14.5518">
<meta name="ICBM" content="53.4337, 14.5518">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Salon Urody BAD ANGEL">
<meta property="og:locale" content="{OG_LOCALE[CUR]}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{OG_IMAGE}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{A('assets/favicon-32.png')}">
<link rel="apple-touch-icon" href="{A('assets/apple-touch-icon.png')}">
{FONTS}
<link rel="stylesheet" href="{A('styles.css')}?v={VER}">
<script>document.documentElement.classList.add('js')</script>
<script defer src="{A('translations.js')}?v={VER}"></script>
<script defer src="{A('app.js')}?v={VER}"></script>
{ld(salon_ld())}{extra}</head>
<body>"""


def lang_switch(page="", alt_page=None):
    """Przelacznik jezyka jako linki.

    Wczesniej podmienial teksty w JS na jednym adresie — Google widzial wtedy
    tylko polska wersje. Teraz kazdy jezyk ma wlasny URL, wiec to zwykle <a>.
    """
    out = ""
    for l in LANGS:
        cls = ' class="active"' if l == CUR else ""
        target = page if (l == CUR or alt_page is None) else alt_page
        out += (f'<a href="{U_lang(l, target)}" hreflang="{l}" data-lang="{l}"{cls}'
                f' rel="alternate">{LANG_LABEL[l]}</a>')
    return f'<div class="lang-switch">{out}</div>'


def header_html(page="", alt_page=None):
    return f"""
<header id="topbar">
  <a href="{U()}" class="brand"><img src="/assets/logo-tight.png" alt="BAD ANGEL Beauty Salon" width="898" height="226"></a>
  <nav>
    <a href="{U()}#uslugi" data-i18n="nav_services">{P('nav_services')}</a>
    <a href="{U('portfolio.html')}" data-i18n="nav_portfolio">{P('nav_portfolio')}</a>
    <a href="{U('kalkulator.html')}" data-i18n="nav_calc">{P('nav_calc')}</a>
    <a href="{U()}#zespol" data-i18n="nav_team">{P('nav_team')}</a>
    <a href="{U()}#kontakt" data-i18n="nav_contact">{P('nav_contact')}</a>
  </nav>
  <div class="nav-cta">
    <button class="s-open" data-search-open aria-label="{P('search_label')}">
      <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.7">
        <circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4.2-4.2"></path></svg>
    </button>
    {lang_switch(page, alt_page)}
    <a class="btn solid sm" href="{BOOK}" target="_blank" rel="noopener" data-i18n="btn_book">{P('btn_book')}</a>
    <button class="burger" aria-label="Menu" onclick="document.getElementById('drawer').classList.add('open')">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
<div class="drawer" id="drawer">
  <button class="close" onclick="document.getElementById('drawer').classList.remove('open')">&times;</button>
  <a href="{U()}#uslugi" onclick="closeDrawer()" data-i18n="nav_services">{P('nav_services')}</a>
  <a href="{U('portfolio.html')}" onclick="closeDrawer()" data-i18n="nav_portfolio">{P('nav_portfolio')}</a>
  <a href="{U('kalkulator.html')}" onclick="closeDrawer()" data-i18n="nav_calc">{P('nav_calc')}</a>
  <a href="{U()}#zespol" onclick="closeDrawer()" data-i18n="nav_team">{P('nav_team')}</a>
  <a href="{U()}#opinie" onclick="closeDrawer()" data-i18n="nav_reviews">{P('nav_reviews')}</a>
  <a href="{U()}#kontakt" onclick="closeDrawer()" data-i18n="nav_contact">{P('nav_contact')}</a>
  <a href="#" data-search-open onclick="closeDrawer()" data-i18n="search_label">{P('search_label')}</a>
  <a href="{BOOK}" target="_blank" rel="noopener" data-i18n="book_online">{P('book_online')}</a>
  {lang_switch(page, alt_page)}
</div>

<div class="s-box" id="searchBox" role="dialog" aria-modal="true" aria-label="{P('search_label')}">
  <div class="s-panel">
    <div class="s-head">
      <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7">
        <circle cx="11" cy="11" r="7"></circle><path d="M20 20l-4.2-4.2"></path></svg>
      <input id="searchInput" type="search" autocomplete="off" placeholder="{P('search_ph')}"
             aria-label="{P('search_label')}">
      <button class="s-close" aria-label="Zamknij">&times;</button>
    </div>
    <div class="s-out" id="searchOut"></div>
    <div class="s-hint">{P('search_hint')}</div>
  </div>
</div>"""


BOOKSY_FOOT = f'<a href="{BOOKSY}" target="_blank" rel="noopener">Booksy</a>' if BOOKSY_ON else ""


def footer_html():
    svc_links = "".join(f'<a href="{U("usluga-" + c["slug"] + ".html")}">{P("cat_" + c["slug"] + "_name") or c["name"]}</a>'
                        for c in CATEGORIES)
    return f"""
<footer>
  <div class="wrap">
    <div class="f-grid">
      <div>
        <div class="brand"><img src="/assets/logo-tight.png" alt="BAD ANGEL Beauty Salon" width="898" height="226" loading="lazy"></div>
        <p class="tag">{P('foot_tag')}</p>
        <div class="soc">
          <a href="{IG}" target="_blank" rel="noopener">Instagram</a>
          <a href="{FB}" target="_blank" rel="noopener">Facebook</a>
          {BOOKSY_FOOT}
        </div>
      </div>
      <div class="col">
        <h5>{P('foot_menu')}</h5>
        <a href="{U()}#uslugi">{P('nav_services')}</a>
        <a href="{U('portfolio.html')}">{P('nav_portfolio')}</a>
        <a href="{U('kalkulator.html')}">{P('nav_calc')}</a>
        <a href="{U()}#zespol">{P('nav_team')}</a>
        <a href="{U()}#opinie">{P('nav_reviews')}</a>
      </div>
      <div class="col">
        <h5>{P('nav_services')}</h5>
        {svc_links}
      </div>
      <div class="col">
        <h5>{P('nav_contact')}</h5>
        <span>aleja Wyzwolenia 5/10</span>
        <span>70-552 Szczecin</span>
        <span>{P('hours_daily')} 09:00 – 20:00</span>
        <a href="{MAPS_DIR}" target="_blank" rel="noopener">{P('btn_route')} →</a>
        <a href="{BOOK}" target="_blank" rel="noopener">{P('contact_book')} →</a>
      </div>
    </div>
    <div class="bottom">
      <span>© 2026 Salon Urody BAD ANGEL · aleja Wyzwolenia 5/10, Szczecin</span>
      <span>{P('hero_eyebrow')}</span>
    </div>
  </div>
</footer>

<button class="to-top" id="toTop" aria-label="Do góry">↑</button>
<div class="mcta">
  <a class="btn solid" href="{BOOK}" target="_blank" rel="noopener" data-i18n="btn_book_visit">{P('btn_book_visit')}</a>
</div>
<div class="lb" id="lightbox">
  <button class="lb-close" aria-label="Zamknij">&times;</button>
  <button class="lb-nav lb-prev" aria-label="Poprzednie">‹</button>
  <img id="lbImg" src="" alt="">
  <button class="lb-nav lb-next" aria-label="Następne">›</button>
</div>
<script>
function closeDrawer(){{document.getElementById('drawer').classList.remove('open');}}
var bar=document.getElementById('topbar');
addEventListener('scroll',function(){{bar.classList.toggle('solid',scrollY>60);}});
</script>
</body>
</html>"""


def bg(img_path, fallback):
    """Warstwa: zdjęcie (gdy istnieje) nad gradientem-fallbackiem."""
    return f"background:url('{A(img_path)}') center/cover, {fallback};"


# --- ceny w tekstach ------------------------------------------------------
# Cennik zyje w site_data.json i zmienia go bot z Telegrama. Gdyby ceny byly
# wpisane na sztywno w akapitach i FAQ, po pierwszej podwyzce strona klamalaby
# klientowi i Google. Zamiast liczby piszemy {cena:Nazwa pozycji}, a build
# podstawia aktualna wartosc i krzyczy, gdy pozycja zniknela z cennika.
_PRICE_MISSES = []


def price_of(cat_slug, item_name):
    cat = next((c for c in CATEGORIES if c["slug"] == cat_slug), None)
    if not cat:
        return None
    for name, desc, dur, price in cat["items"]:
        if name.strip().lower() == item_name.strip().lower():
            return price.split("(")[0].strip()
    return None


def fill_prices(text, cat_slug):
    def sub(m):
        want = m.group(1)
        slug, _, name = want.rpartition("|")
        val = price_of(slug or cat_slug, name)
        if val is None:
            _PRICE_MISSES.append((cat_slug, name))
            return "—"
        return val
    return re.sub(r"\{cena:([^}]+)\}", sub, text)


def report_price_misses():
    if _PRICE_MISSES:
        print("\nUWAGA — pozycje cennika, do ktorych odwoluje sie tresc, nie istnieja:")
        for slug, name in sorted(set(_PRICE_MISSES)):
            print(f"  [{slug}] {name}")
        print("Popraw nazwe w seo_content.py / landing_content.py albo w site_data.json.\n")


# --- zdjecia: wymiary i teksty alternatywne --------------------------------
# Atrybuty width/height blokuja przeskakiwanie ukladu przy ladowaniu (CLS),
# co Google liczy do Core Web Vitals. Wymiary trzymamy w image_sizes.json,
# bo build.py leci tez w GitHub Actions, gdzie nie ma Pillow.
_SIZES_FILE = os.path.join(ROOT, "image_sizes.json")
try:
    with open(_SIZES_FILE, encoding="utf-8") as _f:
        IMG_SIZES = json.load(_f)
except (OSError, ValueError):
    IMG_SIZES = {}
_SIZES_DIRTY = False


def img_dims(rel):
    """(szerokosc, wysokosc) zdjecia albo None."""
    global _SIZES_DIRTY
    rel = rel.lstrip("/")
    if rel not in IMG_SIZES:
        try:
            from PIL import Image
            with Image.open(os.path.join(ROOT, rel)) as im:
                IMG_SIZES[rel] = list(im.size)
        except Exception:
            return None
        _SIZES_DIRTY = True
    v = IMG_SIZES.get(rel)
    return tuple(v) if v else None


def save_img_sizes():
    if _SIZES_DIRTY:
        with open(_SIZES_FILE, "w", encoding="utf-8") as f:
            json.dump(dict(sorted(IMG_SIZES.items())), f, indent=0, sort_keys=True)
        print("napisano image_sizes.json")


def dim_attr(rel):
    d = img_dims(rel)
    return f' width="{d[0]}" height="{d[1]}"' if d else ""


# Zroznicowane opisy alt — wczesniej kazde zdjecie w galerii mialo ten sam
# tekst, wiec Google Images widzialo 60 identycznych podpisow.
ALT_PHRASES = {
    "manicure": ["Manicure hybrydowy", "Paznokcie żelowe", "Manicure klasyczny",
                 "Przedłużanie paznokci", "Stylizacja paznokci", "Manicure japoński"],
    "pedicure": ["Pedicure hybrydowy", "Pedicure klasyczny", "Pedicure z opracowaniem stopy",
                 "Stylizacja paznokci u stóp"],
    "rzesy": ["Przedłużanie rzęs metodą objętościową", "Rzęsy 1:1 — efekt naturalny",
              "Rzęsy 3:1", "Przedłużanie rzęs"],
    "brwi": ["Laminacja brwi", "Henna pudrowa brwi", "Regulacja i stylizacja brwi",
             "Laminacja rzęs"],
    "masaz": ["Masaż relaksacyjny", "Masaż pleców", "Masaż klasyczny"],
    "blizny": ["Mikroneedling twarzy", "Zabieg na blizny", "Terapia mikroigłowa"],
    "spa": ["Zabieg SPA na dłonie", "Pielęgnacja SPA"],
    "makijaz": ["Makijaż okolicznościowy", "Makijaż ślubny", "Loki i fale"],
}


def gallery_alt(slug, name, i):
    """Alt: fraza z rotacji + marka + miasto. Rozny dla kazdego zdjecia."""
    ph = ALT_PHRASES.get(slug)
    lead = ph[i % len(ph)] if ph else name
    return f"{lead} — Salon Urody BAD ANGEL, Szczecin (praca nr {i + 1})"


def breadcrumb_ld(trail):
    """BreadcrumbList — Google pokazuje sciezke zamiast golego URL-a w wynikach."""
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": nm,
             "item": SITE_URL + url}
            for i, (nm, url) in enumerate(trail)],
    }


def ld(*objs):
    """Bloki JSON-LD do wstawienia w <head>."""
    return "".join(
        f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n'
        for o in objs)


def parse_price(s):
    """'od 90 zł' -> (90.0, True); '359,10 zł' -> (359.1, False)."""
    is_from = "od" in s
    num = s.replace("od", "").replace("zł", "").replace("\xa0", "").strip().replace(" ", "").replace(",", ".")
    try:
        return float(num), is_from
    except ValueError:
        return 0.0, is_from


# ---------------------------------------------------------------------------
# STRONA GŁÓWNA
# ---------------------------------------------------------------------------
def hero_wall_html(cols=5):
    """Ściana prac w hero: kolumny zdjęć z assets/wall.

    Każda kolumna jest renderowana dwa razy, bo animacja przesuwa ją o -50% —
    druga kopia domyka pętlę bez skoku. To te same pliki, więc nic nie dociąga.
    """
    files = sorted(glob.glob(os.path.join(ROOT, "assets", "wall", "*.jpg")))
    if not files:
        return ""
    names = [os.path.basename(f) for f in files]
    out = ""
    for ci in range(cols):
        mine = names[ci::cols]
        if not mine:
            continue
        imgs = "".join(
            f'<img src="/assets/wall/{n}" alt="" loading="lazy" decoding="async" '
            f'width="300" height="375">'
            for n in mine + mine)
        out += f'<div class="col">{imgs}</div>'
    return out


# Karty, na których stockowe assets/usluga-<slug>.jpg zamieniamy na prawdziwą
# pracę z galerii. Tylko tam, gdzie realne zdjęcie jest mocniejsze od stocku —
# masaz/spa nadal czekają na własne zdjęcia z salonu.
CARD_OVERRIDE = {
    "blizny": "assets/gallery/blizny/06.jpg",
    # usluga-pedicure.jpg (746x1280) i usluga-brwi.jpg (651x1280) to pionowe
    # składanki dwóch zdjęć. Kadr 4/5 wypadał na szwie i karta pokazywała pół
    # jednego zdjęcia i pół drugiego — tu pojedyncze ujęcia.
    "pedicure": "assets/gallery/pedicure/07.jpg",
    "brwi": "assets/gallery/brwi/06.jpg",
}


def category_card_image(slug, fallback_grad):
    override = CARD_OVERRIDE.get(slug)
    if override and os.path.exists(os.path.join(ROOT, override)):
        return bg(override, fallback_grad)
    return bg(f"assets/usluga-{slug}.jpg", fallback_grad)


def has_photo(m):
    """' noph' gdy mistrzyni nie ma jeszcze zdjecia — wtedy pokazujemy inicjal."""
    return "" if os.path.exists(os.path.join(ROOT, f"assets/mistrz-{m['slug']}.jpg")) else " noph"


def lookbook_files():
    """Miniatury 500x625 do paska prac na glownej (assets/look, generowane
    z galerii recznie — CI nie ma PIL, wiec nie robimy ich w buildzie)."""
    return [os.path.relpath(f, ROOT) for f in sorted(glob.glob(os.path.join(ROOT, "assets", "look", "*.jpg")))]


def h2(a_key, b_key, cls="h2"):
    """Naglowek redakcyjny: czesc a zwykla, czesc b kursywa w zlocie."""
    return f'<h2 class="{cls}">{P(a_key)} <em>{P(b_key)}</em></h2>'


HERO_IMG = "assets/gallery/manicure/41.jpg"
MAPS_DIR = ("https://www.google.com/maps/dir/?api=1&destination="
            "Salon+Urody+BAD+ANGEL,+aleja+Wyzwolenia+5%2F10,+70-552+Szczecin")


def build_index():
    cards = ""
    grads = ["linear-gradient(150deg,#2a211c,#0c0a09)", "linear-gradient(150deg,#221d1a,#0c0a09)"]
    for i, c in enumerate(CATEGORIES):
        g = grads[i % len(grads)]
        sl = c['slug']
        cards += f"""
        <a class="card reveal" href="{U(f'usluga-{sl}.html')}">
          <div class="thumb" style="{category_card_image(sl, g)}"><span class="tag">{P(f"cat_{sl}_tag") or c['tag']}</span></div>
          <div class="cap">
            <h3>{P(f"cat_{sl}_name") or c['name']}</h3>
            <p class="lead">{P(f"cat_{sl}_lead") or c['lead']}</p>
            <div class="price"><span>{len(c['items'])} {P('unit_uslug')}</span><span class="go" aria-hidden="true"></span></div>
          </div>
        </a>"""

    cat_names = {c["slug"]: (P(f"cat_{c['slug']}_name") or c["name"]) for c in CATEGORIES}
    members = ""
    for m in MASTERS:
        chips = "".join(f"<span>{cat_names[x]}</span>" for x in m.get("serves", []) if x in cat_names)
        members += f"""
        <a class="member reveal" href="{U('mistrz-' + m['slug'] + '.html')}">
          <div class="ph{has_photo(m)}" data-i="{m['name'][0]}" style="{bg('assets/mistrz-'+m['slug']+'.jpg','linear-gradient(160deg,#2a1820,#0c0a09)')}"></div>
          <div class="info">
            <h4>{m['name']}</h4>
            <div class="role">{P("role_" + m['slug']) or m['role']}</div>
            <div class="chips">{chips}</div>
            <span class="arrow-link more">{P('btn_profile')}</span>
          </div>
        </a>"""

    rv = ""
    for i, r in enumerate(REVIEWS):
        rv += f"""
        <div class="review reveal"><div class="stars">★★★★★</div><p>„{P(f'rev{i}_text')}”</p>
          <div class="who"><b>{r['who']}</b> · {P(f'rev{i}_svc')}</div></div>"""

    ALL_REVIEWS_BTN = (f'<div class="btns" style="justify-content:flex-start;margin-top:30px"><a class="btn ghost" href="{BOOKSY}" target="_blank" '
                       f'rel="noopener">{P("all_reviews")}</a></div>') if BOOKSY_ON else ""
    look = "".join(
        f'<a href="{U("portfolio.html")}" tabindex="-1"><img src="/{f}" alt="" decoding="async" width="500" height="625"></a>'
        for f in lookbook_files())
    ticker = "".join(f'<a tabindex="-1" href="{U("usluga-" + c["slug"] + ".html")}">{cat_names[c["slug"]]}</a>' for c in CATEGORIES)
    faq_items = "".join(
        f'<div class="faq-item"><button class="faq-q">{P(f"faq_q{k}")}</button>'
        f'<div class="faq-a"><p>{P(f"faq_a{k}")}</p></div></div>'
        for k in range(4) if f"faq_q{k}" in I18N)

    jsonld = {
        "@context": "https://schema.org",
        "@type": "BeautySalon",
        "name": "Salon Urody BAD ANGEL",
        "url": f"{SITE_URL}/",
        "image": OG_IMAGE,
        "address": {"@type": "PostalAddress", "streetAddress": "aleja Wyzwolenia 5/10",
                    "postalCode": "70-552", "addressLocality": "Szczecin", "addressCountry": "PL"},
        "geo": {"@type": "GeoCoordinates", "latitude": 53.4337, "longitude": 14.5518},
        "hasMap": "https://www.google.com/maps/search/?api=1&query=Salon+Urody+BAD+ANGEL+aleja+Wyzwolenia+5%2F10+Szczecin",
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday",
                                                     "Friday", "Saturday", "Sunday"],
                                       "opens": "09:00", "closes": "20:00"}],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": RATING, "reviewCount": REVIEWS_COUNT},
        "priceRange": "50-600 PLN",
        "sameAs": [BOOKSY if BOOKSY_ON else IG],
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": P(f"faq_q{i}"),
             "acceptedAnswer": {"@type": "Answer", "text": P(f"faq_a{i}")}}
            for i in range(4) if f"faq_q{i}" in I18N
        ],
    }
    extra = (f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>\n')
    page = ""
    html = head(P('seo_home_title'),
                P('seo_home_desc').replace("{n}", REVIEWS_COUNT),
                extra=extra)
    html += header_html("")
    html += f"""
<main>
  <section class="hx" id="hero">
    <div class="hx-media"><img src="/{HERO_IMG}" alt="Manicure — Salon Urody BAD ANGEL Szczecin" fetchpriority="high"></div>
    <div class="hx-inner">
      <div class="hx-copy">
        <span class="open-badge" data-open-badge></span>
        <div class="eyebrow">{P('hero_eyebrow')}</div>
        <h1 class="display">{P('hx_title_a')} <em>{P('hx_title_b')}</em></h1>
        <p class="hx-sub">{P('hx_sub')}</p>
        <div class="btns">
          <a class="btn solid" href="{BOOK}" target="_blank" rel="noopener">{P('btn_book_visit')}</a>
          <a class="btn ghost" href="#uslugi">{P('btn_prices')}</a>
        </div>
        <div class="hx-proof">
          <div class="num">{RATING}</div>
          <div class="lbl"><span class="stars">{STARS}</span>{P('hero_rating').replace(RATING + ' · ', '')}</div>
          <div class="sep"></div>
          <div class="lbl"><b>aleja Wyzwolenia 5/10</b><br>09:00 – 20:00 · {P('hours_daily')}</div>
        </div>
      </div>
    </div>
  </section>

  <div class="ticker" aria-hidden="true"><div class="ticker-track">{ticker}{ticker}</div></div>

  <section class="block" id="uslugi">
    <div class="wrap">
      <div class="sh reveal">
        {h2('svc_h_a', 'svc_h_b')}
        <div><p>{P('svc_p')}</p><a class="arrow-link" href="{U('kalkulator.html')}">{P('svc_calc_link')}</a></div>
      </div>
      <div class="grid">{cards}</div>
    </div>
  </section>

  <section class="split reveal">
    <div class="media" style="{bg('assets/feature-nails.jpg','linear-gradient(135deg,#221c19,#0c0a09)')}"></div>
    <div class="body">
      <div class="eyebrow">Manicure &amp; Nails</div>
      <h2>{P('feat1_title')}</h2>
      <p>{P('feat1_text')}</p>
      <div class="btns"><a class="btn ghost" href="{U('usluga-manicure.html')}">{P('btn_prices')}</a></div>
    </div>
  </section>
  <section class="split rev reveal" style="padding-top:0">
    <div class="media" style="{bg('assets/feature-lashes.jpg','linear-gradient(135deg,#221c19,#0c0a09)')}"></div>
    <div class="body">
      <div class="eyebrow">{P('feat2_eyebrow')}</div>
      <h2>{P('feat2_title')}</h2>
      <p>{P('feat2_text')}</p>
      <div class="btns"><a class="btn ghost" href="{U('usluga-rzesy.html')}">{P('btn_prices')}</a></div>
    </div>
  </section>

  <section class="block" id="efekty" style="background:var(--bg-2)">
    <div class="wrap">
      <div class="sh reveal">{h2('ba_h_a', 'ba_h_b')}<p>{P('ba_sub')}</p></div>
      <div class="ba-pair">
        <figure class="ba-item reveal">
          <div class="ba" id="baSlider">
            <div class="ba-img ba-before" style="background-image:url('/assets/ba2-before.jpg')"></div>
            <div class="ba-img ba-after" style="background-image:url('/assets/ba2-after.jpg')"></div>
            <span class="ba-tag l">{P('ba_before')}</span>
            <span class="ba-tag r">{P('ba_after')}</span>
            <div class="ba-line"></div>
            <div class="ba-handle" aria-label="{P('ba_handle_label')}">⇄</div>
          </div>
          <figcaption>{P('ba_cap_brwi')}</figcaption>
        </figure>
        <figure class="ba-item reveal">
          <div class="ba" id="baSlider2">
            <div class="ba-img ba-before" style="background-image:url('/assets/ba-before.jpg')"></div>
            <div class="ba-img ba-after" style="background-image:url('/assets/ba-after.jpg')"></div>
            <span class="ba-tag l">{P('ba_before')}</span>
            <span class="ba-tag r">{P('ba_after')}</span>
            <div class="ba-line"></div>
            <div class="ba-handle" aria-label="{P('ba_handle_label')}">⇄</div>
          </div>
          <figcaption>{P('ba_cap_blizny')}</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="block" id="zespol">
    <div class="wrap">
      <div class="sh reveal">{h2('team_h_a', 'team_h_b')}<p>{P('sec_team_sub')}</p></div>
      <div class="team">{members}</div>
    </div>
  </section>

  <section class="block" id="prace" style="background:var(--bg-2);padding-bottom:110px">
    <div class="wrap"><div class="sh center reveal">{h2('look_h_a', 'look_h_b')}</div></div>
    <div class="look">
      <div class="look-row">{look}{look}</div>
    </div>
    <div class="look-cta"><a class="btn ghost" href="{U('portfolio.html')}">{P('look_btn')}</a></div>
  </section>

  <section class="block rev-band" id="opinie">
    <div class="wrap rev-wrap">
      <div class="rev-score reveal">
        {h2('rev_h_a', 'rev_h_b')}
        <div class="num">{RATING}</div>
        <span class="stars">{STARS}</span>
        <p>{P('hero_rating').replace(RATING + ' · ', '')}</p>
        {ALL_REVIEWS_BTN}
      </div>
      <div class="reviews">{rv}</div>
    </div>
  </section>

  <section class="block" id="faq">
    <div class="wrap faq-split">
      <h2 class="h2 reveal">{P('faq_title')}. <em>{P('faq_h_b')}</em></h2>
      <div class="faq">{faq_items}</div>
    </div>
  </section>

  <section class="block" id="kontakt" style="background:var(--bg-2)">
    <div class="wrap">
      <div class="sh reveal"><h2 class="h2">{P('sec_contact_title')}. <em>{P('contact_h_b')}</em></h2></div>
      <div class="contact-grid">
        <div class="contact-card reveal">
          <div class="info-row"><div class="k">{P('contact_addr_label')}</div><div class="v">{P('contact_addr_value')}</div></div>
          <div class="info-row"><div class="k">{P('contact_hours_label')}</div>
            <div class="hours"><span>{P('hours_daily')}</span><b>09:00 – 20:00</b></div>
            <span class="open-badge" data-open-badge style="margin-top:14px"></span></div>
          <div class="info-row"><div class="k">{P('contact_amen_label')}</div><div class="v">{P('contact_amen_value')}</div></div>
          <div class="btns">
            <a class="btn solid" href="{BOOK}" target="_blank" rel="noopener">{P('contact_book')}</a>
            <a class="btn ghost" href="{MAPS_DIR}" target="_blank" rel="noopener">{P('btn_route')}</a>
          </div>
          <div class="share-mini" id="share">
            <div class="k">{P('share_title')}</div>
            <div class="share-row">
              <a class="js-share" data-net="wa" target="_blank" rel="noopener">WhatsApp</a>
              <a class="js-share" data-net="tg" target="_blank" rel="noopener">Telegram</a>
              <a class="js-share" data-net="fb" target="_blank" rel="noopener">Facebook</a>
              <button class="js-copy">{P('share_copy')}</button>
            </div>
          </div>
        </div>
        <div class="map reveal"><iframe loading="lazy" title="Mapa — aleja Wyzwolenia 5/10, Szczecin" src="https://www.google.com/maps?q=aleja+Wyzwolenia+5,+Szczecin&output=embed"></iframe></div>
      </div>
    </div>
  </section>

  <section class="cta-band">
    <h2 class="h2 reveal">{P('cta_h_a')} <em>{P('cta_h_b')}</em></h2>
    <p>{P('cta_p')}</p>
    <div class="btns">
      <a class="btn solid" href="{BOOK}" target="_blank" rel="noopener">{P('btn_book_visit')}</a>
      <a class="btn ghost" href="{U('kalkulator.html')}">{P('nav_calc')}</a>
    </div>
  </section>
</main>"""
    html += footer_html()
    return html


# ---------------------------------------------------------------------------
# STRONA USŁUGI
# ---------------------------------------------------------------------------
def landing_links_html(slug):
    """Z huba kategorii w dol, do stron pod konkretne frazy. Tylko PL —
    landingi celuja w polskie zapytania i istnieja tylko w korzeniu."""
    ls = landings_for(slug) if CUR == "pl" else []
    if not ls:
        return ""
    cards = "".join(
        f'<a class="rel-card" href="/{l["slug"]}.html">'
        f'<span class="rel-n">{l["h1"]}</span>'
        f'<span class="rel-d">{l["lead"]}</span></a>' for l in ls)
    return f"""
  <section class="block rel-block" style="background:var(--velvet);padding-bottom:0">
    <div class="wrap">
      <div class="section-head reveal"><h2>Szczegółowo o zabiegach</h2></div>
      <div class="rel-grid reveal">{cards}</div>
    </div>
  </section>"""


def related_services_html(slug, n=3):
    """Linki do innych usług z opisowym anchor textem.

    Podstrony usług byly wczesniej slepymi zaulkami — robot wchodzil i wracal
    na strone glowna. Krzyzowe linki rozkladaja moc linkowa po calym serwisie.
    """
    others = [c for c in CATEGORIES if c["slug"] != slug][:n + 2]
    # bierzemy sasiadow z listy, zeby na kazdej stronie zestaw byl inny
    idx = next((i for i, c in enumerate(CATEGORIES) if c["slug"] == slug), 0)
    pool = [CATEGORIES[(idx + k) % len(CATEGORIES)] for k in range(1, n + 1)] or others
    cards = ""
    for c in pool:
        nm = P(f"cat_{c['slug']}_name") or c["name"]
        lead = P(f"cat_{c['slug']}_lead") or c["lead"]
        cards += (f'<a class="rel-card" href="{U("usluga-" + c["slug"] + ".html")}">'
                  f'<span class="rel-n">{nm} {P("seo_in_szczecin")}</span>'
                  f'<span class="rel-d">{lead}</span></a>')
    return f"""
  <section class="block rel-block">
    <div class="wrap">
      <div class="section-head reveal"><h2 data-i18n="rel_title">{P('rel_title') or 'Zobacz też'}</h2></div>
      <div class="rel-grid reveal">{cards}</div>
    </div>
  </section>"""


def build_service(c):
    rows = ""
    for name, desc, dur, price in c["items"]:
        d = f'<div class="desc">{desc}</div>' if desc else ""
        rows += f"""
      <div class="price-item">
        <div class="txt"><h3>{name}</h3>{d}<div class="dur">{dur}</div></div>
        <div class="amt">{price}</div>
        <div class="book"><a class="btn solid sm" href="{BOOK}" target="_blank" rel="noopener" data-i18n="btn_book">{P('btn_book')}</a></div>
      </div>"""

    cname = P(f"cat_{c['slug']}_name") or c['name']
    cintro = P(f"cat_{c['slug']}_intro") or c['intro']
    page = f"usluga-{c['slug']}.html"
    url = SITE_URL + U(page)

    # Katalog ofert z cenami — Google moze pokazac widelki cenowe w wynikach.
    offers = []
    for name, desc, dur, price in c["items"]:
        val, _ = parse_price(price)
        if not val:
            continue
        offers.append({
            "@type": "Offer", "name": name, "price": f"{val:g}",
            "priceCurrency": "PLN", "url": url,
            "availability": "https://schema.org/InStock",
        })

    svc_ld = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": f"{cname} Szczecin",
        "serviceType": cname,
        "description": cintro,
        "provider": {"@type": "BeautySalon", "name": "Salon Urody BAD ANGEL",
                     **({"telephone": PHONE} if PHONE else {}),
                     "address": {"@type": "PostalAddress", "streetAddress": "aleja Wyzwolenia 5/10",
                                 "postalCode": "70-552", "addressLocality": "Szczecin", "addressCountry": "PL"}},
        "areaServed": {"@type": "City", "name": "Szczecin"},
        "url": url,
        "image": f"{SITE_URL}/assets/usluga-{c['slug']}.jpg",
    }
    if offers:
        svc_ld["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": f"Cennik — {cname}",
                                     "itemListElement": offers}

    blocks = [svc_ld, breadcrumb_ld([
        (P('crumb_home') or "Strona główna", U()),
        (P('nav_services') or "Usługi", U() + "#uslugi"),
        (cname, U(page)),
    ])]

    seo = CAT_SEO.get(c["slug"])
    if seo and seo.get("faq"):
        blocks.append({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": fill_prices(T(qa["q"]), c["slug"]),
                 "acceptedAnswer": {"@type": "Answer",
                                    "text": fill_prices(T(qa["a"]), c["slug"])}}
                for qa in seo["faq"]],
        })

    html = head(f"{cname} Szczecin — cennik, opinie | Salon Urody BAD ANGEL",
                f"{cname} {P('seo_in_szczecin')} — Salon Urody BAD ANGEL, aleja Wyzwolenia 5/10. {cintro} {P('seo_booksy')}",
                page=page, extra=ld(*blocks))
    html += header_html(page)

    # Galeria — zdjęcia z assets/gallery/<slug>/
    gdir = os.path.join(ROOT, "assets", "gallery", c["slug"])
    gfiles = sorted(os.path.basename(p) for p in glob.glob(os.path.join(gdir, "*.jpg")))
    gallery = ""
    if gfiles:
        imgs = ""
        for i, fn in enumerate(gfiles):
            rel = f"assets/gallery/{c['slug']}/{fn}"
            imgs += (f'<img loading="lazy" decoding="async" src="/{rel}"{dim_attr(rel)}'
                     f' alt="{gallery_alt(c["slug"], c["name"], i)}">')
        gallery = f"""
  <section class="block" style="background:var(--night);padding-top:40px">
    <div class="section-head reveal"><h2 data-i18n="gallery_title">{P('gallery_title')}</h2><p>{len(gfiles)} <span data-i18n="gallery_photos">{P('gallery_photos')}</span></p></div>
    <div class="gallery"><div class="cols">{imgs}</div></div>
  </section>"""

    # Rozszerzony opis + FAQ — bez tego strona usługi to sam cennik,
    # a Google nie ma z czego zrozumieć, na jakie zapytania odpowiada.
    seo_html = ""
    if seo:
        paras = "".join(f"<p>{fill_prices(T(t), c['slug'])}</p>" for t in seo["text"])
        faq_items = "".join(
            f'<div class="faq-item"><button class="faq-q">{fill_prices(T(qa["q"]), c["slug"])}</button>'
            f'<div class="faq-a"><p>{fill_prices(T(qa["a"]), c["slug"])}</p></div></div>'
            for qa in seo["faq"])
        faq_block = ""
        if faq_items:
            faq_block = f"""
  <section class="block" id="faq" style="background:var(--night-2)">
    <div class="wrap">
      <div class="section-head reveal"><h2 data-i18n="faq_title">{P('faq_title')}</h2></div>
      <div class="faq">{faq_items}</div>
    </div>
  </section>"""
        seo_html = f"""
  <section class="block svc-seo">
    <div class="wrap">
      <div class="section-head reveal"><h2>{T(seo['h'])}</h2></div>
      <div class="prose reveal">{paras}</div>
    </div>
  </section>{faq_block}"""

    html += f"""
<main>
  <section class="subhero">
    <div class="bg" style="{bg('assets/usluga-'+c['slug']+'.jpg','linear-gradient(150deg,#20202a,#0a0a0c)')}"></div>
    <div class="scrim"></div>
    <div class="crumbs"><a href="{U()}" data-i18n="crumb_home">{P('crumb_home')}</a> &nbsp;/&nbsp; <a href="{U()}#uslugi" data-i18n="nav_services">{P('nav_services')}</a> &nbsp;/&nbsp; <span data-i18n="cat_{c['slug']}_name">{cname}</span></div>
    <div class="inner">
      <div class="eyebrow" data-i18n="cat_{c['slug']}_tag">{P(f"cat_{c['slug']}_tag") or c['tag']}</div>
      <h1 data-i18n="cat_{c['slug']}_name">{cname} {P('seo_in_szczecin')}</h1>
      <p class="lead" data-i18n="cat_{c['slug']}_lead">{P(f"cat_{c['slug']}_lead") or c['lead']}</p>
    </div>
  </section>

  <section class="intro-band"><p data-i18n="cat_{c['slug']}_intro">{cintro}</p></section>

  <section class="pricelist">
    {rows}
    <div class="btns" style="margin-top:50px">
      <a class="btn solid" href="{BOOK}" target="_blank" rel="noopener" data-i18n="svc_book_visit">{P('svc_book_visit')}</a>
      <a class="btn ghost" href="{U()}#uslugi" data-i18n="svc_other">{P('svc_other')}</a>
    </div>
  </section>
{landing_links_html(c['slug'])}
{seo_html}
{gallery}
{related_services_html(c['slug'])}
</main>"""
    html += footer_html()
    return html


# ---------------------------------------------------------------------------
# STRONA MASTRA
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# STRONY POD KONKRETNE FRAZY (tylko PL)
# ---------------------------------------------------------------------------
def _landing_filled(l):
    """Kopia landingu z podstawionymi aktualnymi cenami."""
    d = dict(l)
    f = lambda t: fill_prices(t, l["parent"])
    for k in ("title", "desc", "h1", "lead"):
        d[k] = f(d[k])
    d["text"] = [f(t) for t in d["text"]]
    d["faq"] = [(f(q), f(a)) for q, a in d["faq"]]
    return d


def landings_for(parent_slug):
    return [x for x in LANDINGS if x["parent"] == parent_slug]


def landing_items(l, cat):
    """Pozycje z cennika kategorii pasujace do frazy tej strony."""
    out = [it for it in cat["items"]
           if any(m.lower() in it[0].lower() for m in l["match"])]
    return out or cat["items"]


def build_landing(l):
    l = _landing_filled(l)
    """Strona pod jedno zapytanie, np. "manicure hybrydowy szczecin".

    Konkurencja z miasta ma pod te frazy osobne adresy z fraza w URL-u i to
    one wychodza w wynikach, a nie ogolna strona kategorii. Tresc jest inna
    niz na stronie uslugi — inaczej obie konkurowalyby o to samo zapytanie.
    """
    cat = next(c for c in CATEGORIES if c["slug"] == l["parent"])
    page = f"{l['slug']}.html"
    url = f"{SITE_URL}/{page}"
    items = landing_items(l, cat)

    rows = ""
    for name, desc, dur, price in items:
        d = f'<div class="desc">{desc}</div>' if desc else ""
        rows += f"""
      <div class="price-item">
        <div class="txt"><h3>{name}</h3>{d}<div class="dur">{dur}</div></div>
        <div class="amt">{price}</div>
        <div class="book"><a class="btn solid sm" href="{BOOK}" target="_blank" rel="noopener">Rezerwuj</a></div>
      </div>"""

    offers = []
    for name, desc, dur, price in items:
        val, _ = parse_price(price)
        if val:
            offers.append({"@type": "Offer", "name": name, "price": f"{val:g}",
                           "priceCurrency": "PLN", "url": url,
                           "availability": "https://schema.org/InStock"})

    svc_ld = {
        "@context": "https://schema.org", "@type": "Service",
        "name": l["h1"], "description": l["desc"], "url": url,
        "provider": {"@type": "BeautySalon", "name": "Salon Urody BAD ANGEL",
                     "url": SITE_URL + "/",
                     **({"telephone": PHONE} if PHONE else {}),
                     "address": {"@type": "PostalAddress", "streetAddress": "aleja Wyzwolenia 5/10",
                                 "postalCode": "70-552", "addressLocality": "Szczecin",
                                 "addressCountry": "PL"},
                     "aggregateRating": {"@type": "AggregateRating", "ratingValue": RATING,
                                         "reviewCount": REVIEWS_COUNT}},
        "areaServed": {"@type": "City", "name": "Szczecin"},
        "image": f"{SITE_URL}/assets/usluga-{cat['slug']}.jpg",
    }
    if offers:
        svc_ld["hasOfferCatalog"] = {"@type": "OfferCatalog",
                                     "name": f"Cennik — {l['h1']}",
                                     "itemListElement": offers}

    blocks = [svc_ld, breadcrumb_ld([("Strona główna", "/"),
                                     (cat["name"], f"/usluga-{cat['slug']}.html"),
                                     (l["h1"], "/" + page)]),
              {"@context": "https://schema.org", "@type": "FAQPage",
               "mainEntity": [{"@type": "Question", "name": q,
                               "acceptedAnswer": {"@type": "Answer", "text": a}}
                              for q, a in l["faq"]]}]

    html = head(l["title"], l["desc"], page=page, extra=ld(*blocks),
                alt_langs=False, canonical=url)
    html += header_html(page, alt_page=f"usluga-{cat['slug']}.html")

    gfiles = sorted(os.path.basename(x) for x in
                    glob.glob(os.path.join(ROOT, "assets", "gallery", cat["slug"], "*.jpg")))[:12]
    gallery = ""
    if gfiles:
        imgs = ""
        for i, name in enumerate(gfiles):
            rel = f"assets/gallery/{cat['slug']}/{name}"
            imgs += (f'<img loading="lazy" decoding="async" src="/{rel}"{dim_attr(rel)}'
                     f' alt="{l["h1"]} — praca salonu BAD ANGEL, Szczecin (nr {i + 1})">')
        gallery = f"""
  <section class="block" style="background:var(--night);padding-top:40px">
    <div class="section-head reveal"><h2>Nasze prace</h2></div>
    <div class="gallery"><div class="cols">{imgs}</div></div>
  </section>"""

    paras = "".join(f"<p>{t}</p>" for t in l["text"])
    faq_items = "".join(
        f'<div class="faq-item"><button class="faq-q">{q}</button>'
        f'<div class="faq-a"><p>{a}</p></div></div>' for q, a in l["faq"])

    i = next(k for k, o in enumerate(LANDINGS) if o["slug"] == l["slug"])
    sibs = [LANDINGS[(i + k) % len(LANDINGS)] for k in range(1, 4)]
    siblings = "".join(
        f'<a class="rel-card" href="/{o["slug"]}.html">'
        f'<span class="rel-n">{o["h1"]}</span>'
        f'<span class="rel-d">{o["lead"]}</span></a>' for o in sibs)

    html += f"""
<main>
  <section class="subhero">
    <div class="bg" style="{bg('assets/usluga-' + cat['slug'] + '.jpg', 'linear-gradient(150deg,#20202a,#0a0a0c)')}"></div>
    <div class="scrim"></div>
    <div class="crumbs"><a href="/">Strona główna</a> &nbsp;/&nbsp; <a href="/usluga-{cat['slug']}.html">{cat['name']}</a> &nbsp;/&nbsp; <span>{l['h1']}</span></div>
    <div class="inner">
      <div class="eyebrow">{l['eyebrow']}</div>
      <h1>{l['h1']}</h1>
      <p class="lead">{l['lead']}</p>
    </div>
  </section>

  <section class="block svc-seo">
    <div class="wrap"><div class="prose reveal">{paras}</div></div>
  </section>

  <section class="pricelist">
    <div class="section-head reveal" style="margin-bottom:26px"><h2>Cennik — {l['h1']}</h2>
      <p>Aktualny cennik salonu · aleja Wyzwolenia 5/10, Szczecin</p></div>
    {rows}
    <div class="btns" style="margin-top:50px">
      <a class="btn solid" href="{BOOK}" target="_blank" rel="noopener">Zarezerwuj wizytę</a>
      <a class="btn ghost" href="/usluga-{cat['slug']}.html">Pełny cennik: {cat['name']}</a>
    </div>
  </section>

  <section class="block" id="faq" style="background:var(--night-2)">
    <div class="wrap">
      <div class="section-head reveal"><h2>Częste pytania</h2></div>
      <div class="faq">{faq_items}</div>
    </div>
  </section>
{gallery}
  <section class="block rel-block">
    <div class="wrap">
      <div class="section-head reveal"><h2>Zobacz też</h2></div>
      <div class="rel-grid reveal">{siblings}</div>
    </div>
  </section>
</main>"""
    html += footer_html()
    return html


def master_works(m):
    """Zdjecia prac mistrzyni — pliki z jej prefiksem w galeriach uslug.

    Zdjecia leza raz, w galerii kategorii; prefiks (np. "em-") mowi, czyja to
    praca, wiec nic sie nie duplikuje.
    """
    pref = (m.get("works") or "").strip()
    if not pref:
        return []
    out = []
    for c in CATEGORIES:
        for path in sorted(glob.glob(os.path.join(ROOT, "assets", "gallery",
                                                  c["slug"], pref + "*.jpg"))):
            out.append((c["slug"], os.path.basename(path)))
    return out


def build_master(m):
    mrole = P("role_" + m['slug']) or m['role']
    cat_by_slug = {c["slug"]: c for c in CATEGORIES}
    chips = ""
    for s in m["serves"]:
        if s in cat_by_slug:
            churl = U("usluga-" + s + ".html")
            chips += f'<a class="chip" href="{churl}" data-i18n="cat_{s}_name">{P("cat_" + s + "_name") or cat_by_slug[s]["name"]}</a>'
    bio = "".join(f'<p data-i18n="bio_{m["slug"]}_{i}">{p}</p>' for i, p in enumerate(m["bio"]))

    wfiles = master_works(m)
    works = ""
    if wfiles:
        imgs = ""
        for i, (cat, fn) in enumerate(wfiles):
            rel = f"assets/gallery/{cat}/{fn}"
            imgs += (f'<img loading="lazy" decoding="async" src="/{rel}"{dim_attr(rel)}'
                     f' alt="{gallery_alt(cat, m["name"], i)} — {m["name"]}, Salon Urody BAD ANGEL Szczecin">')
        works = f"""
  <section class="block" style="background:var(--night);padding:0 0 40px">
    <div class="section-head reveal">
      <h2><span data-i18n="master_works_by">{P('master_works_by')}</span> {m['gen']}</h2>
      <p>{len(wfiles)} <span data-i18n="gallery_photos">{P('gallery_photos')}</span></p>
    </div>
    <div class="gallery"><div class="cols">{imgs}</div></div>
  </section>"""

    html = head(f"{m['name']} — {P('role_' + m['slug']) or m['role']} · Salon Urody BAD ANGEL",
                f"{m['name']} — {m['role']} w Salonie Urody BAD ANGEL w Szczecinie. Poznaj naszą specjalistkę i zarezerwuj wizytę.",
                page=f"mistrz-{m['slug']}.html")
    html += header_html(f"mistrz-{m['slug']}.html")
    html += f"""
<main>
  <div class="crumbs">
    <a href="{U()}" data-i18n="crumb_home">{P('crumb_home')}</a> &nbsp;/&nbsp; <a href="{U()}#zespol" data-i18n="nav_team">{P('nav_team')}</a> &nbsp;/&nbsp; {m['name']}
  </div>
  <section class="master">
    <div class="portrait{has_photo(m)}" data-i="{m['name'][0]}" style="{bg('assets/mistrz-'+m['slug']+'.jpg','linear-gradient(160deg,#2a1820,#110b0f)')}"></div>
    <div>
      <div class="role" data-i18n="role_{m['slug']}">{mrole}</div>
      <h1>{m['name']}</h1>
      <div class="bio">{bio}</div>
      <div class="serves">
        <div class="k"><span data-i18n="master_services_by">{P('master_services_by')}</span> {m['gen']}</div>
        {chips}
      </div>
      <div class="btns" style="justify-content:flex-start;padding:0;margin-top:40px">
        <a class="btn solid" href="{BOOK}" target="_blank" rel="noopener" data-i18n="btn_book_visit">{P('btn_book_visit')}</a>
        <a class="btn ghost" href="{U()}#zespol" data-i18n="master_all_team">{P('master_all_team')}</a>
      </div>
    </div>
  </section>
{works}
</main>"""
    html += footer_html()
    return html


# ---------------------------------------------------------------------------
# KALKULATOR CEN
# ---------------------------------------------------------------------------
def build_calculator():
    cats = ""
    for c in CATEGORIES:
        rows = ""
        for name, desc, dur, price in c["items"]:
            val, isfrom = parse_price(price)
            rows += f"""
        <label class="calc-row">
          <input type="checkbox" data-price="{val:.2f}" data-from="{1 if isfrom else 0}">
          <span class="cn">{name}</span><span class="cp">{price}</span>
        </label>"""
        cats += f"""
      <details class="calc-cat">
        <summary><span data-i18n="cat_{c['slug']}_name">{P("cat_" + c["slug"] + "_name") or c['name']}</span></summary>{rows}
      </details>"""
    html = head(P('seo_calc_title'),
                P('seo_calc_desc'),
                page="kalkulator.html")
    html += header_html("kalkulator.html")
    html += f"""
<main>
  <section id="kalk">
    <div class="section-head reveal"><h2 data-i18n="calc_title">{P('calc_title')}</h2><p data-i18n="calc_sub">{P('calc_sub')}</p></div>
    <div class="calc" id="calc">{cats}</div>
    <p class="calc-note" data-i18n="calc_note">{P('calc_note')}</p>
  </section>
</main>
<div class="calc-bar">
  <div class="sum"><small><span data-i18n="calc_total">{P('calc_total')}</span> · <span id="calcCount">0</span> <span data-i18n="calc_count">{P('calc_count')}</span></small><span id="calcSum">0 zł</span></div>
  <div class="cta">
    <button class="clear" id="calcClear" data-i18n="calc_clear">{P('calc_clear')}</button>
    <a class="btn solid sm" href="{BOOK}" target="_blank" rel="noopener" data-i18n="btn_book_visit">{P('btn_book_visit')}</a>
  </div>
</div>"""
    html += footer_html()
    return html


# ---------------------------------------------------------------------------
# PORTFOLIO (galeria z filtrem)
# ---------------------------------------------------------------------------
def build_portfolio():
    items, present = [], []
    for c in CATEGORIES:
        gdir = os.path.join(ROOT, "assets", "gallery", c["slug"])
        gfiles = sorted(os.path.basename(p) for p in glob.glob(os.path.join(gdir, "*.jpg")))
        if gfiles:
            present.append(c["slug"])
            items += [(c["slug"], fn) for fn in gfiles]
    fbtns = f'<button class="active" data-filter="all" data-i18n="filter_all">{P("filter_all")}</button>'
    name_by = {c["slug"]: c["name"] for c in CATEGORIES}
    for s in present:
        fbtns += f'<button data-filter="{s}" data-i18n="cat_{s}_name">{P("cat_" + s + "_name") or name_by[s]}</button>'
    imgs = "".join(f'<img loading="lazy" data-cat="{s}" src="/assets/gallery/{s}/{fn}" alt="{name_by[s]} Szczecin — Salon Urody BAD ANGEL">'
                   for s, fn in items)
    html = head(P('seo_portfolio_title'), P('seo_portfolio_desc'),
                page="portfolio.html")
    html += header_html("portfolio.html")
    html += f"""
<main>
  <section class="block" style="padding-top:120px;background:var(--night-2)">
    <div class="wrap">
      <div class="section-head reveal"><h2 data-i18n="portfolio_title">{P('portfolio_title')}</h2><p data-i18n="portfolio_sub">{P('portfolio_sub')}</p></div>
      <div class="filters" id="pfFilters">{fbtns}</div>
      <div class="gallery"><div class="cols" id="pfGrid">{imgs}</div></div>
    </div>
  </section>
</main>"""
    html += footer_html()
    return html


# ---------------------------------------------------------------------------
# README (lista zdjęć)
# ---------------------------------------------------------------------------
def build_readme():
    lines = ["# Salon Urody BAD ANGEL — strona\n",
             "Statyczna strona (bez zależności). Otwórz przez lokalny serwer:\n",
             "```\ncd \"Salon Urody BAD ANGEL\"\npython3 -m http.server 8777\n# http://localhost:8777\n```\n",
             "Regeneracja stron po zmianie danych: `python3 build.py`\n",
             "## Zdjęcia — wrzuć do folderu `assets/` (nazwy dokładnie takie):\n",
             "Do czasu dodania plików w tych miejscach wyświetla się elegancki ciemny gradient.\n",
             "**Tło / sekcje główne:**",
             "- `assets/hero.jpg` — duże tło hero na stronie głównej (opcjonalnie, np. wnętrze salonu)",
             "- `assets/feature-nails.jpg` — sekcja „Paznokcie”",
             "- `assets/feature-lashes.jpg` — sekcja „Rzęsy i brwi”\n",
             "**Usługi (kafelki + baner podstrony):**"]
    for c in CATEGORIES:
        lines.append(f"- `assets/usluga-{c['slug']}.jpg` — {c['name']}")
    lines.append("\n**Mastrzy (kafelek + portret na podstronie):**")
    for m in MASTERS:
        lines.append(f"- `assets/mistrz-{m['slug']}.jpg` — {m['name']} ({m['role']})")
    lines.append("\n## Rezerwacja")
    lines.append("Każdy przycisk „Rezerwuj / Zarezerwuj” prowadzi na " + ("profil Booksy salonu." if BOOKSY_ON else "Instagram salonu (Booksy tymczasowo wyłączone)."))
    lines.append("\n## Uwaga")
    lines.append("Biografie mastrów to teksty startowe — możesz je edytować w `build.py` (lista MASTERS) i uruchomić `python3 build.py`.")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# translations.js — dane + przelaczanie jezyka (PL/UK/RU/EN)
# ---------------------------------------------------------------------------
def build_translations_js():
    data = json.dumps(I18N, ensure_ascii=False)
    langs = json.dumps(LANGS)
    return f"""// Auto-generowane przez build.py.
// Kazdy jezyk ma teraz wlasny URL i gotowy tekst w HTML, wiec nic tu nie
// podmieniamy — inaczej skrypt nadpisalby to, co widzi Google. Zostaje
// slownik dla rzeczy liczonych w przegladarce (badge "otwarte teraz").
window.I18N = {data};
(function(){{
  var LANGS = {langs};
  var lang = (document.documentElement.lang || "pl").slice(0,2).toLowerCase();
  if(LANGS.indexOf(lang) < 0) lang = "pl";
  window.__lang = lang;

  function openBadge(){{
    var T = window.I18N;
    document.querySelectorAll("[data-open-badge]").forEach(function(e){{
      var hh = new Date().getHours(), open = hh >= 9 && hh < 20, k = open ? "open_now" : "closed_now";
      if(T[k] && T[k][lang]) e.textContent = T[k][lang];
      e.classList.toggle("open", open); e.classList.toggle("closed", !open);
    }});
    if(window.__afterLang) window.__afterLang(lang);
  }}
  if(document.readyState !== "loading") openBadge();
  else document.addEventListener("DOMContentLoaded", openBadge);
}})();
"""


def build_search_index():
    """Indeks wyszukiwarki: wszystkie pozycje cennika ze wszystkich kategorii.

    Nazwy uslug zostaja po polsku (tak jak w cenniku i w Booksy), ale kazda
    pozycja niesie swoj slug kategorii — dzieki temu wpisanie "манікюр" albo
    "lashes" trafia w kategorie, a nie w pusto.
    """
    items = []
    for c in CATEGORIES:
        for name, desc, dur, price in c["items"]:
            items.append({"n": name, "d": dur, "p": price, "c": c["slug"]})
    cat_names = {c["slug"]: {l: I18N.get(f"cat_{c['slug']}_name", {}).get(l, c["name"])
                             for l in LANGS} for c in CATEGORIES}
    return ("window.__SEARCH = " + json.dumps(items, ensure_ascii=False) + ";\n"
            "window.__CATNAMES = " + json.dumps(cat_names, ensure_ascii=False) + ";\n")


def build_app_js():
    return build_search_index() + r"""// Auto-generowane przez build.py — funkcje interaktywne.
(function(){
  "use strict";
  var $ = function(s,r){return (r||document).querySelector(s);};
  var $$ = function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));};
  var visibleGallery = function(){ return $$(".gallery img").filter(function(im){return im.offsetParent!==null;}); };

  document.addEventListener("DOMContentLoaded", function(){
    reveal(); toTop(); faq(); lightbox(); calc(); filter(); beforeAfter(); share(); stickyCta(); search();
  });

  // Wyszukiwarka po cenniku: 92 pozycje z dziewieciu kategorii w jednym polu.
  // Dopasowuje nazwe uslugi (po polsku, tak jak w Booksy) ORAZ nazwe kategorii
  // w jezyku strony, wiec "манікюр" tez cos znajdzie.
  function search(){
    var box=$("#searchBox"); if(!box || !window.__SEARCH) return;
    var input=$("#searchInput",box), out=$("#searchOut",box), items=window.__SEARCH;
    var lang=(document.documentElement.lang||"pl").slice(0,2);
    var cats=window.__CATNAMES||{}, base=(lang==="pl"?"/":"/"+lang+"/");
    var T=window.I18N||{};

    // Nazwy uslug sa po polsku, wiec wpisane cyrylica "ламинирование" samo
    // z siebie nic nie znajdzie. Kilkanascie najczestszych hasel mapujemy
    // recznie na polski rdzen.
    var ALIAS={"ламин":"lamin","ламінув":"lamin","наращ":"przedluz","нарощ":"przedluz",
      "педикюр":"pedicure","маникюр":"manicure","манікюр":"manicure","массаж":"masaz",
      "масаж":"masaz","брови":"brwi","бровей":"brwi","ресниц":"rzes","вій":"rzes",
      "гель":"zel","гел":"zel","шрам":"blizn","рубц":"blizn",
      "макияж":"makijaz","макіяж":"makijaz","локон":"loki","волн":"fale","хвил":"fale",
      "волос":"wlos"};
    function norm(s){
      s=(s||"").toLowerCase();
      try{ s=s.normalize("NFD").replace(/[̀-ͯ]/g,""); }catch(e){}
      return s.replace(/ł/g,"l").replace(/ż|ź/g,"z").replace(/ę/g,"e").replace(/ą/g,"a")
              .replace(/ś/g,"s").replace(/ć/g,"c").replace(/ó/g,"o").replace(/ń/g,"n");
    }
    function expand(q){
      var out=[q];
      for(var k in ALIAS){ if(q.indexOf(k)>=0) out.push(ALIAS[k]); }
      return out;
    }
    function catName(slug){ return (cats[slug]&&cats[slug][lang])||slug; }

    function open(){ box.classList.add("on"); document.body.classList.add("search-open"); input.focus(); }
    function close(){ box.classList.remove("on"); document.body.classList.remove("search-open"); input.value=""; render(""); }

    function render(q){
      var nq=norm(q).trim();
      if(!nq){ out.innerHTML=""; box.classList.remove("has-results"); return; }
      var terms=expand(nq);
      var hits=items.filter(function(it){
        var n=norm(it.n), c=norm(catName(it.c));
        return terms.some(function(t){ return n.indexOf(t)>=0 || c.indexOf(t)>=0; });
      }).slice(0,12);
      box.classList.add("has-results");
      if(!hits.length){
        var none=(T.search_none&&T.search_none[lang])||"Brak wyników";
        out.innerHTML='<div class="s-none">'+none+"</div>";
        return;
      }
      out.innerHTML=hits.map(function(it){
        return '<a class="s-row" href="'+base+"usluga-"+it.c+'.html">'+
               '<span class="s-name">'+it.n+"</span>"+
               '<span class="s-cat">'+catName(it.c)+"</span>"+
               '<span class="s-dur">'+(it.d||"")+"</span>"+
               '<span class="s-price">'+it.p+"</span></a>";
      }).join("");
    }

    input.addEventListener("input", function(){ render(input.value); });
    $$("[data-search-open]").forEach(function(b){
      b.addEventListener("click", function(e){ e.preventDefault(); open(); });
    });
    var closeBtn=$(".s-close",box);
    if(closeBtn) closeBtn.addEventListener("click", close);
    box.addEventListener("click", function(e){ if(e.target===box) close(); });
    addEventListener("keydown", function(e){
      if(e.key==="Escape" && box.classList.contains("on")) close();
      else if(e.key==="/" && !box.classList.contains("on") &&
              !/^(INPUT|TEXTAREA)$/.test((e.target.tagName||""))){ e.preventDefault(); open(); }
    });
  }

  // Pasek "Zapisz sie" na dole dubluje przycisk z hero: na pierwszym ekranie
  // telefonu widac bylo trzy razy to samo CTA. Pokazujemy go dopiero za hero.
  function stickyCta(){
    var bar=document.querySelector(".mcta"), hero=$("#hero");
    if(!bar||!hero) return;
    function upd(){ document.body.classList.toggle("past-hero", scrollY > hero.offsetHeight*0.72); }
    upd(); addEventListener("scroll", upd, {passive:true}); addEventListener("resize", upd);
  }

  function reveal(){
    var els=$$(".reveal");
    if(!("IntersectionObserver" in window)){ els.forEach(function(e){e.classList.add("in");}); return; }
    var io=new IntersectionObserver(function(en){ en.forEach(function(x){ if(x.isIntersecting){ x.target.classList.add("in"); io.unobserve(x.target); } }); }, {threshold:0.12, rootMargin:"0px 0px -8% 0px"});
    els.forEach(function(e){ io.observe(e); });
  }

  function toTop(){
    var b=$("#toTop"); if(!b) return;
    addEventListener("scroll", function(){ b.classList.toggle("show", scrollY>500); });
    b.addEventListener("click", function(){ scrollTo({top:0, behavior:"smooth"}); });
  }

  function faq(){
    $$(".faq-item").forEach(function(it){
      var q=$(".faq-q",it), a=$(".faq-a",it);
      q.addEventListener("click", function(){ var o=it.classList.toggle("open"); a.style.maxHeight=o?a.scrollHeight+"px":"0"; });
    });
  }

  function lightbox(){
    var lb=$("#lightbox"); if(!lb) return;
    var img=$("#lbImg"), list=[], idx=0;
    function show(){ if(list[idx]) img.src=list[idx].src; }
    function open(i){ list=visibleGallery(); idx=i; show(); lb.classList.add("open"); document.body.style.overflow="hidden"; }
    function close(){ lb.classList.remove("open"); document.body.style.overflow=""; }
    function nav(d){ if(!list.length)return; idx=(idx+d+list.length)%list.length; show(); }
    document.addEventListener("click", function(e){
      var t=e.target; if(t.matches && t.matches(".gallery img")){ open(visibleGallery().indexOf(t)); }
    });
    $(".lb-close",lb).addEventListener("click", close);
    $(".lb-prev",lb).addEventListener("click", function(e){ e.stopPropagation(); nav(-1); });
    $(".lb-next",lb).addEventListener("click", function(e){ e.stopPropagation(); nav(1); });
    lb.addEventListener("click", function(e){ if(e.target===lb) close(); });
    addEventListener("keydown", function(e){ if(!lb.classList.contains("open"))return; if(e.key==="Escape")close(); else if(e.key==="ArrowLeft")nav(-1); else if(e.key==="ArrowRight")nav(1); });
  }

  function calc(){
    var box=$("#calc"); if(!box) return;
    var sumEl=$("#calcSum"), cntEl=$("#calcCount");
    function upd(){
      var s=0,n=0,from=false;
      $$("input[type=checkbox]",box).forEach(function(c){ if(c.checked){ s+=parseFloat(c.getAttribute("data-price"))||0; n++; if(c.getAttribute("data-from")==="1")from=true; } });
      sumEl.textContent=(from&&n?"od ":"")+Math.round(s)+" zł"; cntEl.textContent=n;
    }
    box.addEventListener("change", upd);
    var clr=$("#calcClear"); if(clr) clr.addEventListener("click", function(){ $$("input[type=checkbox]",box).forEach(function(c){c.checked=false;}); upd(); });
    upd();
  }

  function filter(){
    var f=$("#pfFilters"); if(!f) return;
    f.addEventListener("click", function(e){
      var b=e.target.closest("button"); if(!b) return;
      $$("button",f).forEach(function(x){x.classList.remove("active");}); b.classList.add("active");
      var flt=b.getAttribute("data-filter");
      $$("#pfGrid img").forEach(function(im){ im.classList.toggle("hide", flt!=="all" && im.getAttribute("data-cat")!==flt); });
    });
  }

  // Suwakow przed/po jest teraz kilka, wiec kazdy dostaje wlasna obsluge.
  // Doszla klawiatura: strzalki przesuwaja podzial, bo sam pointer wykluczal
  // czesc uzytkownikow.
  function beforeAfter(){
    $$(".ba").forEach(function(ba){
      var after=$(".ba-after",ba), line=$(".ba-line",ba), handle=$(".ba-handle",ba), drag=false, pos=50;
      if(!after||!line||!handle) return;
      function set(p){
        pos=Math.max(0,Math.min(100,p));
        after.style.clipPath="inset(0 0 0 "+pos+"%)";
        line.style.left=pos+"%"; handle.style.left=pos+"%";
        handle.setAttribute("aria-valuenow", Math.round(pos));
      }
      function fromX(x){ var r=ba.getBoundingClientRect(); set((x-r.left)/r.width*100); }
      ba.addEventListener("pointerdown", function(e){ drag=true; fromX(e.clientX); try{ba.setPointerCapture(e.pointerId);}catch(_){} });
      ba.addEventListener("pointermove", function(e){ if(drag){ e.preventDefault(); fromX(e.clientX); } });
      addEventListener("pointerup", function(){ drag=false; });
      handle.setAttribute("tabindex","0");
      handle.setAttribute("role","slider");
      handle.setAttribute("aria-valuemin","0");
      handle.setAttribute("aria-valuemax","100");
      handle.addEventListener("keydown", function(e){
        if(e.key==="ArrowLeft"){ e.preventDefault(); set(pos-4); }
        else if(e.key==="ArrowRight"){ e.preventDefault(); set(pos+4); }
        else if(e.key==="Home"){ e.preventDefault(); set(0); }
        else if(e.key==="End"){ e.preventDefault(); set(100); }
      });
      set(50);
    });
  }

  function share(){
    var url=location.origin+location.pathname.replace(/[^/]*$/,"")||location.href;
    var text="Salon Urody BAD ANGEL — Szczecin";
    var map={ wa:"https://wa.me/?text="+encodeURIComponent(text+" "+url),
      tg:"https://t.me/share/url?url="+encodeURIComponent(url)+"&text="+encodeURIComponent(text),
      fb:"https://www.facebook.com/sharer/sharer.php?u="+encodeURIComponent(url) };
    $$(".js-share").forEach(function(a){ a.href=map[a.getAttribute("data-net")]||url; });
    $$(".js-copy").forEach(function(b){
      b.addEventListener("click", function(){
        function done(){ var l=window.__lang||"pl", t=window.I18N&&window.I18N.share_copied;
          b.textContent=t?t[l]:"OK";
          setTimeout(function(){ var k=window.I18N&&window.I18N.share_copy; if(k)b.textContent=k[l]; },1600); }
        if(navigator.clipboard){ navigator.clipboard.writeText(url).then(done, function(){ prompt("Link:",url); }); }
        else { prompt("Link:",url); }
      });
    });
  }
})();
"""


def w(path, content):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(content)
    print("napisano", path)


def all_pages():
    pages = ["", "portfolio.html", "kalkulator.html"]
    pages += [f"usluga-{c['slug']}.html" for c in CATEGORIES]
    pages += [f"mistrz-{m['slug']}.html" for m in MASTERS]
    return pages


def build_sitemap():
    """Sitemap ze wszystkimi jezykami i wzajemnymi hreflang-ami."""
    today = date.today().isoformat()
    urls = ""
    for l in LANDINGS:  # jednojezyczne, bez hreflang
        urls += (f"  <url>\n    <loc>{SITE_URL}/{l['slug']}.html</loc>\n"
                 f"    <lastmod>{today}</lastmod>\n  </url>\n")
    for p in all_pages():
        links = "".join(
            f'    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE_URL}{U_lang(l, p)}"/>\n'
            for l in LANGS)
        links += (f'    <xhtml:link rel="alternate" hreflang="x-default"'
                  f' href="{SITE_URL}{U_lang("pl", p)}"/>\n')
        for l in LANGS:
            urls += (f"  <url>\n    <loc>{SITE_URL}{U_lang(l, p)}</loc>\n"
                     f"    <lastmod>{today}</lastmod>\n{links}  </url>\n")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
            '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            f"{urls}</urlset>\n")


# Roboty asystentow AI. Czesc z nich (Google-Extended, Applebot-Extended)
# domyslnie NIE indeksuje tresci do odpowiedzi, dopoki nie dostanie zgody.
AI_BOTS = [
    "GPTBot", "OAI-SearchBot", "ChatGPT-User",            # OpenAI / ChatGPT
    "ClaudeBot", "Claude-User", "Claude-SearchBot",        # Anthropic / Claude
    "PerplexityBot", "Perplexity-User",                    # Perplexity
    "Google-Extended",                                     # Gemini, AI Overviews
    "Applebot", "Applebot-Extended",                       # Siri, Apple Intelligence
    "Bingbot", "msnbot",                                   # Bing, Copilot
    "DuckAssistBot", "Amazonbot", "meta-externalagent",
    "CCBot", "cohere-ai", "YouBot", "Diffbot", "Timpibot",
]


def build_llms_txt():
    """/llms.txt — zwiezle fakty o salonie dla asystentow AI.

    ChatGPT, Perplexity czy Claude odpowiadaja z tego, co zdolaja wyczytac,
    i lubia zwiezly tekst z konkretami. Strona HTML jest dla ludzi, ten plik
    dla modeli: adres, godziny, pelny cennik i mapa podstron w jednym miejscu.
    """
    L = []
    L.append("# Salon Urody BAD ANGEL — Szczecin")
    L.append("")
    L.append("> Salon urody w ścisłym centrum Szczecina (aleja Wyzwolenia 5/10, "
             "wejście od ul. Małopolskiej). Manicure, pedicure, przedłużanie rzęs, "
             "brwi i laminacja, masaż, mikroneedling blizn "
             f"i rozstępów. Ocena {RATING}/5 z {REVIEWS_COUNT} opinii. "
             "Obsługa po polsku, ukraińsku, rosyjsku i angielsku.")
    L.append("")
    L.append("## Fakty")
    L.append(f"- Nazwa: Salon Urody BAD ANGEL")
    L.append("- Adres: aleja Wyzwolenia 5/10, 70-552 Szczecin, Polska "
             "(wejście od ul. Małopolskiej)")
    L.append("- Dzielnica: Centrum / Śródmieście, obok placu Rodła")
    if PHONE:
        L.append(f"- Telefon: {PHONE}")
    L.append("- Godziny otwarcia: poniedziałek – niedziela, 09:00 – 20:00")
    L.append(f"- Ocena: {RATING}/5 ({REVIEWS_COUNT} opinii" + (", Booksy)" if BOOKSY_ON else ")"))
    L.append(f"- Rezerwacja: wyłącznie online przez Booksy — {BOOKSY}" if BOOKSY_ON else f"- Rezerwacja: wiadomość na Instagramie — {IG}")
    L.append("- Płatność: gotówka i karta")
    L.append("- Języki obsługi: polski, ukraiński, rosyjski, angielski")
    L.append("- Udogodnienia: parking, Wi-Fi")
    L.append(f"- Strona: {SITE_URL}/")
    L.append("")
    L.append("## Cennik (PLN)")
    for c in CATEGORIES:
        L.append("")
        L.append(f"### {c['name']} — {SITE_URL}/usluga-{c['slug']}.html")
        L.append(c["intro"])
        for name, desc, dur, price in c["items"]:
            L.append(f"- {name} — {price} — {dur}")
    L.append("")
    L.append("## Strony szczegółowe")
    for l in LANDINGS:
        L.append(f"- [{l['h1']}]({SITE_URL}/{l['slug']}.html): {l['desc']}")
    L.append("")
    L.append("## Zespół")
    for m in MASTERS:
        L.append(f"- {m['name']} — {SITE_URL}/mistrz-{m['slug']}.html")
    L.append("")
    L.append("## Częste pytania")
    for c in CATEGORIES:
        blk = CAT_SEO.get(c["slug"])
        if not blk:
            continue
        for qa in blk["faq"]:
            L.append(f"- **{qa['q']['pl']}** {qa['a']['pl']}")
    for l in LANDINGS:
        for q, a in l["faq"]:
            L.append(f"- **{q}** {a}")
    L.append("")
    L.append("## Wersje językowe")
    for lang in LANGS:
        L.append(f"- {LANG_LABEL[lang]}: {SITE_URL}{U_lang(lang)}")
    L.append("")
    return "\n".join(L)


def build_robots():
    ai = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in AI_BOTS)
    return (f"User-agent: *\nAllow: /\n\n{ai}"
            f"Sitemap: {SITE_URL}/sitemap.xml\n")


def build_lang(lang):
    """Generuje komplet stron dla jednego jezyka.

    Polski (jezyk glowny) laduje w korzeniu pod tymi samymi nazwami plikow co
    dotad — zaindeksowane adresy zostaja bez zmian. Reszta w /uk/, /ru/, /en/.
    """
    global CUR
    CUR = lang
    sub = "" if lang == "pl" else lang
    if sub:
        os.makedirs(os.path.join(ROOT, sub), exist_ok=True)

    def wl(name, content):
        w(os.path.join(sub, name) if sub else name, content)

    wl("index.html", build_index())
    wl("portfolio.html", build_portfolio())
    wl("kalkulator.html", build_calculator())
    for c in CATEGORIES:
        wl(f"usluga-{c['slug']}.html", build_service(c))
    for m in MASTERS:
        wl(f"mistrz-{m['slug']}.html", build_master(m))
    if lang == "pl":
        for l in LANDINGS:
            wl(f"{l['slug']}.html", build_landing(l))

    # sprzatanie stron po usunietych mistrzyniach/uslugach
    valid = ({f"usluga-{c['slug']}.html" for c in CATEGORIES}
             | {f"mistrz-{m['slug']}.html" for m in MASTERS})
    base = os.path.join(ROOT, sub) if sub else ROOT
    for p in glob.glob(os.path.join(base, "usluga-*.html")) + glob.glob(os.path.join(base, "mistrz-*.html")):
        if os.path.basename(p) not in valid:
            os.remove(p)
            print("usunięto", os.path.relpath(p, ROOT))
    # adresy, ktore zdazyly trafic do Google, dostaja przekierowanie zamiast 404
    for name, target in REMOVED_PAGES.items():
        if name in valid or (sub and not name.startswith(("usluga-", "mistrz-"))):
            continue
        wl(name, redirect_html(U_lang(lang, target)))


# Strony zdjete ze strony (oferta/zespol wg Booksy, 2026-09-15/16) -> dokad odsylac.
# Landingi sa tylko po polsku, wiec w /uk /ru /en powstaja same usluga-/mistrz-.
REMOVED_PAGES = {
    "usluga-depilacja.html": "index.html#uslugi",
    "depilacja-woskiem-szczecin.html": "index.html#uslugi",
    "mistrz-lidia.html": "index.html#zespol",
    "mistrz-anna.html": "index.html#zespol",
    "mistrz-aryna.html": "index.html#zespol",
    "usluga-wlosy.html": "index.html#uslugi",
    "warkoczyki-szczecin.html": "index.html#uslugi",
    "mistrz-weronika.html": "index.html#zespol",
    "mistrz-fabian.html": "index.html#zespol",
}


def redirect_html(url):
    canon = url.split("#")[0].replace("index.html", "")
    return (f'<!doctype html><html lang="pl"><head><meta charset="utf-8">'
            f'<meta name="robots" content="noindex"><link rel="canonical" href="{SITE_URL}{canon}">'
            f'<meta http-equiv="refresh" content="0;url={url}"><title>Przekierowanie</title></head>'
            f'<body><a href="{url}">Przejdź na stronę salonu</a></body></html>\n')


def main():
    global CUR
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    CUR = "pl"
    w("sitemap.xml", build_sitemap())
    w("robots.txt", build_robots())
    w("llms.txt", build_llms_txt())
    if DOMAIN:
        w("CNAME", DOMAIN + "\n")
    w("styles.css", CSS.strip() + "\n")
    w("translations.js", build_translations_js())
    w("app.js", build_app_js())
    for lang in LANGS:
        build_lang(lang)
    CUR = "pl"
    w("README.md", build_readme())
    save_img_sizes()
    report_price_misses()
    print(f"Gotowe — {len(LANGS)} jezyki x {len(all_pages())} stron.")


if __name__ == "__main__":
    main()
