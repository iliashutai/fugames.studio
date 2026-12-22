"""Тексты трёх юридических страниц: разбирает английскую страницу на строки и собирает её обратно на другом языке.

В файлах tools/legal/<язык>.txt одна строка = "ключ: текст".
{mail} - ссылка на почту, [[текст]] - ссылка, адрес которой берётся из английской страницы.
en.txt - слепок английского текста. Поменялась английская страница - сборщик остановится и покажет строку:
поправь её в en.txt и во всех остальных языках.
"""
import html
import re
from pathlib import Path

FOLDER = Path(__file__).resolve().parent / "legal"
PAGES = {"site": "/privacy/", "priv": "/games/europe-at-war/privacy/", "terms": "/games/europe-at-war/terms/"}
MAIL = '<a href="mailto:fugames@proton.me">fugames@proton.me</a>'
OUT = re.compile(r'\s*<span aria-hidden="true">↗</span><span class="sr-only">[^<]*</span>')
BLOCK = re.compile(r"(<(h1|h2|p|li)\b[^>]*>)(.*?)(</\2>)", re.S)
LINK = re.compile(r"(<a [^>]*>)(.*?)</a>", re.S)


def lines(main):
    """[(начало, конец, текст)] всех строк страницы, кроме названия игры."""
    found = []
    for m in BLOCK.finditer(main):
        if 'translate="no"' in m[3]:
            continue
        text = LINK.sub(lambda a: f"[[{OUT.sub('', a[2])}]]", m[3].replace(MAIL, "{mail}"))
        found.append((m.start(3), m.end(3), html.unescape(text)))
    return found


def source(name, page):
    main = page[page.index("<main"):page.index("</main>")]
    made = {f"{name}.title": html.unescape(re.search("<title>(.*?) \\| FuGames</title>", page)[1]),
            f"{name}.desc": html.unescape(re.search('<meta name="description" content="([^"]*)"', page)[1]),
            f"{name}.back": html.unescape(re.search('class="back-link"[^>]*>← (.*?)</a>', main)[1])}
    made.update({f"{name}.{i:02}": x[2] for i, x in enumerate(lines(main), 1)})
    return made


def load(lang):
    return dict(x.split(": ", 1) for x in (FOLDER / f"{lang}.txt").read_text(encoding="utf-8").splitlines() if x.strip())


def check(lang, english, t):
    if list(english) != list(t):
        raise SystemExit(f"legal/{lang}.txt: другие строки {sorted(set(english) ^ set(t)) or 'не тот порядок'}")
    for key, text in english.items():
        for mark in ("{mail}", "[[", "]]"):
            if text.count(mark) != t[key].count(mark):
                raise SystemExit(f"legal/{lang}.txt {key}: разное число {mark}")
        if "<" in t[key] or "—" in t[key]:
            raise SystemExit(f"legal/{lang}.txt {key}: лишний < или длинное тире")


def render(name, page, t, tab):
    """Английская страница -> та же страница с текстами t. tab - перевод «(откроется в новой вкладке)»."""
    a, b = page.index("<main"), page.index("</main>")
    main = page[a:b]
    for i, (start, end, _) in reversed(list(enumerate(lines(main), 1))):
        links = [m for m in LINK.finditer(main[start:end]) if "mailto:" not in m[1]]
        text = html.escape(t[f"{name}.{i:02}"], quote=False)
        for link in links:
            tail = f' <span aria-hidden="true">↗</span><span class="sr-only"> {tab}</span>' if OUT.search(link[2]) else ""
            text = re.sub(r"\[\[(.*?)\]\]", lambda m, l=link: l[1] + m[1] + tail + "</a>", text, count=1)
        main = main[:start] + text.replace("{mail}", MAIL) + main[end:]
    main = re.sub(r'(class="back-link"[^>]*>)← .*?</a>', lambda m: f'{m[1]}<span aria-hidden="true">←</span> {html.escape(t[f"{name}.back"], quote=False)}</a>', main, count=1)
    page = page[:a] + main + page[b:]
    for key in ("title", "desc"):
        old = re.search("<title>(.*?) \\| FuGames</title>" if key == "title" else '<meta name="description" content="([^"]*)"', page)[1]
        page = page.replace(old, html.escape(t[f"{name}.{key}"]))
    return page


def snapshot():
    root = FOLDER.parent.parent
    made = {}
    for name, page in PAGES.items():
        made.update(source(name, (root / page.strip("/") / "index.html").read_text(encoding="utf-8")))
    made["note"] = "This page is a translation. [[Read the original in English]]."
    return made


if __name__ == "__main__":
    text = "".join(f"{k}: {v}\n" for k, v in snapshot().items())
    (FOLDER / "en.txt").write_text(text, encoding="utf-8", newline="\n")
    print(len(text.splitlines()), "строк,", len(text.split()), "слов")