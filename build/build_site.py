# -*- coding: utf-8 -*-
"""Сборка статического сайта ПЛЮСМЕСТО 2.0."""
import os, sys, json, shutil, html

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import art
import pages_core as C
import pages_more as M

SITE_URL = "https://plusmesto.example"  # заменить на рабочий домен


def e(s):
    return html.escape(s, quote=True)


NAV = [
    ("catalog.html", "Кладовые"),
    ("how.html", "Как это работает"),
    ("locations.html", "Объекты"),
    ("pricing.html", "Тарифы"),
    ("contacts.html", "Контакты"),
]


def shell(title, desc, path, body, jsonld="", cls=""):
    nav = "".join(
        f'<a href="{e(href)}"{" aria-current=\"page\"" if href == path else ""}>{e(name)}</a>'
        for href, name in NAV
    )
    drawer = "".join(f'<a href="{e(href)}">{e(name)}</a>' for href, name in NAV + [
        ("benefits.html", "Преимущества"), ("security.html", "Безопасность"),
        ("faq.html", "Вопросы"), ("account.html", "Личный кабинет")])
    fav = ("data:image/svg+xml," + art.mark(64, art.NAVY).replace("#", "%23").replace('"', "'"))
    head = f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<script>document.documentElement.className="js"</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE_URL}/{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ПЛЮСМЕСТО">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE_URL}/{path}">
<meta name="theme-color" content="#16334F">
<link rel="icon" href="{fav}">
<link rel="preload" href="assets/fonts/Unbounded-600.ttf" as="font" type="font/ttf" crossorigin>
<link rel="preload" href="assets/fonts/GolosText-400.ttf" as="font" type="font/ttf" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
{('<script type="application/ld+json">' + jsonld + '</script>') if jsonld else ''}
</head>
<body class="{cls}">
<a class="skip" href="#main">К содержанию</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="ПЛЮСМЕСТО — на главную">{art.mark(26, art.NAVY)}<span>ПЛЮСМЕСТО</span></a>
    <nav class="nav" aria-label="Основная навигация">{nav}</nav>
    <div class="head-cta"><a class="btn btn--sm" href="booking.html" data-cta="head"><span>Забронировать<span class="arr"></span></span></a></div>
    <button class="burger" aria-label="Меню" aria-expanded="false" aria-controls="drawer"><i></i></button>
  </div>
</header>
<div class="drawer" id="drawer">{drawer}<a class="btn" href="booking.html"><span>Забронировать<span class="arr"></span></span></a></div>
<main id="main">
{body}
</main>
<div class="mobile-cta"><span>Кладовая от 2 900 ₽ / мес</span><a class="btn" href="catalog.html">Выбрать</a></div>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        {art.mark(34, art.SAND)}
        <p>Индивидуальные кладовые рядом с домом. Больше места — без переезда, ремонта и расставания с вещами.</p>
      </div>
      <div>
        <h4>Кладовые</h4>
        <a href="catalog.html">Каталог</a><a href="selection.html">Подбор формата</a><a href="locations.html">Объекты</a><a href="pricing.html">Тарифы</a>
      </div>
      <div>
        <h4>Сервис</h4>
        <a href="how.html">Как это работает</a><a href="security.html">Безопасность</a><a href="benefits.html">Преимущества</a><a href="faq.html">Вопросы и ответы</a>
      </div>
      <div>
        <h4>Связь</h4>
        <a href="contacts.html">Контакты</a><a href="booking.html">Бронирование</a><a href="account.html">Личный кабинет</a><a href="privacy.html">Политика данных</a>
      </div>
    </div>
    <div class="foot-bottom">
      <span>© 2026 ПЛЮСМЕСТО · демонстрационная версия сайта</span>
      <span>Москва · телефон и адреса уточняются</span>
    </div>
  </div>
</footer>
<script src="assets/js/site.js" defer></script>
</body></html>"""
    return head


def write(path, content):
    with open(os.path.join(SITE, path), "w", encoding="utf-8") as f:
        f.write(content)


ORG_LD = json.dumps({
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "ПЛЮСМЕСТО",
    "url": SITE_URL,
    "description": "Сеть индивидуальных кладовых рядом с домом",
    "areaServed": "Россия",
}, ensure_ascii=False)


def main():
    pages = C.pages() + M.pages()
    for p in pages:
        body = p["body"]
        write(p["path"], shell(p["title"], p["desc"], p["path"], body, p.get("jsonld", ""), p.get("cls", "")))
        print("wrote", p["path"])
    # sitemap / robots / 404
    urls = "".join(f"<url><loc>{SITE_URL}/{p['path']}</loc><changefreq>monthly</changefreq></url>" for p in pages)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    # fonts
    src = os.path.join(SITE, "..", "brandbook2", "assets", "fonts")
    dst = os.path.join(SITE, "assets", "fonts")
    os.makedirs(dst, exist_ok=True)
    for a, b in [("Unb-400.ttf", "Unbounded-400.ttf"), ("Unb-600.ttf", "Unbounded-600.ttf"),
                 ("Golos-400.ttf", "GolosText-400.ttf"), ("Golos-600.ttf", "GolosText-600.ttf"),
                 ("Golos-700.ttf", "GolosText-700.ttf"), ("JBMon-400.ttf", "JetBrainsMono-400.ttf"),
                 ("JBMon-500.ttf", "JetBrainsMono-500.ttf")]:
        s = os.path.join(src, a)
        if os.path.exists(s):
            shutil.copyfile(s, os.path.join(dst, b))
    print("done", len(pages), "pages")


if __name__ == "__main__":
    main()
