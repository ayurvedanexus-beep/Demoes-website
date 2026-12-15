"""Builds the Satarkar Connect static preview from shared partials.

Run: python3 src/build.py   (writes the .html pages next to assets/)
Each page maps to one WordPress page built with Elementor; the header and
footer map to Elementor Theme Builder templates.
"""
import random
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from explore import explore
import darshan as dz

OUT = Path(__file__).resolve().parent.parent

NAV = [
    ("about.html", "आमच्याविषयी"),
    ("rules.html", "नियमावली"),
    ("initiatives.html", "उपक्रम"),
    ("darshan.html", "तालुके"),
    ("contact.html", "संपर्क"),
]

ICON_NO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M6 6l12 12"/></svg>'
ICON_YES = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/></svg>'
ICON_WARN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/></svg>'

RIDGE = '<svg class="ridge" viewBox="0 0 1440 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0 70V48L160 22 300 40 460 12 620 38 780 18 940 34 1100 8 1260 32 1440 20V70Z" fill="#1F3C7A"/></svg>'


def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="mr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Website preview for a Marathi community network from Satara district. Bilingual Marathi and English pages with the logo, motto, interactive taluka map, group rules, initiatives, join and contact forms. Navy, red, saffron and gold palette. NGO website mock-up.">
<meta name="description" content="{desc}">
<link rel="icon" href="assets/logo-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anek+Devanagari:wght@400;500;600;700&family=Tiro+Devanagari+Marathi&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#main">मुख्य मजकुराकडे जा</a>
"""


def header(active):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a></li>' for h, t in NAV
    )
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="सातारकर कनेक्ट मुख्यपृष्ठ">
      <img src="assets/logo-192.png" width="56" height="56" alt="">
      <span class="brand-name">सातारकर कनेक्ट<small>Satarkar Connect</small></span>
    </a>
    <nav class="nav" aria-label="मुख्य मेनू"><ul>{items}</ul></nav>
    <a class="btn btn-primary" href="join.html">परिवारात सामील व्हा</a>
    <button class="menu-toggle" type="button" aria-expanded="false">मेनू</button>
  </div>
</header>
"""


FOOTER = """<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <img src="assets/logo-192.png" width="88" height="88" alt="सातारकर कनेक्ट लोगो">
        <h4>सातारकर कनेक्ट</h4>
        <p>जात – माणुसकी | धर्म – एकता | उद्देश – सातारकरांना जोडणे</p>
      </div>
      <div><h4>परिवार</h4><ul><li><a href="about.html">आमच्याविषयी</a></li><li><a href="rules.html">नियमावली</a></li><li><a href="initiatives.html">उपक्रम</a></li><li><a href="darshan.html">जिल्हा व तालुके</a></li></ul></div>
      <div><h4>सहभाग</h4><ul><li><a href="join.html">सामील व्हा</a></li><li><a href="join.html#help">मदत करा</a></li><li><a href="contact.html">संपर्क</a></li></ul></div>
      <div><h4>संपर्क</h4><ul><li><span class="ph">ईमेल</span></li><li><span class="ph">WhatsApp</span></li><li><span class="ph">पत्ता (असल्यास)</span></li></ul></div>
    </div>
    <div class="disclaimer">
      <span>सदस्यांमधील कोणत्याही आर्थिक व्यवहारासाठी प्रशासन जबाबदार राहणार नाही.</span>
      <span>© 2026 सातारकर कनेक्ट · <span class="ph">नोंदणी क्रमांक (असल्यास)</span></span>
    </div>
  </div>
</footer>
<script src="assets/site.js"></script>
</body>
</html>
"""


def page_hero(crumb, title, text):
    return f"""<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">मुख्यपृष्ठ</a> / {crumb}</p>
    <h1>{title}</h1>
    <p>{text}</p>
  </div>
  {RIDGE}
</section>
"""


def cta(title, text, href="join.html", label="परिवारात सामील व्हा"):
    return f"""<section class="cta">
  <div class="wrap">
    <div><h2>{title}</h2><p>{text}</p></div>
    <a class="btn btn-primary" href="{href}">{label}</a>
  </div>
</section>
"""


def landscape():
    """Ajinkyatara-style flat-topped fort above layered Sahyadri ridges,
    Kaas-plateau flowers in front, joined by the logo's gold network."""
    rnd = random.Random(7)
    flowers = []
    colors = ["#D9468F", "#7B4FC0", "#F2C230", "#D9468F", "#7B4FC0", "#FFFFFF"]
    for _ in range(170):
        x = rnd.uniform(0, 1440)
        y = rnd.uniform(312, 356)
        r = rnd.uniform(2.2, 4.6)
        flowers.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{rnd.choice(colors)}"/>')
    pts = [(120, 150), (340, 120), (560, 110), (820, 96), (1000, 86), (1200, 150), (1330, 118)]
    # arcs between nodes, like the connection lines in the logo
    d = f"M{pts[0][0]} {pts[0][1]}" + "".join(
        f" Q{(a[0] + b[0]) / 2:.0f} {min(a[1], b[1]) - 46} {b[0]} {b[1]}" for a, b in zip(pts, pts[1:])
    )
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="#E3A21A" stroke-width="3.5" style="animation-delay:{0.5 + i * 0.3:.1f}s"/>'
        for i, (x, y) in enumerate(pts)
    )
    crenels = "".join(f'<rect x="{x}" y="124" width="10" height="9" fill="#10224A"/>' for x in range(940, 1062, 16))
    return f"""<svg class="landscape" viewBox="0 0 1440 360" role="img" aria-label="सह्याद्रीच्या रांगा, सपाट माथ्यावरील किल्ला आणि कास पठारावरील फुले">
  <path d="M0 205 L120 150 L220 178 L340 120 L460 162 L560 110 L700 152 L820 96 L960 140 L1080 108 L1200 150 L1330 118 L1440 160 V360 H0Z" fill="#D3DBEE"/>
  <path d="M0 258 L140 218 L280 246 L400 206 L540 240 L700 214 L840 190 L890 166 L1110 166 L1160 196 L1300 222 L1440 204 V360 H0Z" fill="#8FA2CF"/>
  <g>
    <rect x="930" y="132" width="140" height="36" fill="#10224A"/>
    {crenels}
    <rect x="922" y="122" width="26" height="46" rx="4" fill="#10224A"/>
    <rect x="1052" y="122" width="26" height="46" rx="4" fill="#10224A"/>
    <path d="M988 168 V150 a12 12 0 0 1 24 0 V168Z" fill="#E3A21A"/>
    <line x1="1000" y1="124" x2="1000" y2="90" stroke="#10224A" stroke-width="2.5"/>
    <path d="M1001 91 L1022 97 L1001 104Z" fill="#EE7D0B"/>
  </g>
  <path d="M0 300 L180 272 L420 292 L640 262 L860 284 L1100 264 L1300 286 L1440 272 V360 H0Z" fill="#3C8A36"/>
  <path d="M0 322 L260 304 L520 318 L800 300 L1080 316 L1300 302 L1440 312 V360 H0Z" fill="#2E6B2A"/>
  <g>{''.join(flowers)}</g>
  <g class="net"><path d="{d}" fill="none" stroke="#E3A21A" stroke-width="3"/>{dots}</g>
</svg>"""


PRIDE_ICONS = {
    "kaas": '<svg viewBox="0 0 56 56" fill="none" aria-hidden="true"><circle cx="28" cy="22" r="6" fill="#F2C230"/><g fill="#D9468F"><ellipse cx="28" cy="10" rx="5" ry="7"/><ellipse cx="28" cy="34" rx="5" ry="7"/><ellipse cx="16" cy="22" rx="7" ry="5"/><ellipse cx="40" cy="22" rx="7" ry="5"/></g><path d="M28 40v12M28 48c-6-2-9-6-10-10M28 46c5-1 8-4 9-8" stroke="#3C8A36" stroke-width="2.5"/></svg>',
    "fort": '<svg viewBox="0 0 56 56" aria-hidden="true"><path d="M8 48V22h6v5h6v-5h6v5h4v-5h6v5h6v-5h6v26Z" fill="#1F3C7A"/><path d="M24 48V38a4 4 0 0 1 8 0v10Z" fill="#E3A21A"/><path d="M28 22V8" stroke="#1F3C7A" stroke-width="2"/><path d="M29 8l9 3-9 3Z" fill="#EE7D0B"/></svg>',
    "soldier": '<svg viewBox="0 0 56 56" aria-hidden="true"><path d="M20 6h16l-4 14h-8Z" fill="#C4161C"/><path d="M28 18l4.5 9.2 10.1 1.5-7.3 7.1 1.7 10.1L28 41.1l-9 4.8 1.7-10.1-7.3-7.1 10.1-1.5Z" fill="#E3A21A"/></svg>',
    "book": '<svg viewBox="0 0 56 56" fill="none" stroke="#1F3C7A" stroke-width="3" stroke-linejoin="round" aria-hidden="true"><path d="M6 12c8-2 15-1 22 4v30c-7-5-14-6-22-4Z"/><path d="M50 12c-8-2-15-1-22 4v30c7-5 14-6 22-4Z"/><path d="M28 6v4" stroke="#EE7D0B"/></svg>',
    "lamp": '<svg viewBox="0 0 56 56" aria-hidden="true"><path d="M8 34h40c-2 8-10 12-20 12S10 42 8 34Z" fill="#E3A21A"/><path d="M28 30c-5-4-5-10 0-20 5 10 5 16 0 20Z" fill="#EE7D0B"/><path d="M28 28c-2-2-2-5 0-9 2 4 2 7 0 9Z" fill="#C4161C"/></svg>',
    "water": '<svg viewBox="0 0 56 56" fill="none" stroke-width="3.5" stroke-linecap="round" aria-hidden="true"><path d="M6 20c6-5 10 5 16 0s10-5 16 0 10 5 14 0" stroke="#7FB2FF"/><path d="M6 32c6-5 10 5 16 0s10-5 16 0 10 5 14 0" stroke="#E3A21A"/><path d="M6 44c6-5 10 5 16 0s10-5 16 0 10 5 14 0" stroke="#7FB2FF"/></svg>',
    "berry": '<svg viewBox="0 0 56 56" aria-hidden="true"><path d="M28 18c12 0 18 6 16 14-2 9-9 17-16 19-7-2-14-10-16-19-2-8 4-14 16-14Z" fill="#C4161C"/><path d="M20 14l8 6 8-6-4 8h-8Z" fill="#3C8A36"/><g fill="#FFD9A0"><circle cx="22" cy="28" r="1.4"/><circle cx="30" cy="26" r="1.4"/><circle cx="36" cy="31" r="1.4"/><circle cx="25" cy="36" r="1.4"/><circle cx="32" cy="38" r="1.4"/><circle cx="28" cy="44" r="1.4"/></g></svg>',
}

PATH_ICONS = {
    "local": '<svg viewBox="0 0 44 44" fill="none" stroke="#1F3C7A" stroke-width="2.6" aria-hidden="true"><path d="M22 40s13-12 13-22a13 13 0 0 0-26 0c0 10 13 22 13 22Z"/><circle cx="22" cy="18" r="4.5" fill="#E3A21A" stroke="none"/></svg>',
    "outside": '<svg viewBox="0 0 44 44" fill="none" stroke="#1F3C7A" stroke-width="2.6" aria-hidden="true"><circle cx="22" cy="22" r="17"/><path d="M5 22h34M22 5c6 6 6 28 0 34M22 5c-6 6-6 28 0 34"/><circle cx="35" cy="10" r="4" fill="#E3A21A" stroke="none"/></svg>',
    "help": '<svg viewBox="0 0 44 44" fill="none" stroke="#1F3C7A" stroke-width="2.6" stroke-linejoin="round" aria-hidden="true"><path d="M22 36S6 27 6 16a8 8 0 0 1 16-2 8 8 0 0 1 16 2c0 11-16 20-16 20Z"/><path d="M22 14v12M16 20h12" stroke="#EE7D0B"/></svg>',
}

DONT = [
    ("राजकारण, धर्म, जातीयवाद", "कोणतीही वादग्रस्त चर्चा पूर्णपणे निषिद्ध."),
    ("फॉरवर्ड आणि स्पॅम", "Good Morning/Night, जोक्स, मीम्स, स्टेटस किंवा असंबंधित पोस्ट नाहीत."),
    ("फेक न्यूज आणि संशयास्पद लिंक", "अप्रमाणित माहिती शेअर करू नये."),
    ("परवानगीशिवाय संपर्क", "Personal Message, Call किंवा Business Promotion परवानगीशिवाय नाही."),
    ("जाहिराती आणि इतर ग्रुपचे प्रमोशन", "सध्या बंद. यासाठी स्वतंत्र नियमावली जाहीर केली जाईल."),
]
DO = [
    ("प्रत्येक सदस्याचा आदर", "सभ्य भाषा आणि सकारात्मक वातावरण."),
    ("सूचना आणि संकल्पनांचे स्वागत", "योग्य वेळी आणि योग्य माध्यमातून मांडाव्यात."),
    ("शिस्त आणि सुरक्षितता", "नियमभंग झाल्यास प्रशासन योग्य ती कारवाई करेल. प्रशासनाचा निर्णय अंतिम."),
    ("आर्थिक व्यवहार स्वतःच्या जबाबदारीवर", "सदस्यांमधील पैशांच्या व्यवहारांसाठी प्रशासन जबाबदार नाही."),
]


def rule_list(items, icon):
    return "".join(f"<li>{icon}<div><strong>{a}</strong><span>{b}</span></div></li>" for a, b in items)


def charter_summary():
    return f"""<div class="charter">
        <div class="dont"><h3>आपण हे टाळतो</h3><ul class="rule-list">{rule_list(DONT, ICON_NO)}</ul></div>
        <div class="do"><h3>आपण हे जपतो</h3><ul class="rule-list">{rule_list(DO, ICON_YES)}</ul></div>
      </div>"""


INITIATIVES = """<div class="initiatives">
        <article class="init lead">
          <span class="tag">लवकरच · Coming soon</span>
          <h3>सातारकर स्नेहमेळावा</h3>
          <p>सदस्यांना प्रत्यक्ष भेटण्याची संधी. <span class="en">A meet-up for members.</span></p>
          <p><span class="ph">तारीख व ठिकाण: TBD</span></p>
        </article>
        <article class="init">
          <span class="tag">मार्गदर्शन</span>
          <h3>करिअर आणि शिक्षण मार्गदर्शन</h3>
          <p>अनुभवी सातारकरांकडून विद्यार्थ्यांना मार्गदर्शन. <span class="ph">प्रस्तावित</span></p>
        </article>
        <article class="init">
          <span class="tag">मदत</span>
          <h3>गरजूंसाठी मदतीचा हात</h3>
          <p>आपत्ती किंवा अडचणीच्या वेळी सदस्यांचा पुढाकार. <span class="ph">प्रस्तावित</span></p>
        </article>
      </div>"""


def home():
    pride = [
        ("kaas", "कास पठार", "युनेस्को जागतिक नैसर्गिक वारसा. ऑगस्ट ते ऑक्टोबर, ८५० हून अधिक प्रजातींची फुले, गवत आणि वनस्पती.", True),
        ("fort", "किल्ल्यांचा जिल्हा", "सात किल्ल्यांवरून ‘सातारा’ नाव. अजिंक्यतारा, प्रतापगड, सज्जनगड, वासोटा.", False),
        ("soldier", "सैनिकांचा सातारा", "भारतातील पहिली सैनिक स्कूल (१९६१). अपशिंगे: जवळपास प्रत्येक घरातून सैन्यसेवा.", False),
        ("book", "रयत शिक्षण संस्था", "कर्मवीर भाऊराव पाटील यांनी ४ ऑक्टोबर १९१९ रोजी काले (कराड) येथे स्थापना केली.", False),
        ("lamp", "क्रांतिज्योती सावित्रीबाई फुले", "जन्म ३ जानेवारी १८३१, नायगाव (खंडाळा). स्त्री शिक्षणाच्या प्रणेत्या.", False),
        ("berry", "स्ट्रॉबेरी आणि कंदी पेढे", "महाबळेश्वर स्ट्रॉबेरीला GI मानांकन (२०१०). साताऱ्याचे कंदी पेढे सर्वत्र प्रसिद्ध.", False),
        ("water", "कृष्णा, कोयना आणि कोयना धरण", "कराडला कृष्णा–कोयनेचा प्रीतिसंगम. कोयना जलविद्युत प्रकल्प देशातील सर्वात मोठा पूर्ण झालेला जलविद्युत प्रकल्प.", True),
    ]
    pride_html = "".join(
        f'<article class="pr{" wide" if wide else ""}">{PRIDE_ICONS[k]}<h3>{t}</h3><p>{p}</p></article>'
        for k, t, p, wide in pride
    )
    paths = [
        ("local", "साताऱ्यात राहता?", "आपल्या तालुक्यातील सातारकरांशी जोडले जा, स्थानिक उपक्रमांत सहभागी व्हा.", "join.html#local", "सामील व्हा"),
        ("outside", "साताऱ्याबाहेर राहता?", "पुणे, मुंबई किंवा परदेशात असलात तरी मातीशी नाते कायम ठेवा.", "join.html#outside", "परिवाराशी जोडा"),
        ("help", "मदत करायची आहे?", "तुमचे कौशल्य, वेळ किंवा अनुभव सातारकरांच्या कामी येऊ द्या.", "join.html#help", "स्वयंसेवक व्हा"),
    ]
    paths_html = "".join(
        f'<a class="path" href="{h}">{PATH_ICONS[k]}<h3>{t}</h3><p>{p}</p><span class="go">{g}</span></a>'
        for k, t, p, h, g in paths
    )
    return head("सातारकर कनेक्ट | Satarkar Connect", "सातारकर कनेक्ट: जात – माणुसकी, धर्म – एकता, उद्देश – सातारकरांना जोडणे. A trusted community network for people from Satara district.") + header("index.html") + f"""<main id="main">
  <section class="hero">
    <div class="wrap">
      <h1 class="motto">
        <span class="row"><span class="k">जात –</span> <span class="v">माणुसकी</span></span>
        <span class="row"><span class="k">धर्म –</span> <span class="v">एकता</span></span>
        <span class="row"><span class="k">उद्देश –</span> <span class="v">सातारकरांना जोडणे</span></span>
      </h1>
      <div class="hero-side">
        <p class="tagline">साताऱ्याचा अभिमान.<br>एक विचार, एक परिवार.</p>
        <p class="hero-intro">सातारा जिल्ह्यातील आणि जगभर पसरलेल्या सातारकरांचा एक विश्वासू परिवार. एकता, विश्वास आणि सकारात्मक नेटवर्किंगसाठी.
          <span class="en">A trusted community that connects people from Satara, wherever they live today.</span></p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="join.html">परिवारात सामील व्हा</a>
          <a class="btn btn-ghost" href="rules.html">नियमावली वाचा</a>
        </div>
      </div>
    </div>
    {landscape()}
  </section>

  <section class="pledge" aria-label="आमचे वचन">
    <div class="wrap">
      <blockquote>“आपण फक्त WhatsApp ग्रुप नाही, तर सातारकरांचा एक विश्वासू परिवार उभारत आहोत.”</blockquote>
      <p class="en">We are not just a WhatsApp group. We are building a trusted family of Satarkars, with discipline, respect and cooperation.</p>
    </div>
  </section>

  <section class="section section-alt">
    <div class="wrap">
      <div class="head"><h2>तुमच्यासाठी इथे काय आहे?</h2><p>Choose the path that fits you. Every Satarkar has a place here.</p></div>
      <div class="paths">{paths_html}</div>
    </div>
  </section>

  <section class="section" id="values">
    <div class="wrap">
      <div class="head"><h2>आमची मूल्ये</h2><p>Our values. Every conversation in the group stands on these four.</p></div>
      <div class="values">
        <div class="value"><h3>एकता<span class="en">Unity</span></h3><p>जात, धर्म, राजकारण बाजूला ठेवून फक्त सातारकर म्हणून एकत्र येणे.</p></div>
        <div class="value"><h3>विश्वास<span class="en">Trust</span></h3><p>प्रमाणित माहिती, सुरक्षित वातावरण आणि प्रत्येक सदस्याची गोपनीयता.</p></div>
        <div class="value"><h3>नेटवर्किंग<span class="en">Positive networking</span></h3><p>एकमेकांना मदत, मार्गदर्शन आणि संधी, योग्य वेळी आणि योग्य माध्यमातून.</p></div>
        <div class="value"><h3>आदर<span class="en">Respect</span></h3><p>सभ्य भाषा, प्रत्येक मताचा सन्मान आणि सकारात्मक संवाद.</p></div>
      </div>
    </div>
  </section>

  <section class="section section-alt" id="talukas">
    <div class="wrap">
      <div class="head"><h2>तुमचा तालुका निवडा</h2><p>Eleven talukas, one family. Tap a taluka on the map to see what makes it proud.</p></div>
      <div class="explorer">
        <div>
          <svg id="tk-map" class="map" viewBox="20 30 500 510" role="group" aria-label="सातारा जिल्ह्यातील ११ तालुक्यांचा नकाशा"></svg>
        </div>
        <div>
          <div class="tk-panel" id="tk-panel" aria-live="polite">
            <h3>सातारा</h3><span class="en">Satara taluka</span>
            <ul></ul>
            <p class="src"></p>
          </div>
          <div class="tk-chips" id="tk-chips" aria-label="तालुका निवडा"></div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-dark">
    <div class="wrap">
      <div class="head"><h2>आकड्यांमध्ये सातारा</h2><p>Satara district in numbers. These are facts about our district, not about the group.</p></div>
      <div class="numbers">
        <div class="num"><strong>११</strong><span>तालुके</span><span class="en">talukas</span></div>
        <div class="num"><strong>१०,४८०</strong><span>चौ. किमी क्षेत्रफळ</span><span class="en">km² of land</span></div>
        <div class="num"><strong>३० लाख+</strong><span>लोकसंख्या (जनगणना २०११)</span><span class="en">people, Census 2011</span></div>
        <div class="num"><strong>८५०+</strong><span>कास पठारावरील प्रजाती</span><span class="en">species on Kaas plateau</span></div>
      </div>
      <p class="note">स्रोत: Census of India 2011 (via Wikipedia), Incredible India.</p>
    </div>
  </section>

  <section class="section" id="pride">
    <div class="wrap">
      <div class="head"><h2>साताऱ्याचा अभिमान</h2><p>The pride of Satara: nature, history, service and learning that every Satarkar shares.</p></div>
      <div class="pride">{pride_html}</div>
    </div>
  </section>

  {explore()}

  <section class="section section-alt" id="rules">
    <div class="wrap">
      <div class="head"><h2>हा परिवार कसा चालतो</h2><p>How the group works: a short version of our official rules. They keep the group useful and safe for everyone.</p></div>
      {charter_summary()}
      <div class="callout"><p>सामील होण्यापूर्वी संपूर्ण अधिकृत नियमावली नक्की वाचा. <span class="en">Please read the full official rules before you join.</span></p><a class="btn btn-ghost" href="rules.html">संपूर्ण नियमावली</a></div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="head"><h2>सामील कसे व्हायचे</h2><p>How to join. Three steps, checked by the admin team so the group stays genuine.</p></div>
      <ol class="steps">
        <li><h3>फॉर्म भरा</h3><p>नाव, तालुका आणि WhatsApp नंबर द्या. <span class="en">Fill in the short form.</span></p></li>
        <li><h3>प्रशासन पडताळणी करेल</h3><p>तुमची माहिती तपासून प्रशासन तुम्हाला संपर्क करेल. <span class="en">The admin team verifies your details.</span></p></li>
        <li><h3>परिवारात स्वागत</h3><p>नियमावली स्वीकारल्यानंतर तुम्हाला ग्रुपमध्ये जोडले जाईल. <span class="en">You're added after accepting the rules.</span></p></li>
      </ol>
    </div>
  </section>

  <section class="section section-alt" id="initiatives">
    <div class="wrap">
      <div class="head-row">
        <div class="head"><h2>उपक्रम</h2><p>Initiatives. <span class="ph">Placeholder: replace with real events once the team confirms them.</span></p></div>
        <a class="btn btn-ghost" href="initiatives.html">सर्व उपक्रम</a>
      </div>
      {INITIATIVES}
    </div>
  </section>

  {cta("चला, सातारकरांना जोडूया.", "शिस्त, आदर आणि सहकार्याने हा प्रवास यशस्वी करूया.")}
</main>
""" + FOOTER


def about():
    team = "".join(
        f'<div class="member"><div class="ph-photo">फोटो</div><strong><span class="ph">नाव</span></strong><span>{r}</span></div>'
        for r in ["संस्थापक / अध्यक्ष", "प्रशासक", "प्रशासक", "समन्वयक"]
    )
    return head("आमच्याविषयी | सातारकर कनेक्ट", "सातारकर कनेक्टची कहाणी, उद्देश आणि प्रशासन. About Satarkar Connect.") + header("about.html") + f"""<main id="main">
  {page_hero("आमच्याविषयी", "सातारकरांचा एक विश्वासू परिवार", "आम्ही WhatsApp ग्रुप म्हणून सुरुवात केली. आता सातारकरांना एकमेकांशी, आणि आपल्या मातीशी, जोडणारे एक नेटवर्क उभारत आहोत. <span class=en>Who we are, why we exist and who looks after the group.</span>")}

  <section class="section">
    <div class="wrap split">
      <div class="head" style="margin:0"><h2>आमची कहाणी</h2><p>Our story</p></div>
      <div class="prose">
        <p>सातारकर कनेक्टची सुरुवात एका साध्या विचारातून झाली: जात, धर्म, राजकारण बाजूला ठेवून फक्त ‘सातारकर’ म्हणून एकत्र येणे.</p>
        <p>आज सातारकर पुणे, मुंबई, देशभर आणि परदेशात आहेत. सातारकर कनेक्ट त्या सर्वांना एकत्र आणते, शिस्त, आदर आणि सहकार्याच्या नियमांसह.</p>
        <p><span class="ph">स्थापना वर्ष, पहिला ग्रुप आणि सुरुवातीची कहाणी येथे जोडा.</span></p>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="wrap split">
      <div class="prose">
        <h3 style="margin-top:0">आमचा उद्देश</h3>
        <p>सातारा जिल्ह्यातील आणि जगभरातील सातारकरांना एकमेकांशी जोडणे, एकमेकांना मदत, मार्गदर्शन आणि संधी उपलब्ध करून देणे.</p>
        <h3>आमची दृष्टी</h3>
        <p>प्रत्येक सातारकराला, तो कुठेही असो, एक विश्वासू परिवार मिळावा.</p>
      </div>
      <div class="prose">
        <h3 style="margin-top:0">आमचे ब्रीद</h3>
        <p style="font-family:var(--serif);font-size:1.6rem;line-height:1.4;color:var(--navy)">जात – माणुसकी<br>धर्म – एकता<br>उद्देश – सातारकरांना जोडणे</p>
        <p class="en">Our caste is humanity, our religion is unity, our purpose is to connect Satarkars.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap split">
      <div class="head" style="margin:0"><h2>आपला सातारा</h2><p>A short history of the district we come from.</p></div>
      <ol class="timeline">
        <li><b>इ.स.पू. सुमारे २००</b>कराड (कऱ्हाटक) येथील शिलालेख: जिल्ह्यातील सर्वात जुने ज्ञात ठिकाण.</li>
        <li><b>११७८–११९३</b>शिलाहार राजा भोज दुसरा यांनी साताऱ्याचा किल्ला बांधला.</li>
        <li><b>१६९८</b>सातारा मराठा साम्राज्याची राजधानी झाले.</li>
        <li><b>१७०८</b>छत्रपती शाहू महाराजांचा अजिंक्यताऱ्यावर राज्याभिषेक.</li>
        <li><b>१९१९</b>कर्मवीर भाऊराव पाटील यांनी रयत शिक्षण संस्था सुरू केली.</li>
        <li><b>१९४३–१९४६</b>साताऱ्याचे प्रतिसरकार: ब्रिटिश सत्तेविरुद्ध समांतर सरकार.</li>
        <li><b>१९६१</b>भारतातील पहिली सैनिक स्कूल साताऱ्यात.</li>
      </ol>
    </div>
  </section>

  <section class="section section-alt">
    <div class="wrap">
      <div class="head"><h2>प्रशासन</h2><p>The admin team. Names and photos will be added once the team confirms them. <span class="ph">Placeholder</span></p></div>
      <div class="team">{team}</div>
    </div>
  </section>

  {cta("तुम्हीही या परिवाराचा भाग व्हा.", "सातारकर असणे हीच एकमेव अट.")}
</main>
""" + FOOTER


RULES_FULL = [
    ("no", ICON_NO, "राजकारण, धर्म, जातीयवाद किंवा कोणतीही वादग्रस्त चर्चा पूर्णपणे निषिद्ध.", "Politics, religion, casteism or any controversial discussion is strictly prohibited."),
    ("no", ICON_NO, "Good Morning/Good Night, जोक्स, मीम्स, अनावश्यक फॉरवर्ड, स्टेटस, इमोजी स्पॅम किंवा असंबंधित पोस्ट टाकू नयेत.", "No greetings, jokes, memes, forwards, statuses, emoji spam or unrelated posts."),
    ("no", ICON_NO, "संशयास्पद लिंक, फेक न्यूज किंवा अप्रमाणित माहिती शेअर करू नका.", "Do not share suspicious links, fake news or unverified information."),
    ("warn", ICON_WARN, "ग्रुपमध्ये कोणतेही आर्थिक व्यवहार किंवा पैशांशी संबंधित व्यवहार स्वतःच्या जबाबदारीवरच करा. प्रशासन जबाबदार राहणार नाही.", "Any financial dealings between members are at your own risk. The admins are not responsible."),
    ("no", ICON_NO, "परवानगीशिवाय कोणत्याही सदस्याला Personal Message, Call किंवा Business Promotion करू नका.", "No personal messages, calls or business promotion to any member without permission."),
    ("no", ICON_NO, "व्यवसायाच्या जाहिराती, इतर WhatsApp ग्रुप, Telegram, YouTube किंवा इतर सोशल मीडिया प्लॅटफॉर्मचे प्रमोशन सध्या करू नये. यासाठी स्वतंत्र नियमावली जाहीर केली जाईल.", "No business ads or promotion of other groups or channels for now. Separate rules will be announced."),
    ("yes", ICON_YES, "प्रत्येक सदस्याचा आदर करा. सभ्य भाषा वापरा आणि ग्रुपचे वातावरण सकारात्मक ठेवा.", "Respect every member, use polite language and keep the group positive."),
    ("yes", ICON_YES, "प्रत्येक सदस्याच्या सूचना व संकल्पनांचे स्वागत आहे. मात्र, त्या योग्य वेळी आणि योग्य माध्यमातून मांडाव्यात.", "Suggestions and ideas are welcome, at the right time and through the right channel."),
    ("warn", ICON_WARN, "ग्रुपची शिस्त व सुरक्षितता लक्षात घेऊन नियमांचे उल्लंघन करणाऱ्या सदस्यावर कोणतीही पूर्वसूचना न देता योग्य ती कारवाई करण्यात येईल. प्रशासनाचा निर्णय अंतिम राहील.", "Members who break the rules may face action without notice. The admins' decision is final."),
]


def rules():
    items = "".join(
        f'<li class="{c}"><span class="ic">{i}</span><div><h3>{mr}</h3><p>{en}</p></div></li>' for c, i, mr, en in RULES_FULL
    )
    return head("अधिकृत नियमावली | सातारकर कनेक्ट", "सातारकर कनेक्ट ग्रुपची अधिकृत नियमावली. The official group rules of Satarkar Connect.") + header("rules.html") + f"""<main id="main">
  {page_hero("नियमावली", "अधिकृत ग्रुप नियमावली", "“जात – माणुसकी | धर्म – एकता | उद्देश – सातारकरांना जोडणे.” आपला ग्रुप एकता, विश्वास आणि सकारात्मक नेटवर्किंग या उद्देशाने तयार करण्यात आला आहे. <span class=en>Please follow these rules.</span>")}
  <section class="section">
    <div class="wrap">
      <ul class="rules-full">{items}</ul>
      <div class="callout" style="max-width:52em"><p>आपण फक्त WhatsApp ग्रुप नाही, तर सातारकरांचा एक विश्वासू परिवार उभारत आहोत. चला, शिस्त, आदर आणि सहकार्याने हा प्रवास यशस्वी करूया.</p></div>
    </div>
  </section>
  {cta("नियम मान्य आहेत?", "मग परिवारात तुमचे स्वागत आहे.")}
</main>
""" + FOOTER


def initiatives():
    more = [
        ("उद्योजक नेटवर्क", "सातारकर व्यावसायिकांसाठी स्वतंत्र व्यासपीठ. नियमावलीनुसार यासाठी स्वतंत्र नियम जाहीर केले जातील."),
        ("वारसा भेटी", "कास पठार, किल्ले आणि साताऱ्याच्या इतिहासाची ओळख करून देणाऱ्या सहली."),
        ("विद्यार्थी शिष्यवृत्ती मार्गदर्शन", "शिष्यवृत्ती आणि उच्च शिक्षणाच्या संधींची माहिती."),
    ]
    more_html = "".join(
        f'<article class="init"><span class="tag">कल्पना</span><h3>{t}</h3><p>{p} <span class="ph">प्रस्तावित</span></p></article>' for t, p in more
    )
    return head("उपक्रम | सातारकर कनेक्ट", "सातारकर कनेक्टचे उपक्रम. Initiatives by Satarkar Connect.") + header("initiatives.html") + f"""<main id="main">
  {page_hero("उपक्रम", "एकत्र येऊन, एकमेकांसाठी", "मेळावे, मार्गदर्शन आणि मदत. सदस्यांच्या कल्पनांतून उभे राहणारे उपक्रम. <span class=en>Every initiative below is a proposal until the admin team confirms it.</span>")}
  <section class="section">
    <div class="wrap">
      <div class="head"><h2>पहिले उपक्रम</h2><p>First initiatives. <span class="ph">Replace with real events, dates and photos.</span></p></div>
      {INITIATIVES}
    </div>
  </section>
  <section class="section section-alt">
    <div class="wrap">
      <div class="head"><h2>पुढील कल्पना</h2><p>More ideas members can help shape.</p></div>
      <div class="initiatives">{more_html}</div>
    </div>
  </section>
  {cta("तुमची कल्पना आहे?", "उपक्रम सुचवा किंवा स्वयंसेवक म्हणून सहभागी व्हा.", "join.html#help", "स्वयंसेवक व्हा")}
</main>
""" + FOOTER


TALUKA_OPTIONS = "".join(f"<option>{t}</option>" for t in ["सातारा", "कराड", "वाई", "महाबळेश्वर", "जावळी", "कोरेगाव", "खंडाळा", "फलटण", "माण", "खटाव", "पाटण"])


def join():
    return head("सामील व्हा | सातारकर कनेक्ट", "सातारकर कनेक्ट परिवारात सामील होण्यासाठी विनंती पाठवा. Request to join Satarkar Connect.") + header("join.html") + f"""<main id="main">
  {page_hero("सामील व्हा", "परिवारात सामील व्हा", "फॉर्म भरा, प्रशासन पडताळणी करेल आणि नियमावली स्वीकारल्यानंतर तुम्हाला ग्रुपमध्ये जोडले जाईल. <span class=en>Three steps, checked by the admin team.</span>")}
  <section class="section section-alt">
    <div class="wrap split">
      <div>
        <div class="head"><h2>सामील होण्यापूर्वी</h2><p>Before you join</p></div>
        <ol class="steps vert">
          <li><h3>फॉर्म भरा</h3><p>नाव, तालुका आणि WhatsApp नंबर.</p></li>
          <li><h3>प्रशासन पडताळणी करेल</h3><p>तुमची माहिती तपासून प्रशासन संपर्क करेल.</p></li>
          <li><h3>परिवारात स्वागत</h3><p>नियमावली स्वीकारल्यानंतर ग्रुपमध्ये प्रवेश.</p></li>
        </ol>
        <div class="callout"><p>तुमची माहिती फक्त पडताळणीसाठी वापरली जाईल आणि कोणालाही दिली जाणार नाही.</p></div>
      </div>
      <form class="form" novalidate aria-label="सदस्यत्व फॉर्म">
        <fieldset>
          <legend>तुम्ही कोण आहात?</legend>
          <div class="radios">
            <label><input type="radio" name="path" value="local" checked> साताऱ्यात राहतो</label>
            <label><input type="radio" name="path" value="outside"> साताऱ्याबाहेर</label>
            <label><input type="radio" name="path" value="help"> स्वयंसेवक</label>
          </div>
        </fieldset>
        <label>पूर्ण नाव<input type="text" name="name" autocomplete="name" required></label>
        <div class="two">
          <label>WhatsApp नंबर<input type="tel" name="phone" autocomplete="tel" inputmode="tel" required></label>
          <label>ईमेल (ऐच्छिक)<input type="email" name="email" autocomplete="email"></label>
        </div>
        <div class="two">
          <label>मूळ तालुका<select name="taluka" required><option value="">निवडा</option>{TALUKA_OPTIONS}</select></label>
          <label>सध्याचे शहर<input type="text" name="city" autocomplete="address-level2"></label>
        </div>
        <label>व्यवसाय / क्षेत्र (ऐच्छिक)<input type="text" name="work"></label>
        <label class="consent"><input type="checkbox" required> मी सातारकर कनेक्टची <a href="rules.html">नियमावली</a> वाचली आहे आणि ती पाळण्यास तयार आहे.</label>
        <button class="btn btn-primary" type="submit">सामील होण्याची विनंती पाठवा</button>
        <p class="done" tabindex="-1">धन्यवाद! हा नमुना फॉर्म आहे. वेबसाइटवर ही विनंती प्रशासनाकडे पोहोचेल.</p>
        <p class="form-note">In WordPress this becomes a WPForms form that emails the admin team.</p>
      </form>
    </div>
  </section>
</main>
""" + FOOTER


FAQ = [
    ("कोण सामील होऊ शकते?", "सातारा जिल्ह्याशी नाते असलेला कोणताही सातारकर, तो कुठेही राहत असो."),
    ("सदस्यत्व शुल्क आहे का?", '<span class="ph">प्रशासनाकडून निश्चित करायचे आहे.</span>'),
    ("मी माझ्या व्यवसायाची जाहिरात करू शकतो का?", "सध्या नाही. व्यवसाय प्रमोशनसाठी स्वतंत्र नियमावली जाहीर केली जाईल."),
    ("मी दुसऱ्या सदस्याला थेट मेसेज करू शकतो का?", "फक्त त्या सदस्याच्या परवानगीने. परवानगीशिवाय Personal Message, Call किंवा Business Promotion नाही."),
    ("सदस्यांमधील पैशांच्या व्यवहारांची जबाबदारी कोणाची?", "असे व्यवहार स्वतःच्या जबाबदारीवरच करावेत. प्रशासन जबाबदार राहणार नाही."),
    ("सूचना कशी द्यावी?", "प्रत्येक सूचनेचे स्वागत आहे. खालील फॉर्मद्वारे किंवा योग्य वेळी, योग्य माध्यमातून मांडावी."),
]


def contact():
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    return head("संपर्क | सातारकर कनेक्ट", "सातारकर कनेक्टशी संपर्क साधा. Contact Satarkar Connect.") + header("contact.html") + f"""<main id="main">
  {page_hero("संपर्क", "आमच्याशी बोला", "प्रश्न, सूचना किंवा उपक्रमाची कल्पना? आम्हाला लिहा. <span class=en>Questions, ideas or feedback. We read every message.</span>")}
  <section class="section">
    <div class="wrap split">
      <div>
        <div class="head"><h2>संपर्क माहिती</h2><p>Contact details</p></div>
        <ul class="rule-list">
          <li>{ICON_YES}<div><strong>ईमेल</strong><span class="ph">info@ येथे जोडा</span></div></li>
          <li>{ICON_YES}<div><strong>WhatsApp</strong><span class="ph">नंबर येथे जोडा</span></div></li>
          <li>{ICON_YES}<div><strong>पत्ता</strong><span class="ph">कार्यालय असल्यास</span></div></li>
        </ul>
      </div>
      <form class="form" novalidate aria-label="संपर्क फॉर्म">
        <label>नाव<input type="text" name="name" autocomplete="name" required></label>
        <div class="two">
          <label>WhatsApp नंबर<input type="tel" name="phone" autocomplete="tel" required></label>
          <label>ईमेल<input type="email" name="email" autocomplete="email"></label>
        </div>
        <label>विषय<select name="topic"><option>प्रश्न</option><option>सूचना</option><option>उपक्रमाची कल्पना</option><option>इतर</option></select></label>
        <label>संदेश<textarea name="message" required></textarea></label>
        <button class="btn btn-primary" type="submit">संदेश पाठवा</button>
        <p class="done" tabindex="-1">धन्यवाद! हा नमुना फॉर्म आहे. वेबसाइटवर तुमचा संदेश प्रशासनाकडे पोहोचेल.</p>
      </form>
    </div>
  </section>
  <section class="section section-alt">
    <div class="wrap">
      <div class="head"><h2>नेहमीचे प्रश्न</h2><p>Frequently asked questions, answered from our official rules.</p></div>
      <div class="faq">{faq}</div>
    </div>
  </section>
</main>
""" + FOOTER


SITE = "https://trusty-aquamarine-turkey-51.hostingersite.com"
POST_IDS = {"district": 145, "satara": 146, "karad": 147, "wai": 148, "mahabaleshwar": 149, "phaltan": 150,
            "man": 151, "khatav": 152, "koregaon": 153, "patan": 154, "jaoli": 155, "khandala": 156}


def darshan_links():
    return {k: f"{SITE}/?p={v}" for k, v in POST_IDS.items()}


def darshan():
    body = dz.hub_body(darshan_links()).replace('href="/"', 'href="index.html"')
    return head("जिल्हा व तालुके | सातारकर कनेक्ट", "सातारा जिल्हा आणि ११ तालुक्यांची ओळख: इतिहास, निसर्ग, किल्ले आणि पाहण्यासारखी ठिकाणे.") + header("darshan.html") + f"""<main id="main">
{body}
</main>
""" + FOOTER


PAGES = {
    "index.html": home,
    "about.html": about,
    "rules.html": rules,
    "initiatives.html": initiatives,
    "join.html": join,
    "contact.html": contact,
    "darshan.html": darshan,
}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        (OUT / name).write_text(fn(), encoding="utf-8")
        print("wrote", name)
