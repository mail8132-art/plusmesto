/* ПЛЮСМЕСТО 2.0 — site behaviour */
(function () {
  "use strict";
  const $ = (s, c) => (c || document).querySelector(s);
  const $$ = (s, c) => Array.from((c || document).querySelectorAll(s));
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- header ---------- */
  const head = $(".site-head");
  let lastY = window.scrollY;
  window.addEventListener("scroll", () => {
    const y = window.scrollY;
    if (head) head.classList.toggle("is-hidden", y > lastY && y > 160 && !document.body.classList.contains("nav-open"));
    lastY = y;
  }, { passive: true });

  const burger = $(".burger");
  if (burger) {
    burger.addEventListener("click", () => {
      const open = document.body.classList.toggle("nav-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      document.documentElement.style.overflow = open ? "hidden" : "";
    });
    $$(".drawer a").forEach(a => a.addEventListener("click", () => {
      document.body.classList.remove("nav-open");
      burger.setAttribute("aria-expanded", "false");
      document.documentElement.style.overflow = "";
    }));
  }

  /* ---------- reveal ---------- */
  if (!reduced && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
    $$("[data-reveal]").forEach(el => io.observe(el));
  } else {
    $$("[data-reveal]").forEach(el => el.classList.add("is-in"));
  }

  /* ---------- counters ---------- */
  if (!reduced && "IntersectionObserver" in window) {
    const cio = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        const el = e.target, to = parseFloat(el.dataset.count), dec = (el.dataset.dec || "0") | 0;
        const t0 = performance.now(), dur = 1100;
        const tick = (t) => {
          const p = Math.min(1, (t - t0) / dur), k = 1 - Math.pow(1 - p, 3);
          el.textContent = (to * k).toFixed(dec).replace(".", ",");
          if (p < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
        cio.unobserve(el);
      });
    }, { threshold: 0.5 });
    $$("[data-count]").forEach(el => cio.observe(el));
  }

  /* ---------- accordions ---------- */
  $$(".acc__item").forEach(item => {
    const btn = $(".acc__btn", item), panel = $(".acc__panel", item);
    if (!btn || !panel) return;
    btn.addEventListener("click", () => {
      const open = item.hasAttribute("open");
      if (open) { item.removeAttribute("open"); btn.setAttribute("aria-expanded", "false"); }
      else { item.setAttribute("open", ""); btn.setAttribute("aria-expanded", "true"); }
    });
  });

  /* ---------- catalog filters ---------- */
  const cat = $("#catalog");
  if (cat) {
    const cards = $$(".ucard", cat);
    const priceMax = 12000;
    const state = { area: "all", object: "all", status: "all", price: priceMax, format: "all" };
    const countEl = $("#count");
    const emptyEl = $("#empty");
    const range = $("#price");
    const priceOut = $("#priceOut");

    const fmt = (n) => n.toLocaleString("ru-RU");
    const apply = () => {
      let n = 0;
      cards.forEach(card => {
        const a = +card.dataset.area, p = +card.dataset.price;
        const ok =
          (state.object === "all" || card.dataset.object === state.object) &&
          (state.status === "all" || card.dataset.status === state.status) &&
          (state.format === "all" || card.dataset.format === state.format) &&
          (state.area === "all" || (state.area === "s" && a <= 3.2) || (state.area === "m" && a > 3.2 && a <= 4.8) || (state.area === "l" && a > 4.8 && a <= 6.5) || (state.area === "xl" && a > 6.5)) &&
          (p <= state.price);
        card.style.display = ok ? "" : "none";
        if (ok) n++;
      });
      if (countEl) countEl.textContent = n + " " + (n % 10 === 1 && n % 100 !== 11 ? "кладовая" : (n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20) ? "кладовые" : "кладовых"));
      if (emptyEl) emptyEl.hidden = n !== 0;
    };

    $$("[data-filter='area'] .chip", cat).forEach(ch => ch.addEventListener("click", () => {
      $$("[data-filter='area'] .chip", cat).forEach(x => { x.classList.remove("is-on"); x.setAttribute("aria-pressed", "false"); });
      ch.classList.add("is-on"); ch.setAttribute("aria-pressed", "true");
      state.area = ch.dataset.value; apply();
    }));
    $$("[data-filter='format'] .chip", cat).forEach(ch => ch.addEventListener("click", () => {
      $$("[data-filter='format'] .chip", cat).forEach(x => { x.classList.remove("is-on"); x.setAttribute("aria-pressed", "false"); });
      ch.classList.add("is-on"); ch.setAttribute("aria-pressed", "true");
      state.format = ch.dataset.value; apply();
    }));
    const objSel = $("#object");
    if (objSel) objSel.addEventListener("change", () => { state.object = objSel.value; apply(); });
    const sortSel = $("#sort");
    if (sortSel) sortSel.addEventListener("change", () => {
      const grid = $("#grid");
      if (!grid) return;
      const list = $$(".ucard", grid);
      const v = sortSel.value;
      list.sort((a, b) => v === "price-asc" ? +a.dataset.price - +b.dataset.price
        : v === "price-desc" ? +b.dataset.price - +a.dataset.price
        : v === "area-asc" ? +a.dataset.area - +b.dataset.area
        : +b.dataset.area - +a.dataset.area);
      list.forEach(el => grid.appendChild(el));
    });
    $$(".fgroup .fh").forEach(btn => btn.addEventListener("click", () => {
      btn.closest(".fgroup").classList.toggle("is-closed");
      btn.setAttribute("aria-expanded", btn.closest(".fgroup").classList.contains("is-closed") ? "false" : "true");
    }));
    if (range) {
      range.addEventListener("input", () => {
        state.price = +range.value;
        if (priceOut) priceOut.textContent = fmt(+range.value) + " ₽";
        apply();
      });
    }
    const reset = $("#reset");
    if (reset) reset.addEventListener("click", () => {
      state.area = "all"; state.format = "all"; state.object = "all"; state.status = "all"; state.price = priceMax;
      $$(".chip", cat).forEach(x => { x.classList.remove("is-on"); x.setAttribute("aria-pressed", "false"); });
      $$("[data-filter='area'] .chip[data-value='all'], [data-filter='format'] .chip[data-value='all']", cat).forEach(x => x.classList.add("is-on"));
      if (objSel) objSel.value = "all";
      if (range) { range.value = priceMax; if (priceOut) priceOut.textContent = fmt(priceMax) + " ₽"; }
      apply();
    });
    apply();
  }

  /* ---------- unit gallery ---------- */
  $$(".unit-gallery .thumbs div").forEach(t => t.addEventListener("click", () => {
    const target = $("#main-shot");
    if (!target) return;
    $$(".unit-gallery .thumbs div").forEach(x => x.classList.remove("is-on"));
    t.classList.add("is-on");
    target.innerHTML = t.dataset.svg || target.innerHTML;
  }));

  /* ---------- selector ---------- */
  const sel = $("#selector");
  if (sel) {
    const items = $$("input[type=checkbox]", sel);
    const letter = $("#rec-letter"), title = $("#rec-title"), desc = $("#rec-desc"), meter = $("#rec-meter i"), link = $("#rec-link"), areaOut = $("#rec-area");
    const recalc = () => {
      let sum = 0;
      items.forEach(i => { if (i.checked) sum += +i.dataset.m3; });
      let L = "—", T = "Выберите вещи", D = "Отметьте, что хотите хранить, — покажем подходящий формат.", pct = 0, fmtName = "";
      if (sum > 0) {
        if (sum <= 2.6) { L = "S"; T = "Мини · 3,0 м²"; D = "Коробки, сезонные вещи, инструмент. Двух полок хватит."; pct = 22; fmtName = "s"; }
        else if (sum <= 4.0) { L = "M"; T = "Стандарт · 4,5 м²"; D = "Чемоданы, лыжи, коляска, велосипед. Три полки и проход."; pct = 48; fmtName = "m"; }
        else if (sum <= 5.6) { L = "L"; T = "Семейная · 6,0 м²"; D = "Мебель, техника, гардероб на сезон. Четыре полки."; pct = 72; fmtName = "l"; }
        else { L = "XL"; T = "Мастерская · 9,0 м²"; D = "Оборудование, паллеты, запас товара. Шесть полок."; pct = 96; fmtName = "xl"; }
      }
      letter.textContent = L; title.textContent = T; desc.textContent = D;
      if (meter) meter.style.width = pct + "%";
      if (areaOut) areaOut.textContent = sum > 0 ? sum.toFixed(1).replace(".", ",") + " м³ вещей" : "";
      if (link) {
        link.href = fmtName ? "catalog.html?format=" + fmtName : "catalog.html";
        link.textContent = fmtName ? "Показать кладовые " + L : "Открыть каталог";
      }
    };
    items.forEach(i => i.addEventListener("change", recalc));
    recalc();
    const preset = new URLSearchParams(location.search).get("format");
    if (preset) {
      const box = $("input[data-m3][id='" + preset + "']", sel);
      if (box) { box.checked = true; recalc(); }
    }
  }

  /* ---------- catalog preselect from URL ---------- */
  if (cat) {
    const f = new URLSearchParams(location.search).get("format");
    if (f) {
      const chip = $("[data-filter='format'] .chip[data-value='" + f + "']", cat);
      if (chip) chip.click();
    }
  }

  /* ---------- booking ---------- */
  const book = $("#booking");
  if (book) {
    const steps = $$(".fstep", book);
    const bars = $$(".fbar i", book);
    let step = 0;
    const show = (n) => {
      step = Math.max(0, Math.min(steps.length - 1, n));
      steps.forEach((s, i) => s.classList.toggle("is-on", i === step));
      bars.forEach((b, i) => b.classList.toggle("is-on", i <= step));
      window.scrollTo({ top: book.getBoundingClientRect().top + window.scrollY - 120, behavior: reduced ? "auto" : "smooth" });
    };
    const valid = (s) => {
      let ok = true;
      $$("[required]", s).forEach(inp => {
        const f = inp.closest(".field");
        let bad = !inp.value.trim();
        if (inp.type === "tel") bad = bad || inp.value.replace(/\D/g, "").length < 10;
        if (inp.type === "email") bad = bad || !/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(inp.value);
        if (f) f.classList.toggle("is-error", bad);
        if (bad) ok = false;
      });
      return ok;
    };
    $$("[data-next]", book).forEach(b => b.addEventListener("click", () => { if (valid(steps[step])) { sync(); show(step + 1); } }));
    $$("[data-prev]", book).forEach(b => b.addEventListener("click", () => show(step - 1)));
    const fmtMap = { s: ["S", "3,0 м²", 2900], m: ["M", "4,5 м²", 3900], l: ["L", "6,0 м²", 4800], xl: ["XL", "9,0 м²", 6900] };
    const sync = () => {
      const f = $("#f-format") ? $("#f-format").value : "m";
      const obj = $("#f-object") ? $("#f-object").value : "demo-a";
      const rec = fmtMap[f] || fmtMap.m;
      $("#s-format").textContent = rec[0] + " · " + rec[1];
      $("#s-object").textContent = obj === "demo-a" ? "Демо-объект A" : obj === "demo-b" ? "Демо-объект B" : "Демо-объект C";
      $("#s-price").textContent = rec[2].toLocaleString("ru-RU") + " ₽ / мес";
      const name = $("#f-name") ? $("#f-name").value : "";
      const phone = $("#f-phone") ? $("#f-phone").value : "";
      $("#s-name").textContent = name || "—";
      $("#s-phone").textContent = phone || "—";
    };
    $$("#f-format,#f-object,#f-name,#f-phone", book).forEach(el => el && el.addEventListener("input", sync));
    sync();
    const submit = $("#send");
    if (submit) submit.addEventListener("click", () => {
      if (!valid(steps[step])) return;
      const data = {
        format: $("#f-format").value, object: $("#f-object").value,
        name: $("#f-name").value, phone: $("#f-phone").value, email: $("#f-email") ? $("#f-email").value : "",
        comment: $("#f-comment") ? $("#f-comment").value : "", at: new Date().toISOString()
      };
      try { localStorage.setItem("pm_booking", JSON.stringify(data)); } catch (e) {}
      show(steps.length);
      if (window.dataLayer) window.dataLayer.push({ event: "booking_submit", format: data.format, object: data.object });
    });
  }

  /* ---------- account ---------- */
  const dash = $("#dash");
  if (dash) {
    $$(".dash-nav button", dash).forEach(b => b.addEventListener("click", () => {
      $$(".dash-nav button", dash).forEach(x => { x.classList.remove("is-on"); x.setAttribute("aria-selected", "false"); });
      b.classList.add("is-on"); b.setAttribute("aria-selected", "true");
      $$(".dash-pane", dash).forEach(p => p.classList.toggle("is-on", p.id === b.dataset.pane));
    }));
  }

  /* ---------- contact form ---------- */
  const cf = $("#contact-form");
  if (cf) cf.addEventListener("submit", (ev) => {
    ev.preventDefault();
    let ok = true;
    $$("[required]", cf).forEach(inp => {
      const f = inp.closest(".field");
      let bad = !inp.value.trim();
      if (inp.type === "tel") bad = bad || inp.value.replace(/\D/g, "").length < 10;
      if (f) f.classList.toggle("is-error", bad);
      if (bad) ok = false;
    });
    if (!ok) return;
    const okEl = $("#c-ok");
    if (okEl) okEl.style.display = "block";
    cf.reset();
  });

  /* ---------- dataLayer for CTAs ---------- */
  $$("[data-cta]").forEach(el => el.addEventListener("click", () => {
    if (window.dataLayer) window.dataLayer.push({ event: "cta_click", cta: el.dataset.cta, page: location.pathname });
  }));
})();
