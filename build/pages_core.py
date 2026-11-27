# -*- coding: utf-8 -*-
import json, os
import art

HERE = os.path.dirname(os.path.abspath(__file__))
UNITS = json.load(open(os.path.join(HERE, "..", "data", "units.json"), encoding="utf-8"))
DEMO = '<div class="demo-banner">Демонстрационные данные: цены, номера и названия объектов — заглушки до запуска</div>'


def rub(n):
    return f"{n:,}".replace(",", " ") + " ₽"


def media(kind, cls=""):
    if kind == "doors":
        svg = art.doors()
    elif kind == "corridor":
        svg = art.corridor()
    else:
        svg = art.plan()
    return f'<div class="media {cls}">{svg}<span class="media-label">схема · заменить на фото объекта</span></div>'


def home():
    formats = [
        ("S", "3,0 м²", "2 900", "Коробки, сезонные вещи, инструмент", "s"),
        ("M", "4,5 м²", "3 800", "Чемоданы, лыжи, коляска, велосипед", "m"),
        ("L", "6,0 м²", "4 700", "Мебель, техника, гардероб на сезон", "l"),
        ("XL", "9,0 м²", "6 900", "Оборудование, паллеты, запас товара", "xl"),
    ]
    fmt_cards = "".join(f"""
        <article class="format" data-reveal>
          <span class="go"><i></i></span>
          <div class="letter">{f[0]}</div>
          <div class="area">{f[1]}</div>
          <p class="fit">{f[3]}</p>
          <div class="price">от {f[2]} ₽<small>в месяц</small></div>
          <a href="catalog.html?format={f[4]}" aria-label="Формат {f[0]}, {f[1]}"></a>
        </article>""" for f in formats)

    scen = "".join(f"""
        <article data-reveal data-delay="{i}">
          <div class="num">0{i+1}</div>
          <h3>{t}</h3>
          <p>{p}</p>
          <div class="tag">{tag}</div>
        </article>""" for i, (t, p, tag) in enumerate([
        ("Лыжи, велосипед, самокат", "Занимают коридор восемь месяцев в году. Их жалко выбросить и неудобно тащить на балкон.", "спорт"),
        ("Чемоданы и коробки", "Антресоли забиты, а нужное лежит в глубине шкафа. Квартира работает складом.", "сезон"),
        ("Коляска и детские вещи", "Ребёнок вырос, но коляска, ванночка и коробки «на вырост» ещё понадобятся.", "семья"),
    ]))

    steps = "".join(f"""
        <div class="step" data-reveal>
          <div class="n">0{i+1}</div>
          <div><h3>{h}</h3><div class="note">{n}</div></div>
          <p>{p}</p>
        </div>""" for i, (h, n, p) in enumerate([
        ("Выбираете кладовую", "онлайн за 2 минуты", "Формат, объект и дата заезда. Свободные кладовые показываем сразу — без звонка менеджеру."),
        ("Смотрите на месте", "в любой день", "Приезжаете, открываете дверь, проверяете свет и вентиляцию. Если что-то не так — не подписываете."),
        ("Подписываете договор", "15 минут", "Паспорт и один договор. Тариф фиксируется на срок аренды, залог — по условиям объекта."),
        ("Заезжаете", "в тот же день", "Код доступа приходит на телефон. Тележка у входа, лифт, широкий коридор — довезти можно всё."),
    ]))

    locs = "".join(f"""
        <article class="loc" data-reveal data-delay="{i}">
          <div class="status"><i></i>демо-объект</div>
          <h3>Объект {o}</h3>
          <p>Адрес и район уточняются. Площадь, количество кладовых и часы работы появятся после открытия.</p>
          <div class="units">{n} кладовых · 24/7</div>
        </article>""" for i, (o, n) in enumerate([("A", "24"), ("B", "36"), ("C", "48")]))

    feats = "".join(f"""
        <div class="feat" data-reveal>
          {art.icon(ic, 30, art.SAND)}
          <h3>{t}</h3><p>{p}</p>
        </div>""" for ic, t, p in [
        ("shield", "Своя дверь и замок", "Закрытая кладовая, трёхточечный замок, электронный доступ и механический ключ."),
        ("clock", "Доступ 24/7", "Код или смартфон. Журнал входов, гостевой доступ на время."),
        ("camera", "Камеры в общих зонах", "Коридоры и вход — под наблюдением. Внутри кладовых камер нет."),
        ("temp", "Сухой воздух", "Пассивная вентиляция, влажность 45–65 %, температура +12…+25 °C."),
    ])

    faq = "".join(f"""
        <details class="acc__item">
          <summary class="acc__btn"><span class="idx">{i+1:02d}</span><span>{q}</span><span class="plus"></span></summary>
          <div class="acc__panel">{a}</div>
        </details>""" for i, (q, a) in enumerate([
        ("Чем кладовая отличается от склада?", "Кладовая — это отдельная закрытая комната рядом с домом, куда вы приходите сами и в любое время. Склад — это стеллаж в общем помещении, куда нужно сдавать вещи по записи."),
        ("Можно ли приехать и посмотреть?", "Да, в любой день. Показываем свободные кладовые, свет, вентиляцию и коридор — без записи и без менеджера."),
        ("Что нельзя хранить?", "Оружие, взрывчатые и горючие вещества, продукты, животных, живые растения, документы и ценности вне договора. Полный список — в правилах аренды."),
        ("Как получить доступ?", "После договора на телефон приходит PIN-код и ссылка на электронный ключ. Код работает круглосуточно, журнал входов доступен в личном кабинете."),
    ]))

    body = f"""
<section class="hero">
  <div class="wrap hero__grid">
    <div class="hero__copy">
      <div class="kicker" data-reveal>Индивидуальные кладовые рядом с домом</div>
      <h1 data-reveal data-delay="1">Больше места.<br><em>Ближе к дому.</em></h1>
      <p class="lead" data-reveal data-delay="2">Отдельная кладовая в пяти минутах от дома — для лыж, чемоданов, коляски и коробок, которые нужны, но не в квартире. Своя дверь, свет и доступ 24/7.</p>
      <div class="hero__actions" data-reveal data-delay="3">
        <a class="btn" href="catalog.html" data-cta="hero-catalog"><span>Выбрать кладовую<span class="arr"></span></span></a>
        <a class="btn btn--ghost" href="how.html"><span>Как это работает</span></a>
      </div>
      <div class="hero__meta">
        <div class="metric"><b>3–9 м²</b><span>площадь кладовой</span></div>
        <div class="metric"><b>24/7</b><span>доступ по коду</span></div>
        <div class="metric"><b>5 минут</b><span>от дома пешком</span></div>
      </div>
    </div>
    <div class="hero__art" data-reveal data-delay="2">
      <div class="sand"></div>
      <div class="frame ticks"><span class="tick"></span>{art.corridor()}</div>
      <div class="hero__badge"><b>900 × 2100</b><span>дверь как в квартиру</span></div>
    </div>
  </div>
</section>

<div class="strip" aria-hidden="true"><div class="track">
  <span>личная дверь</span><span>круглосуточно</span><span>сухой воздух</span><span>модуль 300 мм</span><span>камеры в общих зонах</span><span>свет 3000 K</span>
  <span>личная дверь</span><span>круглосуточно</span><span>сухой воздух</span><span>модуль 300 мм</span><span>камеры в общих зонах</span><span>свет 3000 K</span>
</div></div>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div><div class="kicker">Знакомая ситуация</div><h2>Квартира не резиновая</h2></div>
      <p class="lead">Вещи нужны, но не каждый день. Выбрасывать жалко, переезжать дорого, а антресоли уже заняты.</p>
    </div>
    <div class="scen">{scen}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="section-head">
      <div><div class="kicker">Форматы</div><h2>Четыре размера.<br>Один модуль</h2></div>
      <p class="lead">Кладовая собирается из модулей 300 мм: размер меняется, конструкция — нет. От минимума до мастерской.</p>
    </div>
    <div class="formats">{fmt_cards}</div>
    <p class="mono" style="margin-top:14px;color:var(--muted)">Цены — демонстрационные; для каждого объекта тариф уточняется</p>
  </div>
</section>

<section class="section section--navy">
  <div class="wrap">
    <div class="section-head">
      <div><div class="kicker">Пространство</div><h2>Не склад.<br>Комната</h2></div>
      <p class="lead">Коридор 1,8 метра, светлые стены, синие двери и тёплый свет. Сюда не стыдно привезти маму или коллегу.</p>
    </div>
    <div class="split">
      <div class="media ticks"><span class="tick"></span>{art.corridor()}<span class="media-label">схема · заменить на фото объекта</span></div>
      <div>
        <div class="steps" style="border-color:rgba(245,242,233,.24)">
          <div style="display:flex;justify-content:space-between;padding:16px 0;border-bottom:1px solid rgba(245,242,233,.16)"><span class="mono" style="color:var(--sand)">Ширина коридора</span><b style="font-family:Unbounded">1 800 мм</b></div>
          <div style="display:flex;justify-content:space-between;padding:16px 0;border-bottom:1px solid rgba(245,242,233,.16)"><span class="mono" style="color:var(--sand)">Дверь</span><b style="font-family:Unbounded">900 × 2100</b></div>
          <div style="display:flex;justify-content:space-between;padding:16px 0;border-bottom:1px solid rgba(245,242,233,.16)"><span class="mono" style="color:var(--sand)">Свет</span><b style="font-family:Unbounded">3000 K</b></div>
          <div style="display:flex;justify-content:space-between;padding:16px 0;border-bottom:1px solid rgba(245,242,233,.16)"><span class="mono" style="color:var(--sand)">Пол</span><b style="font-family:Unbounded">микроцемент</b></div>
          <div style="display:flex;justify-content:space-between;padding:16px 0"><span class="mono" style="color:var(--sand)">Влажность</span><b style="font-family:Unbounded">45–65 %</b></div>
        </div>
        <a class="btn btn--sand" style="margin-top:26px" href="security.html"><span>Подробнее о доступе<span class="arr"></span></span></a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div><div class="kicker">Как это работает</div><h2>Четыре шага<br>до свободной комнаты</h2></div>
      <p class="lead">Без звонков, осмотров по записи и бумажных очередей. Всё, что нужно, — на сайте и на месте.</p>
    </div>
    <div class="steps">{steps}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="section-head">
      <div><div class="kicker">Объекты</div><h2>Рядом с домом</h2></div>
      <p class="lead">Сеть растёт по районам. На карте — демонстрационные точки; реальные адреса появятся после открытия.</p>
    </div>
    <div class="loc-grid">{locs}</div>
    <div style="margin-top:26px"><a class="btn btn--ghost" href="locations.html"><span>Все объекты и карта<span class="arr"></span></span></a></div>
  </div>
</section>

<section class="section section--navy">
  <div class="wrap">
    <div class="section-head">
      <div><div class="kicker">Безопасность</div><h2>Спокойно<br>за вещи</h2></div>
      <p class="lead">Мы не обещаем абсолютной безопасности. Мы делаем доступ контролируемым, а пространство — предсказуемым.</p>
    </div>
    <div class="feats">{feats}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div><div class="kicker">Вопросы</div><h2>Коротко о главном</h2></div>
      <p class="lead">Полный список — в разделе «Вопросы и ответы».</p>
    </div>
    <div class="acc">{faq}</div>
  </div>
</section>

<section class="cta-band">
  <div class="wrap">
    <div>
      <h2>Освободите квартиру. Не расставайтесь с вещами.</h2>
      <p class="lead" style="margin-top:18px">Посмотрите свободные кладовые рядом с домом — и решите на месте, без давления и звонков.</p>
    </div>
    <div class="act">
      <a class="btn" href="catalog.html" data-cta="band-catalog"><span>Смотреть каталог<span class="arr"></span></span></a>
      <a class="btn btn--ghost" href="booking.html"><span>Оставить заявку</span></a>
    </div>
  </div>
</section>"""

    return dict(path="index.html", title="ПЛЮСМЕСТО — индивидуальные кладовые рядом с домом",
                desc="Отдельная кладовая 3–9 м² в пяти минутах от дома: своя дверь, свет, сухой воздух и доступ 24/7. Больше места без переезда.",
                body=body, jsonld=json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": "ПЛЮСМЕСТО", "url": "https://plusmesto.example"}, ensure_ascii=False))


def ucard(u, delay=0):
    art_kind = u["art"]
    status = "Свободна" if u["status"] == "available" else "Забронирована"
    cls = "" if u["status"] == "available" else " is-busy"
    return f"""
    <article class="ucard" data-area="{u['area']}" data-price="{u['price']}" data-object="{u['object']}"
             data-status="{u['status']}" data-format="{u['format'].lower()}" data-reveal data-delay="{delay}">
      <div class="ucard__media">
        {art.doors((u['id'], str(int(u['id'])+1), str(int(u['id'])+2))) if art_kind == 'doors' else (art.corridor() if art_kind == 'corridor' else art.plan(str(u['area']).replace('.', ',')))}
        <div class="ucard__status{cls}"><i></i>{status}</div>
      </div>
      <div class="ucard__body">
        <div class="ucard__top"><h3>{u['title']}</h3><div class="area">{str(u['area']).replace('.', ',')} м²</div></div>
        <div class="id">Кладовая {u['id']} · {u['objectName']} · {u['floor']} этаж</div>
        <div class="meta">{u['dims']} м · {' · '.join(u['fits'][:2])}</div>
        <div class="ucard__foot">
          <div class="price">{rub(u['price'])}<small>в месяц</small></div>
          <span class="go"><i></i></span>
        </div>
        <a class="stretch" href="unit-{u['id']}.html" aria-label="Кладовая {u['id']}, {u['area']} м²"></a>
      </div>
    </article>"""


def catalog():
    cards = "".join(ucard(u, i % 3) for i, u in enumerate(UNITS))
    body = f"""
<section class="cat-head">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Кладовые</span></div>
    <h1>Свободные кладовые</h1>
    <p class="lead">Выберите формат, объект и цену. Все карточки ведут на страницу кладовой с размерами, светом и условиями.</p>
  </div>
</section>
{DEMO}
<div class="cat-bar"><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap">
  <span class="count" id="count">12 кладовых</span>
  <div class="right">
    <select class="select" id="object" aria-label="Объект">
      <option value="all">Все объекты</option><option value="a">Объект A</option><option value="b">Объект B</option><option value="c">Объект C</option>
    </select>
    <select class="select" id="sort" aria-label="Сортировка">
      <option value="area-desc">Сначала большие</option><option value="area-asc">Сначала маленькие</option>
      <option value="price-asc">Сначала дешёвые</option><option value="price-desc">Сначала дорогие</option>
    </select>
  </div>
</div></div>
<section class="wrap">
  <div class="cat-layout" id="catalog">
    <aside class="filters" aria-label="Фильтры">
      <div class="fgroup" data-filter="area">
        <button class="fh" aria-expanded="true">Площадь <span class="plus"></span></button>
        <div class="fgroup__body">
          <button class="chip is-on" data-value="all" aria-pressed="true">Все</button>
          <button class="chip" data-value="s" aria-pressed="false">S · до 3 м²</button>
          <button class="chip" data-value="m" aria-pressed="false">M · 3–5 м²</button>
          <button class="chip" data-value="l" aria-pressed="false">L · 5–6,5 м²</button>
          <button class="chip" data-value="xl" aria-pressed="false">XL · от 6,5 м²</button>
        </div>
      </div>
      <div class="fgroup" data-filter="format">
        <button class="fh" aria-expanded="true">Формат <span class="plus"></span></button>
        <div class="fgroup__body">
          <button class="chip is-on" data-value="all" aria-pressed="true">Любой</button>
          <button class="chip" data-value="s" aria-pressed="false">Мини</button>
          <button class="chip" data-value="m" aria-pressed="false">Стандарт</button>
          <button class="chip" data-value="l" aria-pressed="false">Семейная</button>
          <button class="chip" data-value="xl" aria-pressed="false">Мастерская</button>
        </div>
      </div>
      <div class="fgroup">
        <button class="fh" aria-expanded="true">Цена, ₽ в месяц <span class="plus"></span></button>
        <div class="fgroup__body">
          <input type="range" id="price" min="2900" max="12000" step="100" value="12000" aria-label="Максимальная цена">
          <div class="range-row"><span>2 900</span><span style="margin-left:auto" id="priceOut">12 000 ₽</span></div>
        </div>
      </div>
      <button class="reset" id="reset">Сбросить фильтры</button>
      <p class="mono" style="margin-top:22px;color:var(--muted);line-height:1.7">Площади и цены — демонстрационные. Реальные значения подтягиваются из системы бронирования.</p>
    </aside>
    <div>
      <div class="unit-grid" id="grid">{cards}</div>
      <div class="empty" id="empty" hidden>
        <h3>Под эти условия ничего нет</h3>
        <p>Попробуйте изменить площадь или цену — или оставьте заявку, и мы подберём вариант вручную.</p>
        <div style="margin-top:18px"><a class="btn btn--ghost btn--sm" href="booking.html"><span>Оставить заявку</span></a></div>
      </div>
    </div>
  </div>
</section>"""
    return dict(path="catalog.html", title="Каталог кладовых — ПЛЮСМЕСТО",
                desc="Свободные кладовые 3–9 м²: фильтры по площади, цене и объекту, статус доступности и переход к бронированию.",
                body=body)


def unit_page(u):
    area_txt = str(u['area']).replace('.', ',')
    art_main = art.plan(area_txt) if u["art"] == "plan" else (art.doors((u['id'], str(int(u['id'])+1), str(int(u['id'])+2))) if u["art"] == "doors" else art.corridor())
    other = [art.doors((u['id'], str(int(u['id'])+1), str(int(u['id'])+2))), art.corridor(), art.plan(area_txt)]
    thumbs = "".join(f'<div class="{"is-on" if i == 0 else ""}" data-svg="{s.replace(chr(34), "&quot;")}">{s}</div>' for i, s in enumerate(other))
    fits = "".join(f"<span>{x}</span>" for x in u["fits"])
    body = f"""
<section class="unit-hero">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Главная</a><span>/</span><a href="catalog.html">Кладовые</a><span>/</span><span>{u['id']}</span></div>
  </div>
</section>
<div class="wrap">
  <div class="unit-layout">
    <div>
      <div class="unit-gallery">
        <div class="main" id="main-shot">{art_main}</div>
        <div class="thumbs">{thumbs}</div>
      </div>
      <h1 style="font-size:clamp(30px,4.6vw,52px);color:var(--navy);margin:34px 0 10px">{u['title']} · {str(u['area']).replace('.', ',')} м²</h1>
      <p class="lead" style="max-width:60ch">Кладовая {u['id']} на {u['floor']} этаже объекта {u['objectName']}. Отдельная дверь, свет, вентиляция и место под стеллаж.</p>
      <div class="grid-2" style="margin-top:38px">
        <div>
          <h2 class="section-sub">Что внутри</h2>
          <div class="spec"><span>Площадь</span><b>{str(u['area']).replace('.', ',')} м²</b></div>
          <div class="spec"><span>Габарит</span><b>{u['dims']} м</b></div>
          <div class="spec"><span>Высота</span><b>2,7 м</b></div>
          <div class="spec"><span>Пол</span><b>микроцемент / ПВХ 34·43</b></div>
          <div class="spec"><span>Свет</span><b>100 lux, 4000 K</b></div>
          <div class="spec"><span>Вентиляция</span><b>пассивная, 45–65 %</b></div>
          <div class="spec"><span>Доступ</span><b>24/7, код и смартфон</b></div>
        </div>
        <div>
          <h2 class="section-sub">Что поместится</h2>
          <div class="fits">{fits}</div>
          <p class="prose" style="margin-top:18px">Точный набор зависит от упаковки. На месте можно примерить: коридор 1,8 м, дверь 900 мм, тележка у входа.</p>
          <div class="note-box" style="margin-top:22px"><p><b>Демо-данные.</b> Характеристики и цена — заглушки. Перед запуском их нужно заменить значениями из системы бронирования.</p></div>
        </div>
      </div>
    </div>
    <aside class="unit-panel">
      <div class="unit-panel__head">
        <div class="price">{rub(u['price'])}<small>в месяц</small></div>
        <span class="ucard__status{'' if u['status'] == 'available' else ' is-busy'}"><i></i>{'Свободна' if u['status'] == 'available' else 'Забронирована'}</span>
      </div>
      <div class="unit-panel__body">
        <div class="spec"><span>Объект</span><b>{u['objectName']}</b></div>
        <div class="spec"><span>Этаж</span><b>{u['floor']}</b></div>
        <div class="spec"><span>Заезд</span><b>в день договора</b></div>
        <a class="btn" href="booking.html?unit={u['id']}" data-cta="unit-book"><span>Забронировать<span class="arr"></span></span></a>
        <a class="btn btn--ghost" href="locations.html"><span>Посмотреть объект</span></a>
        <p class="mono" style="color:var(--muted);margin-top:6px">Бронь держим 30 минут. Оплата — после осмотра.</p>
      </div>
    </aside>
  </div>
</div>"""
    return dict(path=f"unit-{u['id']}.html", title=f"Кладовая {u['id']} · {str(u['area']).replace('.', ',')} м² — ПЛЮСМЕСТО",
                desc=f"Кладовая {u['id']} площадью {str(u['area']).replace('.', ',')} м² на {u['floor']} этаже: размеры, свет, вентиляция, цена и бронирование.",
                body=body)


def selection():
    rows = [("bike", "Велосипед", 0.9), ("ski", "Лыжи и сноуборд", 0.5), ("suit", "Чемоданы", 0.5),
            ("box", "Коробки (5–10 шт.)", 0.8), ("kids", "Коляска, детские вещи", 1.2),
            ("tools", "Инструмент и мастерская", 1.4), ("furn", "Мебель на время ремонта", 2.6),
            ("season", "Сезонная одежда", 0.4)]
    items = "".join(f"""
      <label class="thing"><input type="checkbox" id="{k}" data-m3="{v}"><span class="box"></span>
        <span class="t">{t}</span><span class="m">≈ {str(v).replace('.', ',')} м³</span></label>""" for k, t, v in rows)
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Подбор</span></div>
  <h1>Подберите формат<br>за минуту</h1>
  <p class="lead">Отметьте, что хотите хранить. Мы посчитаем объём и покажем подходящую кладовую — без звонка и замера.</p>
</div></section>
<section class="wrap">
  <div class="selector" id="selector">
    <div>
      <div class="kicker" style="margin-bottom:8px">Что храните</div>
      {items}
      <p class="mono" style="margin-top:18px;color:var(--muted)">Расчёт по средним объёмам. Точный размер лучше проверить на месте.</p>
    </div>
    <aside class="result">
      <div class="mono" style="color:var(--navy);opacity:.6">Рекомендация</div>
      <div class="letter" id="rec-letter">—</div>
      <h3 id="rec-title">Выберите вещи</h3>
      <p id="rec-desc">Отметьте, что хотите хранить, — покажем подходящий формат.</p>
      <div class="meter"><i></i></div>
      <div class="mono" id="rec-area" style="color:var(--muted);margin-bottom:16px"></div>
      <a class="btn" id="rec-link" href="catalog.html"><span>Открыть каталог<span class="arr"></span></span></a>
    </aside>
  </div>
</section>"""
    return dict(path="selection.html", title="Подбор кладовой по вещам — ПЛЮСМЕСТО",
                desc="Отметьте вещи, которые нужно хранить, и получите рекомендуемый формат кладовой: S, M, L или XL.",
                body=body)


def pages():
    out = [home(), catalog(), selection()] + [unit_page(u) for u in UNITS]
    return out
