# -*- coding: utf-8 -*-
import json
import art

SITE = "https://plusmesto.example"
DEMO = '<div class="demo-banner">Демонстрационные данные: цены, адреса и наличие — заглушки до запуска</div>'


def rub(n):
    return f"{n:,}".replace(",", " ") + " ₽"


def locations():
    cards = ""
    for o, units, area in [("A", 24, "≈ 420 м²"), ("B", 36, "≈ 640 м²"), ("C", 48, "≈ 880 м²")]:
        cards += f"""
        <article class="loc" data-reveal>
          <div class="status"><i></i>демо-объект · адрес уточняется</div>
          <h3>Объект {o}</h3>
          <p>Кладовые S–XL, два уровня, зона погрузки и тележки. Точный адрес, часы и число мест появятся после открытия.</p>
          <div class="units">{units} кладовых · {area} · 24/7</div>
        </article>"""
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Объекты</span></div>
  <h1>Объекты<br>рядом с домом</h1>
  <p class="lead">Мы открываем кладовые в жилых районах, а не на промышленных окраинах. Пять минут пешком — принципиальное требование к локации.</p>
</div></section>
{DEMO}
<section class="wrap" style="padding-bottom:70px">
  <div class="media ticks" style="aspect-ratio:16/9;margin-bottom:40px"><span class="tick"></span>{art.map_svg()}<span class="media-label">схема · заменить на карту с реальными адресами</span></div>
  <div class="loc-grid">{cards}</div>
  <div class="note-box" style="margin-top:32px"><p><b>Что нужно для запуска:</b> точные адреса, координаты, фото фасадов и входных групп, количество кладовых по форматам, часы работы и статус готовности. До этого карта остаётся схемой.</p></div>
</section>"""
    return dict(path="locations.html", title="Объекты и расположение — ПЛЮСМЕСТО",
                desc="Кладовые в жилых районах: схема размещения, состав объектов и статус открытия. Адреса уточняются.",
                body=body)


def pricing():
    rows = [("S · Мини", "3,0 м²", "2 900", "2 700", "2 500"), ("M · Стандарт", "4,5 м²", "3 800", "3 600", "3 400"),
            ("L · Семейная", "6,0 м²", "4 700", "4 400", "4 100"), ("XL · Мастерская", "9,0 м²", "6 900", "6 500", "6 100")]
    tr = "".join(f"""<div class="prow"><div class="nm">{n}</div><div class="val">{a}</div>
      <div class="val"><b>{p1}</b> ₽</div><div class="val"><b>{p3}</b> ₽</div><div class="val"><b>{p6}</b> ₽</div></div>""" for n, a, p1, p3, p6 in rows)
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Тарифы</span></div>
  <h1>Понятная<br>аренда</h1>
  <p class="lead">Одна сумма в месяц. Без платы за вход, без навязанных услуг и без «динамических» тарифов, которые меняются задним числом.</p>
</div></section>
{DEMO}
<section class="wrap" style="padding-bottom:60px">
  <div class="price-table">
    <div class="prow head"><div>Формат</div><div>Площадь</div><div>1 месяц</div><div>3 месяца</div><div>6 месяцев</div></div>
    {tr}
  </div>
  <p class="mono" style="margin-top:16px;color:var(--muted)">Цены — демонстрационные. Итоговый тариф зависит от объекта и фиксируется в договоре.</p>
  <div class="grid-3" style="margin-top:56px">
    <div class="card"><h3>Что входит</h3><p>Кладовая, свет, вентиляция, доступ 24/7, тележки, уборка общих зон, техподдержка.</p></div>
    <div class="card"><h3>Что не входит</h3><p>Залог (по условиям объекта), страховка вещей (по желанию), замок сверх стандарта, услуги грузчиков.</p></div>
    <div class="card"><h3>Как платить</h3><p>Картой онлайн в личном кабинете. Первый месяц — при подписании, далее — до 5-го числа.</p></div>
  </div>
  <div class="note-box" style="margin-top:32px"><p><b>Депозит и возврат.</b> Порядок залога, сроки возврата и удержания описываются в договоре. До утверждения юридической формы этот блок остаётся заглушкой.</p></div>
</section>
<section class="cta-band"><div class="wrap">
  <div><h2>Не уверены в формате?</h2><p class="lead" style="margin-top:16px">Подберём по вещам за минуту — или покажем свободные кладовые сразу.</p></div>
  <div class="act"><a class="btn" href="selection.html"><span>Подобрать формат<span class="arr"></span></span></a><a class="btn btn--ghost" href="catalog.html"><span>Каталог</span></a></div>
</div></section>"""
    return dict(path="pricing.html", title="Тарифы и условия аренды — ПЛЮСМЕСТО",
                desc="Стоимость кладовых 3–9 м², что входит в аренду, порядок оплаты и залога. Цены демонстрационные.",
                body=body)


def how():
    steps = [("Выбираете кладовую", "Формат, объект и дата заезда — на сайте. Свободные кладовые видны сразу.", "2 минуты"),
             ("Бронируете", "Бронь держим 30 минут. Ничего не платите до осмотра.", "30 минут"),
             ("Смотрите на месте", "Открываете дверь, проверяете свет, вентиляцию и размеры. Решаете спокойно.", "в любой день"),
             ("Подписываете договор", "Паспорт и договор. Тариф фиксируется на весь срок аренды.", "15 минут"),
             ("Заезжаете", "Код доступа приходит на телефон. Тележка, лифт и широкий коридор — можно везти всё сразу.", "в тот день")]
    rows = "".join(f"""<div class="step"><div class="n">0{i+1}</div><div><h3>{h}</h3><div class="note">{n}</div></div><p>{p}</p></div>"""
                   for i, (h, p, n) in enumerate(steps))
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Как это работает</span></div>
  <h1>От заявки<br>до заезда</h1>
  <p class="lead">Пять шагов, из которых только один требует вашего присутствия. Всё остальное — на сайте.</p>
</div></section>
<section class="wrap" style="padding-bottom:70px">
  <div class="steps">{rows}</div>
  <div class="grid-2" style="margin-top:56px">
    <div>
      <h2 class="section-sub">Что взять с собой</h2>
      <div class="spec"><span>Документ</span><b>паспорт</b></div>
      <div class="spec"><span>Оплата</span><b>карта или счёт</b></div>
      <div class="spec"><span>Для ИП</span><b>реквизиты</b></div>
      <div class="spec"><span>Вещи</span><b>можно привезти сразу</b></div>
    </div>
    <div>
      <h2 class="section-sub">Что происходит после</h2>
      <div class="spec"><span>Доступ</span><b>код и смартфон</b></div>
      <div class="spec"><span>Продление</span><b>автоматически, отмена в ЛК</b></div>
      <div class="spec"><span>Поддержка</span><b>15 минут в рабочее время</b></div>
      <div class="spec"><span>Выезд</span><b>за 3 дня, возврат залога</b></div>
    </div>
  </div>
  <div class="note-box" style="margin-top:32px"><p><b>Честно:</b> часть шагов зависит от площадки — где-то договор подписывается на месте, где-то онлайн. До запуска объекта сценарий фиксируется в регламенте.</p></div>
</section>
<section class="cta-band"><div class="wrap">
  <div><h2>Посмотрите свободные кладовые</h2><p class="lead" style="margin-top:16px">Каталог показывает формат, площадь, цену и статус. Дальше — бронь и осмотр.</p></div>
  <div class="act"><a class="btn" href="catalog.html"><span>В каталог<span class="arr"></span></span></a></div>
</div></section>"""
    return dict(path="how.html", title="Как это работает — ПЛЮСМЕСТО",
                desc="Пять шагов от выбора кладовой до заезда: бронь, осмотр, договор, доступ и переезд вещей.",
                body=body)


def benefits():
    cards = [("Своя дверь", "Кладовая закрывается на трёхточечный замок. Это не стеллаж в общем помещении."),
             ("Рядом", "Пять минут пешком, а не час на машине до промышленной зоны."),
             ("Круглосуточно", "Доступ 24/7 по коду: можно заехать вечером или в воскресенье."),
             ("Сухо и чисто", "Вентиляция, влажность 45–65 %, уборка общих зон."),
             ("Без переезда", "Не нужно менять квартиру, чтобы получить ещё одну комнату."),
             ("Прозрачно", "Фиксированный тариф, договор, понятные правила возврата залога.")]
    grid = "".join(f'<div class="card" data-reveal><h3>{h}</h3><p>{p}</p></div>' for h, p in cards)
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Преимущества</span></div>
  <h1>Почему<br>кладовые</h1>
  <p class="lead">Четыре альтернативы — антресоли, балкон, гараж и склад — решают проблему частично. Кладовая решает её целиком и не требует менять жизнь.</p>
</div></section>
<section class="wrap" style="padding-bottom:70px">
  <div class="grid-2">{grid}</div>
  <h2 class="section-sub" style="margin-top:64px">Сравнение</h2>
  <div class="price-table">
    <div class="prow head"><div>Критерий</div><div>Антресоли</div><div>Гараж</div><div>Склад</div><div>ПЛЮСМЕСТО</div></div>
    <div class="prow"><div class="nm">Доступ</div><div class="val">домашний</div><div class="val">выезд</div><div class="val">по записи</div><div class="val"><b>24/7</b></div></div>
    <div class="prow"><div class="nm">Объём</div><div class="val">до 1 м³</div><div class="val">машина</div><div class="val">паллета</div><div class="val"><b>3–9 м²</b></div></div>
    <div class="prow"><div class="nm">Климат</div><div class="val">сухо, но тесно</div><div class="val">холодно</div><div class="val">зависит</div><div class="val"><b>45–65 %</b></div></div>
    <div class="prow"><div class="nm">Личные вещи</div><div class="val">в квартире</div><div class="val">рядом с авто</div><div class="val">в общем зале</div><div class="val"><b>за своей дверью</b></div></div>
  </div>
</section>"""
    return dict(path="benefits.html", title="Преимущества кладовых — ПЛЮСМЕСТО",
                desc="Чем кладовая отличается от антресолей, балкона, гаража и склада: доступ, объём, климат и личная дверь.",
                body=body)


def security():
    feats = [("shield", "Закрытая дверь", "Сталь 1,5 мм, трёхточечный замок, скрытые петли."),
             ("key", "Электронный доступ", "PIN-код, смартфон, офлайн-код на случай проблем с сетью."),
             ("camera", "Камеры в общих зонах", "Вход, коридоры, погрузка. Внутри кладовых камер нет."),
             ("clock", "Журнал входов", "История открытий двери и входов в объект — в личном кабинете."),
             ("light", "Свет и маршрут", "Коридор 1,8 м, освещение 150 lux, аварийные указатели."),
             ("temp", "Климат", "Вентиляция, влажность 45–65 %, температура +12…+25 °C.")]
    grid = "".join(f'<div class="feat" data-reveal>{art.icon(i, 30, art.SAND)}<h3>{h}</h3><p>{p}</p></div>' for i, h, p in feats)
    body = f"""
<section class="section section--navy" style="padding-top:calc(var(--head-h) + 60px)">
  <div class="wrap">
    <div class="section-head">
      <div><div class="kicker">Безопасность и доступ</div><h2>Контроль<br>без обещаний чуда</h2></div>
      <p class="lead">Абсолютной безопасности не существует. Мы отвечаем за то, что можем проверить: доступ, журнал, свет, климат и состояние помещения.</p>
    </div>
    <div class="feats">{grid}</div>
  </div>
</section>
<section class="wrap" style="padding:70px 0">
  <div class="grid-2">
    <div>
      <h2 class="section-sub">Как устроен доступ</h2>
      <div class="spec"><span>Вход в объект</span><b>PIN или смартфон</b></div>
      <div class="spec"><span>Дверь кладовой</span><b>электронный цилиндр</b></div>
      <div class="spec"><span>Резерв</span><b>механический ключ</b></div>
      <div class="spec"><span>Гостевой доступ</span><b>на 2 часа</b></div>
      <div class="spec"><span>Журнал</span><b>12 месяцев</b></div>
    </div>
    <div>
      <h2 class="section-sub">Чего мы не обещаем</h2>
      <p class="prose">Мы не гарантируем сохранность при форс-мажоре и не страхуем вещи автоматически. Страхование — отдельный договор; его условия нужно согласовать с юристом и страховщиком до запуска.</p>
      <div class="note-box" style="margin-top:20px"><p><b>До запуска:</b> политика видеонаблюдения, сроки хранения записей, порядок доступа правоохранительных органов и текст согласия на обработку данных требуют юридической проверки.</p></div>
    </div>
  </div>
</section>"""
    return dict(path="security.html", title="Безопасность и доступ — ПЛЮСМЕСТО",
                desc="Контроль доступа, камеры в общих зонах, журнал входов, климат и границы обещаний бренда.",
                body=body, cls="page-dark")


FAQ = [("Чем кладовая отличается от склада?", "Кладовая — отдельная закрытая комната, куда вы приходите сами и в любое время. Склад — стеллаж в общем помещении с выдачей по записи."),
       ("Можно ли посмотреть кладовую перед арендой?", "Да, в любой день. Показываем свободные кладовые, коридор, свет и вентиляцию — без записи."),
       ("Какие вещи нельзя хранить?", "Оружие, взрывчатые и горючие вещества, продукты, животных, растения, документы и ценности вне договора. Полный перечень — в правилах."),
       ("Как я попаду внутрь?", "После договора на телефон приходит PIN и ссылка на электронный ключ. Код работает круглосуточно."),
       ("Что будет, если потеряю телефон?", "Позвоните в поддержку: временный код выдадим за 5–10 минут после проверки личности. Механический ключ — в офисе объекта."),
       ("Можно ли хранить мебель?", "Да, в форматах L и XL. Учитывайте высоту 2,7 м и проход 700 мм — на месте можно примерить."),
       ("Есть ли отопление?", "Кладовая не отапливается как квартира: температура +12…+25 °C поддерживается пассивно. Для чувствительных вещей это нужно учитывать."),
       ("Как продлить аренду?", "Автоматически, если не отключили продление в личном кабинете. Тариф фиксируется на срок договора."),
       ("Как выехать?", "Предупредите за 3 дня в личном кабинете, освободите кладовую и сдайте её по акту. Залог возвращается в срок по договору."),
       ("Можно ли получить доступ для другого человека?", "Да, гостевой код на 2 часа — в личном кабинете. Постоянный доступ оформляется допсоглашением.")]


def faq():
    acc = "".join(f"""<details class="acc__item"><summary class="acc__btn"><span class="idx">{i+1:02d}</span><span>{q}</span><span class="plus"></span></summary><div class="acc__panel">{a}</div></details>"""
                  for i, (q, a) in enumerate(FAQ))
    ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
                     "mainEntity": [{"@type": "Question", "name": q,
                                     "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, ensure_ascii=False)
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Вопросы</span></div>
  <h1>Вопросы<br>и ответы</h1>
  <p class="lead">Десять вопросов, которые задают чаще всего. Если ответа нет — напишите, ответим в рабочее время.</p>
</div></section>
<section class="wrap" style="padding-bottom:70px"><div class="acc">{acc}</div>
  <div style="margin-top:36px"><a class="btn btn--ghost" href="contacts.html"><span>Задать свой вопрос<span class="arr"></span></span></a></div>
</section>"""
    return dict(path="faq.html", title="Вопросы и ответы — ПЛЮСМЕСТО",
                desc="Ответы о кладовых: доступ, хранение, продление, выезд, безопасность и ограничения.", body=body, jsonld=ld)


def contacts():
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Контакты</span></div>
  <h1>Связаться</h1>
  <p class="lead">Телефон, почта и адреса объектов появятся после запуска. Сейчас это демонстрационная форма — она сохраняет заявку локально.</p>
</div></section>
<section class="wrap" style="padding-bottom:70px">
  <div class="grid-2">
    <div>
      <h2 class="section-sub">Реквизиты для связи</h2>
      <div class="spec"><span>Телефон</span><b>+7 900 000-00-00</b></div>
      <div class="spec"><span>Почта</span><b>hello@plusmesto.ru</b></div>
      <div class="spec"><span>Поддержка</span><b>ежедневно 9:00–21:00</b></div>
      <div class="spec"><span>Юрлицо</span><b>уточняется</b></div>
      <p class="mono" style="margin-top:18px;color:var(--muted)">Данные — заглушки. Реальные контакты нужно добавить перед запуском.</p>
    </div>
    <div>
      <h2 class="section-sub">Написать</h2>
      <form id="contact-form" novalidate>
        <div class="field"><label for="c-name">Имя</label><input id="c-name" name="name" required placeholder="Как к вам обращаться"><div class="err">Укажите имя</div></div>
        <div class="field"><label for="c-phone">Телефон</label><input id="c-phone" name="phone" type="tel" required placeholder="+7 ___ ___-__-__"><div class="err">Проверьте номер</div></div>
        <div class="field"><label for="c-msg">Вопрос</label><textarea id="c-msg" name="message" placeholder="Что хотите узнать?"></textarea></div>
        <button class="btn" type="submit"><span>Отправить<span class="arr"></span></span></button>
        <p class="mono" id="c-ok" style="display:none;margin-top:14px;color:var(--navy)">Заявка сохранена локально. Для реальной отправки подключите CRM.</p>
      </form>
    </div>
  </div>
</section>"""
    return dict(path="contacts.html", title="Контакты — ПЛЮСМЕСТО",
                desc="Телефон, почта и форма связи. Контакты и адреса объектов уточняются.", body=body)


def booking():
    opts = "".join(f'<option value="{v}">{t}</option>' for v, t in [("s", "S · Мини · 3,0 м²"), ("m", "M · Стандарт · 4,5 м²"), ("l", "L · Семейная · 6,0 м²"), ("xl", "XL · Мастерская · 9,0 м²")])
    objs = "".join(f'<option value="{v}">{t}</option>' for v, t in [("demo-a", "Демо-объект A"), ("demo-b", "Демо-объект B"), ("demo-c", "Демо-объект C")])
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Бронирование</span></div>
  <h1>Забронировать<br>кладовую</h1>
  <p class="lead">Три шага: формат и объект, контакты, подтверждение. Бронь держим 30 минут, оплата — после осмотра.</p>
</div></section>
<section class="wrap">
  <div class="form-shell" id="booking">
    <div class="form-card">
      <div class="fbar"><i class="is-on"></i><i></i><i></i><i></i></div>
      <div class="fstep is-on">
        <h2 class="section-sub" style="font-size:24px">Что бронируем</h2>
        <div class="field"><label for="f-format">Формат</label><select id="f-format">{opts}</select></div>
        <div class="field"><label for="f-object">Объект</label><select id="f-object">{objs}</select></div>
        <div class="field"><label for="f-date">Дата заезда</label><input id="f-date" type="date"></div>
        <button class="btn" data-next type="button"><span>Дальше<span class="arr"></span></span></button>
      </div>
      <div class="fstep">
        <h2 class="section-sub" style="font-size:24px">Контакты</h2>
        <div class="field"><label for="f-name">Имя</label><input id="f-name" required placeholder="Иван"><div class="err">Укажите имя</div></div>
        <div class="field"><label for="f-phone">Телефон</label><input id="f-phone" type="tel" required placeholder="+7 900 000-00-00"><div class="err">Проверьте номер</div></div>
        <div class="field"><label for="f-email">Почта</label><input id="f-email" type="email" placeholder="you@mail.ru"><div class="err">Проверьте адрес</div></div>
        <div class="field"><label for="f-comment">Комментарий</label><textarea id="f-comment" placeholder="Что хотите хранить? Нужен ли заезд в выходной?"></textarea></div>
        <div style="display:flex;gap:10px"><button class="btn btn--ghost" data-prev type="button"><span>Назад</span></button><button class="btn" data-next type="button"><span>Дальше<span class="arr"></span></span></button></div>
      </div>
      <div class="fstep">
        <h2 class="section-sub" style="font-size:24px">Проверьте заявку</h2>
        <p class="prose">Мы свяжемся в рабочее время, подтвердим кладовую и пришлём договор. Бронь держим 30 минут.</p>
        <div style="display:flex;gap:10px;margin-top:20px"><button class="btn btn--ghost" data-prev type="button"><span>Назад</span></button><button class="btn" id="send" type="button"><span>Отправить заявку<span class="arr"></span></span></button></div>
      </div>
      <div class="fstep">
        <h2 class="section-sub" style="font-size:24px">Заявка сохранена</h2>
        <p class="prose">Это демонстрационная форма: данные остались в браузере и никуда не отправлены. Для реальной работы подключите CRM и систему бронирования — точки подключения описаны в README.</p>
        <div style="margin-top:22px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="catalog.html"><span>Вернуться в каталог</span></a><a class="btn btn--ghost" href="account.html"><span>Личный кабинет</span></a></div>
      </div>
    </div>
    <aside class="summary">
      <h3>Ваша заявка</h3>
      <div class="line"><span>Формат</span><b id="s-format">M · 4,5 м²</b></div>
      <div class="line"><span>Объект</span><b id="s-object">Демо-объект A</b></div>
      <div class="line"><span>Имя</span><b id="s-name">—</b></div>
      <div class="line"><span>Телефон</span><b id="s-phone">—</b></div>
      <div class="total"><span>В месяц</span><span id="s-price">3 900 ₽ / мес</span></div>
      <p class="mono" style="margin-top:16px;color:var(--muted);line-height:1.7">Оплата после осмотра. Бронь 30 минут. Демо-данные.</p>
    </aside>
  </div>
</section>"""
    return dict(path="booking.html", title="Забронировать кладовую — ПЛЮСМЕСТО",
                desc="Заявка на кладовую в три шага: формат, объект и контакты. Бронь на 30 минут, оплата после осмотра.", body=body)


def account():
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Личный кабинет</span></div>
  <h1>Личный кабинет</h1>
  <p class="lead">Доступ, договор, платежи и поддержка — в одном месте. Ниже — демонстрация интерфейса с тестовыми данными.</p>
</div></section>
{DEMO}
<section class="wrap">
  <div class="dash" id="dash">
    <nav class="dash-nav" role="tablist" aria-label="Разделы кабинета">
      <button class="is-on" data-pane="p-access" role="tab" aria-selected="true">Доступ</button>
      <button data-pane="p-contract" role="tab" aria-selected="false">Договор</button>
      <button data-pane="p-pay" role="tab" aria-selected="false">Платежи</button>
      <button data-pane="p-support" role="tab" aria-selected="false">Поддержка</button>
    </nav>
    <div class="dash-body">
      <div class="dash-pane is-on" id="p-access" role="tabpanel">
        <div class="mono" style="color:var(--muted)">Кладовая 214 · Объект B · 4,5 м²</div>
        <div class="code">4 8 2 7</div>
        <p class="prose">Код действует круглосуточно. Если потеряли телефон — запросите временный код, он придёт по SMS.</p>
        <div class="spec"><span>Журнал входов</span><b>сегодня, 18:42</b></div>
        <div class="spec"><span>Гостевой доступ</span><b>до 20:00</b></div>
        <div style="display:flex;gap:10px;margin-top:20px;flex-wrap:wrap"><button class="btn btn--sm"><span>Открыть дверь</span></button><button class="btn btn--ghost btn--sm"><span>Гостевой код</span></button></div>
      </div>
      <div class="dash-pane" id="p-contract" role="tabpanel">
        <div class="mono" style="color:var(--muted)">Договор № 000-2026</div>
        <h3 style="font-size:22px;color:var(--navy);margin:10px 0">Аренда кладовой 214</h3>
        <div class="spec"><span>Срок</span><b>11 месяцев</b></div>
        <div class="spec"><span>Тариф</span><b>3 900 ₽ / мес</b></div>
        <div class="spec"><span>Залог</span><b>3 900 ₽</b></div>
        <div class="spec"><span>Статус</span><b>действует</b></div>
        <div style="display:flex;gap:10px;margin-top:20px"><button class="btn btn--sm"><span>Скачать PDF</span></button><button class="btn btn--ghost btn--sm"><span>Изменить данные</span></button></div>
      </div>
      <div class="dash-pane" id="p-pay" role="tabpanel">
        <div class="mono" style="color:var(--muted)">Ближайший платёж</div>
        <h3 style="font-size:26px;color:var(--navy);margin:10px 0">3 900 ₽ · 5 февраля</h3>
        <div class="spec"><span>Способ</span><b>карта •• 4417</b></div>
        <div class="spec"><span>Автоплатёж</span><b>включён</b></div>
        <div class="spec"><span>История</span><b>3 платежа</b></div>
        <div style="display:flex;gap:10px;margin-top:20px"><button class="btn btn--sm"><span>Оплатить</span></button><button class="btn btn--ghost btn--sm"><span>История</span></button></div>
      </div>
      <div class="dash-pane" id="p-support" role="tabpanel">
        <h3 style="font-size:22px;color:var(--navy);margin-bottom:10px">Поддержка</h3>
        <p class="prose">Ответим в рабочее время в течение 15 минут. Для срочных ситуаций — телефон объекта.</p>
        <div class="spec"><span>Телефон</span><b>+7 900 000-00-00</b></div>
        <div class="spec"><span>Почта</span><b>help@plusmesto.ru</b></div>
        <div class="note-box" style="margin-top:20px"><p><b>Демо-режим.</b> Авторизация, оплата и реальные данные появятся после подключения CRM и платёжного провайдера.</p></div>
      </div>
    </div>
  </div>
</section>"""
    return dict(path="account.html", title="Личный кабинет — ПЛЮСМЕСТО",
                desc="Доступ, договор, платежи и поддержка в личном кабинете. Демонстрация интерфейса.", body=body)


def privacy():
    body = f"""
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="index.html">Главная</a><span>/</span><span>Политика данных</span></div>
  <h1>Политика обработки<br>персональных данных</h1>
  <p class="lead">Черновик для юридической проверки. Не является публичной офертой.</p>
</div></section>
<section class="wrap" style="padding-bottom:80px"><div class="prose" style="max-width:75ch">
  <p><b>1. Какие данные.</b> Имя, телефон, адрес почты, номер договора, история платежей и журнал доступа. Данные банковских карт обрабатывает платёжный провайдер.</p>
  <p><b>2. Зачем.</b> Заключение и исполнение договора аренды, доступ в объект, поддержка, расчёты, соблюдение требований закона.</p>
  <p><b>3. Видеонаблюдение.</b> Камеры работают только в общих зонах. Срок хранения записей и порядок доступа к ним требуют утверждения до запуска.</p>
  <p><b>4. Передача.</b> Данные передаются только подрядчикам, необходимым для работы сервиса, и по законному запросу уполномоченных органов.</p>
  <p><b>5. Права.</b> Запрос на доступ, уточнение или удаление данных — по адресу privacy@plusmesto.ru. Сроки ответа — по закону.</p>
  <div class="note-box" style="margin-top:24px"><p><b>Важно.</b> Текст необходимо проверить у юриста: состав данных, сроки хранения, согласия и уведомления зависят от юрисдикции и модели работы.</p></div>
</div></section>"""
    return dict(path="privacy.html", title="Политика данных — ПЛЮСМЕСТО",
                desc="Черновик политики обработки персональных данных и видеонаблюдения.", body=body)


def notfound():
    body = f"""
<section class="section" style="padding-top:calc(var(--head-h) + 100px);min-height:70vh">
  <div class="wrap">
    <div class="kicker">Ошибка 404</div>
    <h1 style="font-size:clamp(48px,10vw,120px);color:var(--navy);margin:18px 0">Страница<br>не найдена</h1>
    <p class="lead">Возможно, кладовая уже занята, а страница переехала. Вернитесь в каталог — там всё актуальное.</p>
    <div style="display:flex;gap:12px;margin-top:28px;flex-wrap:wrap"><a class="btn" href="catalog.html"><span>В каталог<span class="arr"></span></span></a><a class="btn btn--ghost" href="index.html"><span>На главную</span></a></div>
  </div>
</section>"""
    return dict(path="404.html", title="Страница не найдена — ПЛЮСМЕСТО", desc="Страница не найдена.", body=body)


def pages():
    return [locations(), pricing(), how(), benefits(), security(), faq(), contacts(), booking(), account(), privacy(), notfound()]
