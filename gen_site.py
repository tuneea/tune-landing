#!/usr/bin/env python3
"""Generate TUNE soft-UI v2 site pages."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MARK = (ROOT / "assets" / "logo-mark.svg").read_text(encoding="utf-8").strip()

NAV = [
    ("index.html", "Главная"),
    ("features.html", "Возможности"),
    ("vehicles.html", "Авто"),
    ("instructions.html", "Инструкция"),
    ("faq.html", "FAQ"),
    ("contacts.html", "Контакты"),
]

BRANDS = [
    ("changan", "Changan", True, ["UNI-K", "UNI-T", "UNI-V"]),
    ("chery", "Chery", True, ["Tiggo 7 Pro", "Tiggo 8 Pro", "Arrizo 8"]),
    ("geely", "Geely", True, ["Monjaro", "Coolray", "Atlas"]),
    ("haval", "Haval", True, ["Jolion", "F7", "Dargo"]),
    ("omoda", "Omoda", True, ["C5", "S5"]),
    ("exeed", "Exeed", True, ["TXL", "VX", "LX"]),
    ("toyota", "Toyota", False, ["RAV4", "Camry", "Corolla Cross"]),
    ("hyundai", "Hyundai", False, ["Tucson", "Creta", "Solaris"]),
    ("kia", "Kia", False, ["Sportage", "Seltos", "K5"]),
    ("lada", "Lada", False, ["Vesta", "Granta", "Niva Travel"]),
]


def header(active: str) -> str:
    links = "".join(
        f'<a class="{"active" if href == active else ""}" href="{href}">{label}</a>'
        for href, label in NAV
    )
    return f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#1a2740">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="style.css">
  {{%TITLE%}}
</head>
<body>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html"><span class="appicon">{MARK}</span><span>TUNE</span></a>
    <nav class="nav">{links}</nav>
    <a class="btn btn-primary header-cta" href="index.html#order">Заказать TUNE</a>
    <button class="mobile-toggle" type="button" data-menu aria-label="Меню">☰</button>
  </div>
</header>
"""


def footer() -> str:
    return """
<footer class="footer">
  <div class="wrap footer-inner">
    <div>© TUNE · приложение для управления FM-модулем</div>
    <div>
      <a href="faq.html">FAQ</a> ·
      <a href="mailto:hello@tune.app">hello@tune.app</a> ·
      <a href="https://t.me/tune_app" target="_blank" rel="noopener">Telegram</a>
    </div>
  </div>
</footer>
<script src="script.js"></script>
</body>
</html>
"""


def shell(active: str, title: str, desc: str, body: str) -> str:
    head = header(active).replace(
        "{%TITLE%}",
        f"<title>{title}</title>\n  <meta name=\"description\" content=\"{desc}\">",
    )
    return head + body + footer()


SIDE = """
<aside class="side">
  <div class="card card-sm">
    <h3>Разделы</h3>
    <nav class="side-nav">
      <a href="index.html">Главная</a>
      <a href="features.html">Возможности</a>
      <a href="vehicles.html">Каталог авто</a>
      <a href="instructions.html">Установка</a>
      <a href="faq.html">FAQ</a>
      <a href="contacts.html">Контакты</a>
    </nav>
  </div>
  <div class="card card-sm">
    <h3>Быстрый старт</h3>
    <p class="hint" style="margin:0 0 14px">USB FM-модуль + Android-магнитола 9+</p>
    <a class="btn btn-primary" style="width:100%" href="index.html#order">Оставить заявку</a>
  </div>
</aside>
"""

INDEX = f"""
<main class="page">
  <div class="wrap layout">
    <div class="stack">
      <section class="card">
        <span class="pill">ПРИЛОЖЕНИЕ ДЛЯ УПРАВЛЕНИЯ FM-МОДУЛЕМ</span>
        <h1>Настройте <span>FM-радио</span> в автомобиле</h1>
        <p class="lead">TUNE управляет USB FM-модулем (dongle) на Android-магнитоле. Эфирные станции без интернета — даже если штатного радио с завода нет.</p>
        <div class="badges">
          <span class="badge badge-blue">USB FM dongle</span>
          <span class="badge badge-green">Без интернета</span>
          <span class="badge badge-orange">Android 9+</span>
          <span class="badge badge-purple">87.5–108 МГц</span>
        </div>
        <div class="cta-row">
          <a class="btn btn-primary" href="#order">Заказать комплект</a>
          <a class="btn btn-soft" href="instructions.html">Как установить</a>
        </div>
        <p class="meta">for FM dongle · работает с Changan, Chery, Geely, Haval и другими</p>
      </section>

      <section class="card">
        <div class="preview-grid">
          <div>
            <h2>Интерфейс TUNE</h2>
            <p class="lead">Крупная частота, шкала, избранные станции и три темы оформления — под экран магнитолы.</p>
            <div class="tiles" style="grid-template-columns:1fr;margin-top:18px">
              <div class="tile">
                <div class="tile-ico">📡</div>
                <div><strong>Приём через антенну</strong><span>FM-модуль + штатная антенна авто</span></div>
              </div>
              <div class="tile">
                <div class="tile-ico">🔌</div>
                <div><strong>USB без пайки</strong><span>Донгл в порт магнитолы — готово</span></div>
              </div>
              <div class="tile">
                <div class="tile-ico">🚗</div>
                <div><strong>Для авто без FM</strong><span>Китайские марки, ПИ, aftermarket</span></div>
              </div>
            </div>
          </div>
          <div class="app-preview" aria-label="Превью TUNE">
            <div class="app-top"><span>TUNE</span><em>for FM dongle</em></div>
            <div class="app-freq"><strong>101.2</strong><span>МГц</span></div>
            <div class="app-station">EUROPA PLUS</div>
            <div class="app-scale"><span>88</span><span>96</span><span>101</span><span>104</span><span>108</span></div>
            <div class="app-presets">
              <button class="active" type="button">101.2</button>
              <button type="button">103.4</button>
              <button type="button">104.7</button>
              <button type="button">106.8</button>
            </div>
          </div>
        </div>
      </section>

      <section class="card" id="order">
        <span class="pill pill-blue">ЗАКАЗ</span>
        <h2>Оформить заявку</h2>
        <p class="lead">Напишите авто и контакты — ответим в Telegram и подскажем по комплекту.</p>
        <form class="form-grid" data-order-form style="margin-top:18px">
          <label>Имя<input name="name" placeholder="Как к вам обращаться" required></label>
          <label>Телефон<input name="phone" placeholder="+7…" required></label>
          <label>Автомобиль<input name="car" placeholder="Марка и модель" required></label>
          <label>Android<input name="android" placeholder="Версия Android (если знаете)"></label>
          <button class="btn btn-primary" type="submit">Отправить в Telegram</button>
        </form>
        <p class="hint">Форма открывает Telegram @tune_app с текстом заявки.</p>
      </section>

      <section class="card">
        <span class="pill pill-orange">SEO · FM МОДУЛЬ</span>
        <h2>Changan FM модуль, Toyota FM модуль и другие</h2>
        <p class="lead">Отдельные страницы под запросы в поиске — TUNE как приложение для управления FM-модулем.</p>
        <div class="brand-grid" style="margin-top:18px">
          {"".join(f'<a class="brand-card" href="{s}-fm-modul.html"><div><strong>{n} FM модуль</strong><small>{"проверено" if v else "уточняем"}</small></div><span class="ok">{"OK" if v else "?"} </span></a>' for s,n,v,_ in BRANDS)}
        </div>
      </section>
    </div>
    {SIDE}
  </div>
</main>
"""

FEATURES = f"""
<main class="page"><div class="wrap layout"><div class="stack">
<section class="card">
  <span class="pill">ВОЗМОЖНОСТИ</span>
  <h1>Что умеет <span>TUNE</span></h1>
  <p class="lead">Приложение управляет USB FM-модулем: частоты, поиск, избранное и RDS — без мобильного интернета.</p>
  <div class="tiles" style="margin-top:22px">
    <article class="tile"><div class="tile-ico">01</div><div><strong>FM / AM</strong><span>Диапазон FM 87.5–108 МГц, работа через донгл</span></div></article>
    <article class="tile"><div class="tile-ico">02</div><div><strong>USB-донгл</strong><span>Подключение без пайки и разборки салона</span></div></article>
    <article class="tile"><div class="tile-ico">03</div><div><strong>Темы</strong><span>Тёмная, светлая и чёрная под магнитолу</span></div></article>
    <article class="tile"><div class="tile-ico">04</div><div><strong>Избранное</strong><span>Пресеты станций и быстрый поиск</span></div></article>
    <article class="tile"><div class="tile-ico">05</div><div><strong>RDS</strong><span>Название станции, когда донгл отдаёт данные</span></div></article>
    <article class="tile"><div class="tile-ico">06</div><div><strong>Android 9+</strong><span>ARM / ARM64 / x86, в том числе 2K-экраны</span></div></article>
  </div>
</section>
</div>{SIDE}</div></main>
"""

VEHICLES = f"""
<main class="page"><div class="wrap layout"><div class="stack">
<section class="card">
  <span class="pill pill-green">КАТАЛОГ</span>
  <h1>Совместимые <span>авто</span></h1>
  <p class="lead">TUNE — приложение для управления FM-модулем. Ниже марки с проверенными Android-магнитолами и страницы под поиск.</p>
</section>
{"".join(f'''
<section class="card">
  <div style="display:flex;justify-content:space-between;gap:12px;align-items:center;flex-wrap:wrap">
    <h2 style="margin:0"><a href="{s}-fm-modul.html" style="text-decoration:none">{n}</a></h2>
    <span class="badge {"badge-green" if v else "badge-orange"}">{"проверено" if v else "уточняем"}</span>
  </div>
  <div class="brand-grid" style="margin-top:16px">
    {"".join(f'<div class="brand-card"><div><strong>{m}</strong><small>{n}</small></div><span class="ok">{"OK" if v else "?"}</span></div>' for m in models)}
  </div>
</section>
''' for s,n,v,models in BRANDS[:6])}
<section class="card">
  <h2>Другие марки</h2>
  <div class="brand-grid">
    {"".join(f'<a class="brand-card" href="{s}-fm-modul.html"><div><strong>{n} FM модуль</strong><small>страница для поиска</small></div><span class="ok">?</span></a>' for s,n,v,_ in BRANDS[6:])}
  </div>
</section>
</div>{SIDE}</div></main>
"""

INSTRUCTIONS = f"""
<main class="page"><div class="wrap layout"><div class="stack">
<section class="card">
  <span class="pill pill-blue">ИНСТРУКЦИЯ</span>
  <h1>Установка <span>TUNE</span></h1>
  <p class="lead">Пять шагов: донгл, APK, активация, антенна и проверка приёма.</p>
  <div class="steps" style="margin-top:20px">
    <div class="step"><b>01</b><div><h3>USB FM-модуль</h3><p class="hint" style="margin:0">Вставьте донгл в USB-порт Android-магнитолы и разрешите доступ приложению TUNE.</p></div></div>
    <div class="step"><b>02</b><div><h3>Установка APK</h3><p class="hint" style="margin:0">Разрешите установку из неизвестных источников и установите APK TUNE.</p></div></div>
    <div class="step"><b>03</b><div><h3>Активация</h3><p class="hint" style="margin:0">Отправьте ID устройства в Telegram @tune_app или отсканируйте QR.</p></div></div>
    <div class="step"><b>04</b><div><h3>Антенна</h3><p class="hint" style="margin:0">Подключите автомобильную антенну к модулю / переходнику по комплектации.</p></div></div>
    <div class="step"><b>05</b><div><h3>Поиск станций</h3><p class="hint" style="margin:0">Запустите автопоиск и сохраните избранные частоты.</p></div></div>
  </div>
  <div class="cta-row"><a class="btn btn-primary" href="contacts.html">Нужна помощь</a></div>
</section>
</div>{SIDE}</div></main>
"""

FAQ = f"""
<main class="page"><div class="wrap layout"><div class="stack">
<section class="card">
  <span class="pill">FAQ</span>
  <h1>Частые <span>вопросы</span></h1>
  <p class="lead">Совместимость, интернет, донгл и активация TUNE.</p>
  <div class="faq" style="margin-top:18px">
    <details open><summary>Подойдёт ли TUNE для моего авто?</summary><p>Нужна Android-магнитола с USB. Проверенные марки — в разделе «Авто». Если модели нет — напишите нам.</p></details>
    <details><summary>Нужен ли интернет?</summary><p>Нет. TUNE принимает эфир через USB FM-модуль и антенну.</p></details>
    <details><summary>Что такое FM-модуль / dongle?</summary><p>Внешний USB FM/AM-приёмник. TUNE управляет им: частоты, поиск, RDS.</p></details>
    <details><summary>Как активировать?</summary><p>После установки APK отправьте ID в @tune_app или отсканируйте QR.</p></details>
    <details><summary>Какой Android нужен?</summary><p>Android 9.0+, ARM / ARM64 / x86 / x86_64, USB-порт.</p></details>
  </div>
</section>
</div>{SIDE}</div></main>
"""

CONTACTS = f"""
<main class="page"><div class="wrap layout"><div class="stack">
<section class="card">
  <span class="pill pill-purple">КОНТАКТЫ</span>
  <h1>Связаться с <span>TUNE</span></h1>
  <p class="lead">Заказ комплекта, поддержка установки и партнёрство с автосервисами.</p>
  <div class="tiles" style="margin-top:20px">
    <a class="tile" href="mailto:hello@tune.app"><div class="tile-ico">✉️</div><div><strong>hello@tune.app</strong><span>Почта</span></div></a>
    <a class="tile" href="https://t.me/tune_app" target="_blank" rel="noopener"><div class="tile-ico">✈️</div><div><strong>@tune_app</strong><span>Telegram</span></div></a>
    <a class="tile" href="index.html#order"><div class="tile-ico">📝</div><div><strong>Заявка</strong><span>Форма на главной</span></div></a>
  </div>
</section>
<section class="card">
  <h2>Партнёрам</h2>
  <p class="lead">Автосервисы и установочные центры — предлагайте клиентам TUNE + FM-модуль.</p>
  <a class="btn btn-primary" href="mailto:hello@tune.app?subject=Партнёрство%20TUNE">Обсудить сотрудничество</a>
</section>
</div>{SIDE}</div></main>
"""


def brand_page(slug: str, name: str, verified: bool, models: list[str]) -> str:
    status = "проверенные модели" if verified else "уточняем совместимость магнитолы"
    models_html = "".join(f"<li>{m}</li>" for m in models)
    other = "".join(
        f'<a class="brand-card" href="{s}-fm-modul.html"><div><strong>{n} FM модуль</strong></div></a>'
        for s, n, _, __ in BRANDS if s != slug
    )
    body = f"""
<main class="page"><div class="wrap layout"><div class="stack">
<section class="card">
  <span class="pill">TUNE · FOR FM DONGLE</span>
  <h1>{name} <span>FM модуль</span></h1>
  <p class="lead">Приложение TUNE для управления FM-модулем (USB-донгл) на Android-магнитоле {name}.</p>
  <div class="badges">
    <span class="badge badge-blue">{name} FM модуль</span>
    <span class="badge {"badge-green" if verified else "badge-orange"}">{status}</span>
  </div>
  <ul class="list" style="margin-top:18px">{models_html}</ul>
  <div class="cta-row">
    <a class="btn btn-primary" href="index.html#order">Заказать TUNE</a>
    <a class="btn btn-soft" href="vehicles.html">Каталог авто</a>
  </div>
</section>
<section class="card">
  <h2>Как работает</h2>
  <p class="lead">USB FM-модуль подключается к магнитоле. TUNE переключает частоты, ищет станции и показывает RDS. Интернет не нужен.</p>
  <ul class="list">
    <li>Диапазон FM 87.5–108 МГц</li>
    <li>Android 9.0+ на магнитоле</li>
    <li>USB-порт для FM dongle</li>
  </ul>
</section>
<section class="card">
  <h2>Другие марки</h2>
  <div class="brand-grid">{other}</div>
</section>
</div>{SIDE}</div></main>
"""
    return shell(
        "vehicles.html",
        f"{name} FM модуль — TUNE | приложение для управления FM-модулем",
        f"TUNE — приложение для управления FM-модулем на Android-магнитоле {name}. USB FM dongle, эфир без интернета.",
        body,
    )


pages = {
    "index.html": ("index.html", "TUNE — приложение для управления FM-модулем", "TUNE управляет USB FM-модулем на Android-магнитоле. FM-радио без штатного приёмника.", INDEX),
    "features.html": ("features.html", "Возможности TUNE", "Возможности TUNE: FM/AM, USB-донгл, темы, RDS, избранное.", FEATURES),
    "vehicles.html": ("vehicles.html", "FM модуль по маркам — TUNE", "Changan, Toyota, Chery и другие: FM модуль + TUNE.", VEHICLES),
    "instructions.html": ("instructions.html", "Инструкция TUNE", "Установка TUNE и USB FM-модуля на Android-магнитолу.", INSTRUCTIONS),
    "faq.html": ("faq.html", "FAQ TUNE", "Частые вопросы о TUNE и FM-модуле.", FAQ),
    "contacts.html": ("contacts.html", "Контакты TUNE", "Заказ и поддержка TUNE.", CONTACTS),
}

for name, (active, title, desc, body) in pages.items():
    (ROOT / name).write_text(shell(active, title, desc, body), encoding="utf-8", newline="\n")
    print("Wrote", name)

for slug, name, verified, models in BRANDS:
    fname = f"{slug}-fm-modul.html"
    (ROOT / fname).write_text(brand_page(slug, name, verified, models), encoding="utf-8", newline="\n")
    print("Wrote", fname)

sitemap_urls = list(pages) + [f"{s}-fm-modul.html" for s, *_ in BRANDS]
site = "https://tune.app/v2"
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{site}/{u}</loc></url>\n" for u in sitemap_urls)
    + "</urlset>\n",
    encoding="utf-8",
    newline="\n",
)
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {site}/sitemap.xml\n", encoding="utf-8", newline="\n")
(ROOT / "README.md").write_text(
    """# TUNE v2 — soft UI

Новый вариант сайта в стиле soft UI (как tunetune.ru): светлый фон с пятнами, тёмная шапка, белые карточки, пастельные бейджи.

## Запуск

```powershell
cd C:\\Users\\user\\Projects\\tune-site\\v2
python -m http.server 8890
```

Откройте http://127.0.0.1:8890/

Старый дизайн остаётся в корне `tune-site/`.
""",
    encoding="utf-8",
    newline="\n",
)
print("Done")
