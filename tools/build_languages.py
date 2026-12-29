"""Собирает весь сайт на 12 языках из английских страниц.

Запуск из корня репозитория: python tools/build_languages.py
- Английские и русские страницы правятся руками. Скрипт только обновляет в них меню языков, hreflang и автовыбор языка.
- Остальные языки целиком пересобираются: английская страница + тексты.
  Главная, «Европа в огне», шапка и подвал - site_texts_1.py и _2.py, остальные игры («Ягодки» тоже) и страница 404 -
  site_texts_games_1.py и _2.py, политика и условия - tools/legal/<язык>.txt (как устроены, написано в legal_pages.py).
- Условия покупок через Робокассу есть только на русском, их сборщик не трогает.
- Поменялся английский текст - скрипт остановится и покажет, какую строку он не нашёл.
"""
import html
import re
from pathlib import Path

import legal_pages
from site_texts_1 import TEXTS as FIRST
from site_texts_2 import TEXTS as SECOND
from site_texts_games_1 import GAMES as THIRD
from site_texts_games_2 import GAMES as FOURTH

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://fugames.studio"
VERSION = "2912a"
NAMES = {
    "en": "English", "ru": "Русский", "de": "Deutsch", "es": "Español", "fr": "Français", "it": "Italiano",
    "pt": "Português", "tr": "Türkçe", "id": "Bahasa Indonesia", "ar": "العربية", "hi": "हिन्दी",
    "ja": "日本語", "ko": "한국어", "zh": "中文",
}
LOCALES = {
    "en": "en_US", "ru": "ru_RU", "de": "de_DE", "es": "es_ES", "fr": "fr_FR", "it": "it_IT", "pt": "pt_BR",
    "tr": "tr_TR", "id": "id_ID", "ar": "ar_AR", "hi": "hi_IN", "ja": "ja_JP", "ko": "ko_KR", "zh": "zh_CN",
}
SCRIPTS = {"ar": "tall", "hi": "tall", "ja": "cjk", "ko": "cjk", "zh": "cjk"}
HOME, GAME, VILLAGE, BERRY, LOST = "/", "/games/europe-at-war/", "/games/raspberry-village/", "/games/sweet-raspberry/", "/404.html"
# Адрес: номер игры (он же в ключах g2, d2, 2s...) и название.
OTHERS = {
    "/games/frontline-defense/": ("2", "WW2 Frontline Defense"), "/games/steel-skirmish/": ("3", "Steel Skirmish"),
    "/games/zombie-auto-defense/": ("4", "Zombie Auto Defense"), "/games/farm-match/": ("5", "Farm Match"),
    "/games/flip-and-match/": ("6", "Flip &amp; Match"),
    "/games/juicy-apple/": ("8", "Juicy Apple"), "/games/sins-and-desires/": ("9", "Sins and Desires"),
}
LEGAL = {page: name for name, page in legal_pages.PAGES.items()}
PAGES = (HOME, GAME, VILLAGE, BERRY, *OTHERS, *LEGAL, LOST)
# Имя страницы для счётчика (assets/pult.js), на пульте оно переводится обратно в название.
COUNTED = {HOME: "home", LOST: "404", "/privacy/": "site-privacy", "/games/europe-at-war/privacy/": "game-privacy",
           "/games/europe-at-war/terms/": "game-terms", **{page: page.split("/")[2] for page in (GAME, VILLAGE, BERRY, *OTHERS)}}

# Человек пришёл извне на английскую страницу, а браузер у него на другом языке: открываем его язык.
# Переход внутри сайта не трогаем, иначе английский нельзя было бы выбрать в меню.
# fu_from - откуда пришёл человек: на новой странице браузер этого уже не скажет. Счётчик прочтёт и уберёт из адреса.
REDIRECT = (
    "<script data-language-choice>if(!document.referrer.startsWith(location.origin+'/')){"
    "const l=(navigator.languages||[navigator.language||'']).map(t=>t.toLowerCase().split('-')[0])"
    f".find(t=>'{' '.join(NAMES)}'.split(' ').includes(t));"
    "if(l&&l!=='en'){window.fuLeaving=1;location.replace('/'+l+location.pathname+location.search+(location.search?'&':'?')"
    "+'fu_from='+(document.referrer.split('/')[2]||'')+location.hash)}}</script>"
)
# Несуществующий адрес: язык берём из адреса (/de/...), иначе из браузера.
LOST_REDIRECT = (
    f"<script data-language-choice>{{const a='{' '.join(NAMES)}'.split(' '),p=location.pathname.split('/')[1],"
    "l=a.includes(p)?p:document.referrer.startsWith(location.origin+'/')?'en':"
    "(navigator.languages||[navigator.language||'']).map(t=>t.toLowerCase().split('-')[0]).find(t=>a.includes(t));"
    "if(l&&l!=='en'){window.fuLeaving=1;location.replace('/'+l+'/404.html?fu_from='+(document.referrer.split('/')[2]||''))}}</script>"
)
GLOBE = (
    '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true">'
    '<circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c3 3 4 6 4 9.5s-1 6.5-4 9.5c-3-3-4-6-4-9.5s1-6.5 4-9.5z"/></svg>'
)


def parse(block):
    return dict(line.split(": ", 1) for line in block.strip().splitlines())


TEXTS = {lang: parse(block) for lang, block in {**FIRST, **SECOND}.items()}
GAME_TEXTS = {lang: parse(block) for lang, block in {**THIRD, **FOURTH}.items()}


def address(lang, page):
    return page if lang == "en" else f"/{lang}{page}"


def file(lang, page):
    path = ROOT / address(lang, page).lstrip("/")
    return path if page == LOST else path / "index.html"


def swap(text, old, new, count=None):
    found = text.count(old)
    if not found or (count and found != count):
        raise SystemExit(f"Нашёл {found} раз вместо {count or 'хотя бы одного'}: {old[:120]}")
    return text.replace(old, new)


def between(text, start, end, new):
    pattern = re.compile(re.escape(start) + ".*?" + re.escape(end), re.S)
    if len(pattern.findall(text)) != 1:
        raise SystemExit(f"Не нашёл один кусок {start[:60]} ... {end[:60]}")
    return pattern.sub(lambda _: new, text)


def shared(text, lang, page, label):
    """Общее для всех 14 языков: hreflang, меню языков, стили, счётчик."""
    links = "".join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{address(x, page)}">' for x in NAMES)
    links += f'<link rel="alternate" hreflang="x-default" href="{SITE}{page}">'
    text = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">)+', links, text, count=1)
    others = "".join(f'<meta property="og:locale:alternate" content="{LOCALES[x]}">' for x in NAMES if x != lang)
    text = re.sub(r'(<meta property="og:locale:alternate" content="[^"]+">)+', others, text, count=1)
    every = ",".join(f'"{x}"' for x in NAMES)
    text = re.sub(r'"alternateName":"FuGames Studio","url":"https://fugames.studio/","inLanguage":\[[^\]]+\]',
                  f'"alternateName":"FuGames Studio","url":"https://fugames.studio/","inLanguage":[{every}]', text)
    items = "".join(
        f'<a href="{address(x, page)}" hreflang="{x}" lang="{x}" dir="{"rtl" if x == "ar" else "ltr"}" data-language-link'
        + (' aria-current="page"' if x == lang else "") + f">{name}</a>" for x, name in NAMES.items())
    menu = (f'<details class="language-menu" data-language-menu><summary aria-label="{label}: {NAMES[lang]}">{GLOBE}'
            f'<span>{lang.upper()}</span></summary><nav aria-label="{label}">{items}</nav></details>')
    text, done = re.subn(r'<nav class="language-switcher".*?</nav>|<details class="language-menu".*?</details>',
                         lambda _: menu, text, count=1, flags=re.S)
    if not done:
        raise SystemExit(f"Нет меню языков: {lang} {page}")
    text = re.sub(r'<link rel="stylesheet" href="/assets/languages\.css[^"]*">', "", text)
    text = swap(text, "</head>", f'<link rel="stylesheet" href="/assets/languages.css?v={VERSION}"></head>', 1)
    text = re.sub(r"<script src=\"/assets/pult\.js[^>]*></script>", "", text)
    text = swap(text, '<script src="/assets/site.js" defer></script>',
                f'<script src="/assets/pult.js?v={VERSION}" data-page="{COUNTED[page]}" defer></script><script src="/assets/site.js" defer></script>', 1)
    return re.sub(r"(/assets/eaw-start\.(?:js|css))\?v=\w+", rf"\1?v={VERSION}", text)


def translate(text, lang, page, t):
    """Английская страница -> язык lang."""
    e = {key: html.escape(value, quote=False) for key, value in t.items()}
    e |= {key: html.escape(GAME_TEXTS[lang][key], quote=False) for key in ("gv", "dv")}  # карточка «Деревни»
    new_tab = f'<span class="sr-only"> {e["tab"]}</span>'
    if page in LEGAL:
        text = legal_pages.render(LEGAL[page], text, legal_pages.load(lang), e["tab"])
    text = swap(text, '<html lang="en"', f'<html lang="{lang}"' + (' dir="rtl"' if lang == "ar" else "") + f' data-script="{SCRIPTS.get(lang, "latin")}"', 1)
    # Без этой пометки турецкие заглавные превращают Android в ANDROİD.
    text = text.replace("<span>Android · Web</span>", '<span lang="en">Android · Web</span>')
    text = swap(text, f'<link rel="canonical" href="{SITE}{page}">', f'<link rel="canonical" href="{SITE}{address(lang, page)}">', 1)
    text = swap(text, f'<meta property="og:url" content="{SITE}{page}">', f'<meta property="og:url" content="{SITE}{address(lang, page)}">', 1)
    text = swap(text, '<meta property="og:locale" content="en_US">', f'<meta property="og:locale" content="{LOCALES[lang]}">', 1)
    if lang in ("tr", "ar", "hi"):
        text = swap(text, '<link rel="preload" href="/assets/barlow-condensed-700.woff2" as="font" type="font/woff2" crossorigin>', "", 1)

    # Шапка, подвал, плашка аналитики
    text = swap(text, "Skip to content", e["skip"], 1)
    text = swap(text, 'aria-label="FuGames home"', 'aria-label="FuGames"', 2)
    text = swap(text, '<a class="brand" href="/"', f'<a class="brand" href="/{lang}/"', 2)
    text = swap(text, 'aria-label="Main navigation"', f'aria-label="{e["menu"]}"', 1)
    text = swap(text, 'aria-label="Mobile navigation"', f'aria-label="{e["menu"]}"', 1)
    text = swap(text, 'aria-label="Menu"><span class="menu-label">Menu<', f'aria-label="{e["menu"]}"><span class="menu-label">{e["menu"]}<', 1)
    for anchor, english, key in (("games", "Our games", "games"), ("studio", "The studio", "studio"), ("contact", "Contact", "contact")):
        text = re.sub(rf'<a href="/#{anchor}"([^>]*)>{english}</a>', lambda m, a=anchor, k=key: f'<a href="/{lang}/#{a}"{m[1]}>{e[k]}</a>', text)
    text = swap(text, 'href="/#contact">Get in touch', f'href="/{lang}/#contact">{e["touch"]}', 1)
    text = swap(text, "Independent games. Made with intent.", e["tag"], 1)
    text = swap(text, "Back to top", e["top"], 1)
    text = swap(text, "<span>Subotica, Serbia</span>", f'<span>{e["place"]}</span>', 1)
    text = swap(text, ">Website privacy<", f'>{e["sitepriv"]}<', 1)
    text = swap(text, "hidden>Analytics choices<", f'hidden>{e["achoice"]}<', 1)
    text = swap(text, ">Optional analytics<", f'>{e["achoice"]}<', 1)
    text = swap(text, "OK to count visits with Google Analytics?", e["aask"], 1)
    text = swap(text, ">Learn more<", f'>{e["amore"]}<', 1)
    text = swap(text, "Analytics is currently allowed.", e["aon"], 1)
    text = swap(text, "Analytics is currently off.", e["aoff"], 1)
    text = swap(text, "data-analytics-allow>OK<", f'data-analytics-allow>{e["ayes"]}<', 1)
    text = swap(text, "data-analytics-decline>No<", f'data-analytics-decline>{e["ano"]}<', 1)
    text = swap(text, "Close without changing your choice", e["aclose"], 1)
    text = text.replace('<span class="sr-only"> (opens in a new tab)</span>', new_tab)

    # Карточки игр
    cards = {
        "Europe at War": ("Turn-based 4X strategy", "1"), "WW2 Frontline Defense": ("Idle shooter · Tower defense", "2"),
        "Steel Skirmish": ("Tank action · Arcade", "3"), "Zombie Auto Defense": ("Idle · Wave defense", "4"),
        "Farm Match": ("Memory puzzle · Farm management", "5"), "Flip &amp; Match": ("Memory puzzle · Medieval", "6"),
        "Sweet Raspberry": ("Arcade · Winter farm", "7"), "Juicy Apple": ("Ball shooter · Casual", "8"),
        "Sins and Desires": ("Visual novel · Mystery &amp; romance", "9"), "Raspberry Village": ("Farm Tycoon", "v"),
    }
    shown = [name for name in cards if f'translate="no">{name}</a></h3>' in text]
    for name in shown:
        genre, number = cards[name]
        text = swap(text, f"<span>{genre}</span>", f'<span>{e["g" + number]}</span>')
        text = swap(text, f'aria-label="Explore {name}"', f'aria-label="{e["open"]}: {name}"')
        text, done = re.subn(rf'(translate="no">{re.escape(name)}</a></h3><p>)[^<]+(</p>)', lambda m, n=number: m[1] + e["d" + n] + m[2], text)
        if done != 1:
            raise SystemExit(f"Описание {name}: {done}")
        text = re.sub(rf'(aria-label="{re.escape(e["open"])}: {re.escape(name)}"(?: draggable="false")?>(?:<div class="feature-art">)?<img [^>]*?alt=")[^"]+', lambda m, n=name: m[1] + n, text)
    text = text.replace("Explore game", e["open"])
    text = re.sub(r'href="/(games/|privacy/|")', rf'href="/{lang}/\1', text)
    if page in OTHERS:
        return other(text, lang, page, e)
    if page == VILLAGE:
        return village(text, lang, e)
    if page == BERRY:
        return berry(text, lang, e)
    if page in LEGAL:
        note = html.escape(legal_pages.load(lang)["note"], quote=False)
        note = note.replace("[[", f'<a href="{page}" hreflang="en">').replace("]]", "</a>")
        return swap(text, '<p class="legal-date">', f'<p class="legal-note">{note}</p><p class="legal-date">', 1)
    if page == LOST:
        return lost(text, e)
    return (home if page == HOME else game)(text, lang, t, e)


def other(text, lang, page, e):
    """Страницы семи игр."""
    number, name = OTHERS[page]
    english = {key: html.escape(value, quote=False) for key, value in GAME_TEXTS["en"].items()}
    e = {**e, **{key: html.escape(value, quote=False) for key, value in GAME_TEXTS[lang].items()}}
    text = swap(text, f"{name} - Play &amp; Discover", f'{name} - {e["g" + number]}', 3)
    text = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m[1] + e["d" + number], text)
    plain = html.unescape(e["d" + number]).replace('"', '\\"')
    text, done = re.subn(r'("@type":"VideoGame".*?"description":")[^"]*(","url":")[^"]*(".*?"genre":")[^"]*',
                         lambda m: m[1] + plain + m[2] + SITE + address(lang, page) + m[3] + html.unescape(e["g" + number]), text, count=1, flags=re.S)
    if done != 1:
        raise SystemExit(f"Нет описания для поисковиков: {page}")
    a = text.index("<main")
    head, main = text[:a], text[a:]
    main = re.sub(r'(<div class="game-page-heading"><div><p class="eyebrow">)[^<]*', lambda m: m[1] + e["g" + number], main, count=1)
    main = re.sub(r'(<figure class="game-hero-image[^>]*><img [^>]*?alt=")[^"]*', lambda m: m[1] + name, main, count=1)
    main, done = re.subn(r'(<div class="game-summary"><span class="eyebrow">)Made by FuGames(</span><p>)[^<]*',
                         lambda m: m[1] + e["made"] + m[2] + e["d" + number], main, count=1)
    if done != 1:
        raise SystemExit(f"Нет описания игры: {page}")
    main = re.sub(r"\bPlay on ([^<]+?)( <span)", lambda m: (e["droid"] if m[1] == "Android" else e["playon"].replace("{p}", m[1])) + m[2], main)
    main = re.sub(r">Listed as ([^<]+)<", lambda m: f'>{e["listed"].replace("{n}", m[1])}<', main)
    for old, new in (("Play on Android", "droid"), ("Get it on RuStore", "rustore"), ("Or play in your browser", "orweb"), ("Play in your browser", "web"),
                     ("Also available on", "also"), ("Available on", "avail"), ("More places to play", "places")):
        main = main.replace(old, e[new])
    main = swap(main, "</span> All games", f'</span> {e["all"]}', 1)
    main = swap(main, 'href="/#games"', f'href="/{lang}/#games"')
    main = swap(main, "Choose where you’d like to play. Availability and sign-in requirements vary by platform.", e["pnote"], 1)
    main = swap(main, "Inside the game", e["inside"], 1)
    main = swap(main, f">{english[number + 's']}<", f">{e[number + 's']}<", 2)
    for key in ("b", "h1", "p1", "h2", "p2", "h3", "p3"):
        main = swap(main, f">{english[number + key]}<", f">{e[number + key]}<", 1)
    if "related-section" in main:  # у Sins and Desires похожих игр нет
        main = swap(main, "Keep exploring", e["keep"], 1)
        main = swap(main, "All FuGames games", e["allg"], 1)
    main = swap(main, f"Need a hand with {name}?", e["needh"].replace("Europe at War", name), 1)
    return head + swap(main, "Contact player support", e["support"], 1)


def berry(text, lang, e):
    """Страница «Ягодок»: кнопки и ролик как у «Европы в огне», а слова взяты из самой игры."""
    english = {key: html.escape(value, quote=False) for key, value in GAME_TEXTS["en"].items()}
    e = {**e, **{key: html.escape(value, quote=False) for key, value in GAME_TEXTS[lang].items()}}
    text = swap(text, "Sweet Raspberry - Cozy Winter Farm Game, Play Free Online", f'Sweet Raspberry - {e["g7"]} | FuGames', 3)
    text = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m[1] + e["d7"], text)
    plain = html.unescape(e["d7"]).replace('"', '\\"')
    text, done = re.subn(r'("@type":"VideoGame".*?"description":")[^"]*(","url":")[^"]*(".*?"genre":")[^"]*(".*?"inLanguage":")en',
                         lambda m: m[1] + plain + m[2] + SITE + address(lang, BERRY) + m[3] + html.unescape(e["g7"]) + m[4] + lang, text, count=1, flags=re.S)
    if done != 1:
        raise SystemExit("Нет описания «Ягодок» для поисковиков")
    text = re.sub(r"(/assets/berry/(?:arcade|village|tree|house|poster))-en\.webp", rf"\1-{lang}.webp", text)
    text = swap(text, 'href="/#games"><span aria-hidden="true">←</span> All games', f'href="/{lang}/#games"><span aria-hidden="true">←</span> {e["all"]}', 1)
    text = swap(text, '<p class="game-subtitle">Arcade · Winter farm', f'<p class="game-subtitle">{e["g7"]}', 1)
    text = swap(text, 'aria-label="Play Sweet Raspberry"', 'aria-label="Sweet Raspberry"', 1)
    text = swap(text, "<strong>Play in your browser</strong>", f'<strong>{e["web"]}</strong>', 1)
    text = swap(text, "<strong>Play on GamePix</strong>", f'<strong>{e["playon"].replace("{p}", "GamePix")}</strong>', 1)
    text = swap(text, "No download<", f'{e["nodl"]}<', 2)
    text = swap(text, 'alt="QR code for the Sweet Raspberry page"', 'alt="QR: Sweet Raspberry"', 1)
    text = swap(text, "<strong>Play on your phone</strong>Point your camera here to open this page with the right button for your phone.", f'<strong>{e["qr"]}</strong>{e["qrt"]}', 1)
    text = swap(text, 'data-pause="Pause trailer" data-play="Play trailer" aria-label="Play trailer"', f'data-pause="{e["pause"]}" data-play="{e["play"]}" aria-label="{e["play"]}"', 1)
    text = swap(text, 'data-on="Turn sound on" data-off="Turn sound off" aria-label="Turn sound on"', f'data-on="{e["on"]}" data-off="{e["off"]}" aria-label="{e["on"]}"', 1)
    text = swap(text, f'Sweet Raspberry. {english["7s"]}', f'Sweet Raspberry. {e["7s"]}', 2)
    for key in ("7h1", "7v", "7h3", "7c"):
        text = swap(text, f'aria-label="Open in a new tab. {english[key]}"', f'aria-label="{e[key]} {e["tab"]}"', 1)
        text = swap(text, f'alt="{english[key]}"', f'alt="{e[key]}"', 1)
    for key in ("7s", "7b", "7h1", "7p1", "7h2", "7p2", "7h3", "7p3", "7o"):
        text = swap(text, f">{english[key]}<", f">{e[key]}<", 1)
    for old, new in (("Made by FuGames", "made"), ("Inside the game", "inside"), ("Keep exploring", "keep"), ("All FuGames games", "allg"), ("Contact player support", "support")):
        text = swap(text, old, e[new], 1)
    text = swap(text, 'href="/#games"', f'href="/{lang}/#games"')
    return swap(text, "Need a hand with Sweet Raspberry?", e["needh"].replace("Europe at War", "Sweet Raspberry"), 1)


def village(text, lang, e):
    """Страница «Малиновой деревни»: устроена как у «Ягодок», слова с карточек площадок."""
    english = {key: html.escape(value, quote=False) for key, value in GAME_TEXTS["en"].items()}
    e = {**e, **{key: html.escape(value, quote=False) for key, value in GAME_TEXTS[lang].items()}}
    text = swap(text, f'{english["vn"]} - Play Free Online', f'{e["vn"]} | FuGames', 3)
    text = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m[1] + e["dv"], text)
    plain = html.unescape(e["dv"]).replace('"', '\\"')
    text, done = re.subn(r'("@type":"VideoGame".*?"description":")[^"]*(","url":")[^"]*(".*?"genre":")[^"]*(".*?"inLanguage":")en',
                         lambda m: m[1] + plain + m[2] + SITE + address(lang, VILLAGE) + m[3] + html.unescape(e["gv"]) + m[4] + lang, text, count=1, flags=re.S)
    if done != 1:
        raise SystemExit("Нет описания «Деревни» для поисковиков")
    text = re.sub(r"(/assets/village/(?:giant|jam|village|flight|og))-en\.(webp|jpg)", rf"\1-{lang}.\2", text)
    text = swap(text, 'href="/#games"><span aria-hidden="true">←</span> All games', f'href="/{lang}/#games"><span aria-hidden="true">←</span> {e["all"]}', 1)
    text = swap(text, f'<p class="game-subtitle">{english["gv"]}', f'<p class="game-subtitle">{e["gv"]}', 1)
    text = swap(text, 'aria-label="Play Raspberry Village"', 'aria-label="Raspberry Village"', 1)
    text = swap(text, "<strong>Play in your browser</strong>", f'<strong>{e["web"]}</strong>', 1)
    text = swap(text, "<strong>Play on GamePix</strong>", f'<strong>{e["playon"].replace("{p}", "GamePix")}</strong>', 1)
    text = swap(text, "No download<", f'{e["nodl"]}<', 2)
    text = swap(text, 'alt="QR code for the Raspberry Village page"', 'alt="QR: Raspberry Village"', 1)
    text = swap(text, "<strong>Play on your phone</strong>Point your camera here to open this page with the right button for your phone.", f'<strong>{e["qr"]}</strong>{e["qrt"]}', 1)
    text = swap(text, 'data-pause="Pause trailer" data-play="Play trailer" aria-label="Play trailer"', f'data-pause="{e["pause"]}" data-play="{e["play"]}" aria-label="{e["play"]}"', 1)
    text = swap(text, 'data-on="Turn sound on" data-off="Turn sound off" aria-label="Turn sound on"', f'data-on="{e["on"]}" data-off="{e["off"]}" aria-label="{e["on"]}"', 1)
    text = swap(text, f'Raspberry Village. {english["vs"]}', f'Raspberry Village. {e["vs"]}', 2)
    for key in ("vg", "vh1", "vh2", "vh3"):
        text = swap(text, f'aria-label="Open in a new tab. {english[key]}"', f'aria-label="{e[key]} {e["tab"]}"', 1)
        text = swap(text, f'alt="{english[key]}"', f'alt="{e[key]}"', 1)
    for key in ("vs", "vb", "vh1", "vp1", "vh2", "vp2", "vh3", "vp3"):
        text = swap(text, f">{english[key]}<", f">{e[key]}<", 1)
    for old, new in (("Made by FuGames", "made"), ("Inside the game", "inside"), ("Keep exploring", "keep"), ("All FuGames games", "allg"), ("Contact player support", "support")):
        text = swap(text, old, e[new], 1)
    text = swap(text, 'href="/#games"', f'href="/{lang}/#games"')
    return swap(text, "Need a hand with Raspberry Village?", e["needh"].replace("Europe at War", "Raspberry Village"), 1)


def named(text, lang):
    """У «Малиновой деревни» имя и обложка на каждом языке свои."""
    text = text.replace("/assets/village/cover-en.webp", f"/assets/village/cover-{lang}.webp")
    return text.replace("Raspberry Village", html.escape(GAME_TEXTS[lang]["nv"], quote=False))


def lost(text, e):
    """Страница 404."""
    english = GAME_TEXTS["en"]
    e = {**e, **{key: html.escape(value, quote=False) for key, value in GAME_TEXTS[re.search('lang="(..)"', text)[1]].items()}}
    text = swap(text, english["nft"], e["nft"], 3)
    text = swap(text, "Find your way back to the FuGames game collection.", e["nfp"], 3)
    text = swap(text, f'404 / {english["nfe"]}', f'404 / {e["nfe"]}', 1)
    text = swap(text, f'{english["nfa"]}<br>{english["nfb"]}', f'{e["nfa"]}<br>{e["nfb"]}', 1)
    text = swap(text, english["nfp"], e["nfp"], 1)
    return swap(text, english["nfh"], e["nfh"], 1)


def home(text, lang, t, e):
    gap = "" if lang in ("ja", "zh") else " "
    text = swap(text, "FuGames - Independent Game Studio", f'FuGames - {e["indie"]}', 3)
    text = swap(text, "Discover Europe at War and the FuGames collection of strategy, arcade, puzzle and story games. Independent games by Ilia Shutai, based in Subotica, Serbia.", e["mdesc"], 3)
    text = swap(text, "</span> Independent game studio</p>", f'</span> {e["indie"]}</p>', 1)
    text = swap(text, 'SMALL STUDIO<br>BIG <span class="accent">PLAY</span>', f'{e["h1a"]}<br>{e["h1b"]}{gap}<span class="accent">{e["h1c"]}</span>', 1)
    text = swap(text, "Worlds to conquer. Stories to discover.<br>And always, one more round.", f'{e["hd1"]}<br>{e["hd2"]}', 1)
    text = swap(text, "We’re FuGames. Independent games from Subotica, Serbia, created by Ilia Shutai.", e["note"], 1)
    text = swap(text, "Find your next game", e["find"], 1)
    text = swap(text, "Meet us on YouTube", e["yt"], 1)
    text = swap(text, ' aria-roledescription="carousel" aria-label="Featured games"', f' aria-label="{e["featured"]}"', 1)
    text = swap(text, ' aria-roledescription="slide"', "", 9)
    text = re.sub(r'aria-label="(\d+) of 9: ', r'aria-label="\1 / 9: ', text)
    text = swap(text, "</span> In the spotlight</span>", f'</span> {e["spot"]}</span>', 1)
    text = swap(text, "Previous game", e["prev"], 1)
    text = swap(text, "Next game", e["next"], 1)
    for english, key in (("THINK STRATEGICALLY", "t1"), ("FOLLOW YOUR CURIOSITY", "t2"), ("PLAY YOUR WAY", "t3"), ("ONE MORE ROUND", "t4")):
        text = swap(text, english, e[key], 1)
    text = swap(text, "01 / The collection", f'01 / {e["coll"]}', 1)
    text = swap(text, "FIND YOUR<br>", f'{e["f1h"]}<br>', 1)
    text = swap(text, "NEXT OBSESSION", e["f2h"], 1)
    text = swap(text, "From the big picture to the perfect little break.<br>Explore the games made by FuGames.", f'{e["l1"]}<br>{e["l2"]}', 1)
    text = swap(text, "Filter games by category", e["coll"], 1)
    text = swap(text, ">All games <", f'>{e["all"]} <', 1)
    text = swap(text, ">Strategy &amp; action<", f'>{e["c1"]}<', 1)
    text = swap(text, ">Puzzles &amp; arcade<", f'>{e["c2"]}<', 1)
    text = swap(text, ">Stories<", f'>{e["c3"]}<', 1)
    text = swap(text, 'aria-atomic="true">9 games to explore<', f'aria-atomic="true" data-count="{e["count"]}">{e["count"].format(n=9)}<', 1)
    text = between(text, "<noscript>", "</noscript>", "")
    text = swap(text, "Independent game studio<br>Subotica, Serbia", f'{e["indie"]}<br>{e["place"]}', 1)
    text = swap(text, "02 / The studio", f'02 / {e["studio"]}', 1)
    text = swap(text, "INDEPENDENT SPIRIT<br>PERSONAL TOUCH", f'{e["s1"]}<br>{e["s2"]}', 1)
    text = swap(text, "A small studio with room for big ideas.", e["slead"], 1)
    text = swap(text, "FuGames is an independent game studio founded by <strong>Ilia Shutai</strong> - developer, game designer and producer based in Subotica, Serbia.",
                e["sfound"].format(n="<strong>Ilia Shutai</strong>"), 1)
    text = swap(text, "We make games across strategy, arcade, puzzles and interactive stories. The aim is simple: create games people want to return to, and keep making them better.", e["smake"], 1)
    text = swap(text, ">Founded by<", f'>{e["by"]}<', 1)
    text = swap(text, ">Based in<", f'>{e["based"]}<', 1)
    text = swap(text, "<strong>Subotica, Serbia</strong>", f'<strong>{e["place"]}</strong>', 1)
    text = swap(text, "More about the developer", e["more"], 1)
    text = swap(text, "03 / Get in touch", f'03 / {e["contact"]}', 1)
    text = swap(text, 'LET’S TALK<br><span class="accent">GAMES</span>', f'{e["k1"]}<br><span class="accent">{e["k2"]}</span>', 1)
    text = swap(text, "A question about a game?<br>A publishing opportunity or an idea to share?", f'{e["q1"]}<br>{e["q2"]}', 1)
    text = swap(text, ">Follow us<", f'>{e["soc"]}<', 1)
    return swap(text, "For player support, please include the game title and the platform you’re playing on.", e["qh"], 1)


def game(text, lang, t, e):
    title = f'Europe at War - {e["title"]}'
    text = swap(text, "Europe at War - Turn-Based WW2 Strategy for Android &amp; Web", title, 3)
    text = swap(text, "Play Europe at War free in your browser or on Android. Lead a nation in 1936, draw front lines and trade resources in a turn-based WW2 strategy game.", e["desc"], 4)
    text = swap(text, f'"url":"{SITE}{GAME}"', f'"url":"{SITE}/{lang}{GAME}"', 1)
    text = swap(text, '"genre":"Turn-based 4X strategy"', f'"genre":"{e["g1"]}"', 1)
    text = swap(text, '"inLanguage":"en"', f'"inLanguage":"{lang}"', 1)
    shots = ",".join(f'"{SITE}/assets/eaw/{x}-{lang}.webp"' for x in ("world", "fronts", "treaty", "ministers"))
    text = between(text, '"screenshot":[', "]", f'"screenshot":[{shots}]')
    text = swap(text, 'href="/#games"><span aria-hidden="true">←</span> All games', f'href="/{lang}/#games"><span aria-hidden="true">←</span> {e["all"]}', 1)
    text = swap(text, "Turn-based strategy · 1936", e["sub"], 1)
    text = swap(text, 'aria-label="Play Europe at War"', 'aria-label="Europe at War"', 1)
    text = swap(text, "world1936_en", f"world1936_{lang}", 1)
    text = swap(text, 'href="https://playhop.com/app/europe-at-war-502196"', f'href="https://playhop.com/app/europe-at-war-502196?lang={lang}"', 1)
    text = swap(text, "Download free", e["dl"], 1)
    text = swap(text, "<strong>Play in your browser</strong>", f'<strong>{e["web"]}</strong>', 2)
    text = swap(text, "· No download", f'· {e["nodl"]}', 2)
    text = swap(text, 'alt="QR code for the Europe at War page"', 'alt="QR: Europe at War"', 1)
    text = swap(text, "<strong>Play on your phone</strong>Point your camera here to open this page with the right button for your phone.", f'<strong>{e["qr"]}</strong>{e["qrt"]}', 1)
    text = swap(text, "Trailer: the 1936 world map, front-line battles, diplomacy and victory in Europe at War", e["video"], 2)
    text = swap(text, 'data-pause="Pause trailer" data-play="Play trailer" aria-label="Play trailer"', f'data-pause="{e["pause"]}" data-play="{e["play"]}" aria-label="{e["play"]}"', 1)
    text = swap(text, 'data-on="Turn sound on" data-off="Turn sound off" aria-label="Turn sound on"', f'data-on="{e["on"]}" data-off="{e["off"]}" aria-label="{e["on"]}"', 1)
    text = swap(text, "/assets/eaw/poster-en.webp", f"/assets/eaw/poster-{lang}.webp", 1)
    text = swap(text, "Made by FuGames", e["made"], 1)
    text = swap(text, "It’s 1936. Luxembourg has one region. Its neighbours have armies. Can you hold out for ten turns?", e["pitch"], 1)
    text = swap(text, ">Privacy policy", f'>{e["priv"]}', 2)
    text = swap(text, ">Terms of use", f'>{e["terms"]}', 2)
    text = swap(text, "More places to play", e["places"], 1)
    text = swap(text, "Choose where you’d like to play. Availability and sign-in requirements vary by platform.", e["pnote"], 1)
    text = swap(text, "Your first campaign", e["first"], 1)
    text = swap(text, "Which country will you lead?", e["which"], 1)
    text = swap(text, "Choose from 51 countries in your first campaign. Learn the controls as Germany in the Academy or pick your own nation right away. Win campaigns to unlock the other 30.", e["choose"], 1)
    text = swap(text, "<h3>France</h3>", f'<h3>{e["fr"]}</h3>', 1)
    text = swap(text, "Two borders are under threat. Where do you send the reserves? Divide the front into sectors, then give each general orders to advance or hold.", e["frt"], 1)
    text = swap(text, "<h3>Luxembourg</h3>", f'<h3>{e["lu"]}</h3>', 1)
    text = swap(text, "Between France, Belgium and Germany, there’s nowhere to retreat. Who will sign a pact with you before the first shot?", e["lut"], 1)
    text = swap(text, "<h3>Ecuador</h3>", f'<h3>{e["ec"]}</h3>', 1)
    text = swap(text, "Lead the world in exports for five consecutive turns. Each turn, secure at least 30% of global exports and supply resources that at least three other countries use.", e["ect"], 1)
    text = swap(text, ">World 1936<", f'>{e["world"]}<', 1)
    text = swap(text, "81 countries and 1,025 regions on the world map", e["worldp"], 1)
    for shot, english, key in (("world", "Europe at War political map in 1936", "a1"),
                               ("fronts", "Planning an offensive and assigning orders along a front", "a2"),
                               ("treaty", "Negotiating the terms of a diplomatic treaty", "a3"),
                               ("ministers", "Appointing ministers to the cabinet", "a4")):
        text = swap(text, f'aria-label="Open in a new tab. {english}"', f'aria-label="{e[key]} {e["tab"]}"', 1)
        text = swap(text, f'alt="{english}"', f'alt="{e[key]}"', 1)
        text = swap(text, f"/assets/eaw/{shot}-en.webp", f"/assets/eaw/{shot}-{lang}.webp", 2)
    text = swap(text, "Keep exploring", e["keep"], 1)
    text = swap(text, 'href="/#games">All FuGames games', f'href="/{lang}/#games">{e["allg"]}', 1)
    text = swap(text, "Need a hand with Europe at War?", e["needh"], 1)
    return swap(text, "Contact player support", e["support"], 1)


def sitemap():
    path = ROOT / "sitemap.xml"
    text = path.read_text(encoding="utf-8")
    entries = re.findall(r"<url><loc>([^<]+)</loc>.*?</url>", text, re.S)
    ours = {f"{SITE}{address(x, page)}" for x in NAMES for page in PAGES}
    rest = [m[0] for m in re.finditer(r"<url><loc>([^<]+)</loc>.*?</url>", text, re.S) if m[1] not in ours]
    made = []
    for page in PAGES:
        if page == LOST:
            continue
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{SITE}{address(x, page)}"/>' for x in NAMES)
        links += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{page}"/>'
        made += [f"<url><loc>{SITE}{address(x, page)}</loc>{links}</url>" for x in NAMES]
    path.write_text(text[:text.index("<url>")] + "".join(made + rest) + "</urlset>\n", encoding="utf-8", newline="\n")
    return len(entries), len(made) + len(rest)


def main():
    for texts, sample in ((TEXTS, "de"), (GAME_TEXTS, "en")):
        for lang, t in texts.items():
            if set(t) != set(texts[sample]):
                raise SystemExit(f"{lang}: разные строки {sorted(set(t) ^ set(texts[sample]))}")
    legal = legal_pages.load("en")
    now = legal_pages.snapshot()
    changed = [key for key in now if now[key] != legal.get(key)]
    if changed or list(now) != list(legal):
        raise SystemExit(f"Английские политика или условия изменились: {changed}. Поправь legal/en.txt и переводы.")
    for lang in TEXTS:
        legal_pages.check(lang, legal, legal_pages.load(lang))
    for page in PAGES:
        path = file("en", page)
        english = re.sub(r"<script data-language-choice>.*?</script>", "", path.read_text(encoding="utf-8"))
        english = shared(english, "en", page, "Website language")
        choice = LOST_REDIRECT if page == LOST else REDIRECT
        path.write_text(swap(english, '<meta charset="utf-8">', '<meta charset="utf-8">' + choice, 1), encoding="utf-8", newline="\n")
        path = file("ru", page)
        path.write_text(shared(path.read_text(encoding="utf-8"), "ru", page, "Язык сайта"), encoding="utf-8", newline="\n")
        for lang, t in TEXTS.items():
            path = file(lang, page)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(shared(named(translate(english, lang, page, t), lang), lang, page, t["lang"]), encoding="utf-8", newline="\n")
    print("Страниц:", len(PAGES) * len(NAMES), "| адресов в sitemap было и стало:", *sitemap())


if __name__ == "__main__":
    main()
