"""'सातारा दर्शन' (Explore Satara): themed attractions with optimised photos.

Facts verified 2026-12-15 against Wikipedia (Pratapgad, Ajinkyatara, Thoseghar Waterfalls,
Koyna Wildlife Sanctuary, Sahyadri Tiger Reserve) and earlier district research.
Photos: Wikimedia Commons, CC BY-SA 4.0, converted to WebP (480w and 960w) and hosted on the site.
"""

IMG_BASE = "https://trusty-aquamarine-turkey-51.hostingersite.com/wp-content/uploads/2026/12/"

THEMES = [
    ("all", "सर्व"),
    ("fort", "किल्ले"),
    ("nature", "निसर्ग"),
    ("adventure", "साहस"),
    ("wild", "जंगल व वन्यजीव"),
    ("water", "धबधबे व जलाशय"),
]

# slug, themes, title (mr), title (en), facts (mr), tip/en line, width, height (of the 960 version), photo credit
FEATURE = dict(
    slug="vasota", themes="fort adventure wild water", w=960, h=484,
    mr="वासोटा", en="Vasota: the fort you reach by boat",
    kicker="अद्वितीय · Only in Satara",
    lead="साताऱ्यातील असा किल्ला जिथे रस्ता नाही. बामणोलीहून शिवसागर जलाशयातून होडीने प्रवास, मग कोयना अभयारण्यातील घनदाट जंगलातून ट्रेक.",
    facts=["उंची सुमारे १,१२० मीटर", "कोयना वन्यजीव अभयारण्याच्या आत", "वन विभागाची पूर्वपरवानगी आवश्यक"],
    en_line="Ferry from Bamnoli across the Shivsagar reservoir, then a forest trek inside Koyna Wildlife Sanctuary. Forest department permission is required.",
    credit=("Ccmarathe", "https://commons.wikimedia.org/wiki/File:Vasota.jpg"),
)

CARDS = [
    dict(slug="kaas", themes="nature", w=960, h=640, mr="कास पठार", en="Kaas plateau",
         tag="निसर्ग", fact="युनेस्को जागतिक नैसर्गिक वारसा. ८५० हून अधिक प्रजाती; ऑगस्ट ते ऑक्टोबर फुलांचा बहर.",
         en_line="UNESCO natural heritage. Book ahead in bloom season.",
         credit=("Sheetal Kulkarni", "https://commons.wikimedia.org/wiki/File:Kaas_plateau_flowers_1.jpg")),
    dict(slug="pratapgad", themes="fort adventure", w=960, h=638, mr="प्रतापगड", en="Pratapgad",
         tag="किल्ले", fact="१६५६ मध्ये बांधलेला. १० नोव्हेंबर १६५९ च्या प्रतापगडच्या लढाईचा साक्षीदार. महाबळेश्वरपासून सुमारे २४ किमी.",
         en_line="Built 1656; site of the Battle of Pratapgad, 1659.",
         credit=("Neeraj Rane", "https://commons.wikimedia.org/wiki/File:Pratapgad_The_Fort_of_Valour.jpg")),
    dict(slug="thoseghar", themes="water nature", w=960, h=540, mr="ठोसेघर धबधबा", en="Thoseghar waterfalls",
         tag="धबधबे", fact="सातारा शहरापासून सुमारे २० किमी. सर्वात उंच धार सुमारे २०० मीटर. जुलै ते नोव्हेंबर उत्तम.",
         en_line="Best July to November. Do not go down into the valley in heavy rain.",
         credit=("Bairagi17", "https://commons.wikimedia.org/wiki/File:ThosegharWaterfallsSatara.jpg")),
    dict(slug="ajinkyatara", themes="fort", w=960, h=720, mr="अजिंक्यतारा", en="Ajinkyatara",
         tag="किल्ले", fact="सातारा शहरावर लक्ष ठेवणारा किल्ला. महाराणी ताराबाईंनी याला 'अजिंक्यतारा' हे नाव दिले.",
         en_line="The fort above Satara city: 'the invincible star'.",
         credit=("Phadke09", "https://commons.wikimedia.org/wiki/File:Ajinkyatara_Fort_Satara.jpg")),
    dict(slug="sahyadri-tiger-reserve", themes="wild nature adventure", w=960, h=540, mr="सह्याद्री व्याघ्र प्रकल्प", en="Sahyadri Tiger Reserve",
         tag="जंगल व वन्यजीव", fact="कोयना अभयारण्य आणि चांदोली राष्ट्रीय उद्यान मिळून २००८ मध्ये घोषित. सुमारे १,१६६ चौ. किमी जंगल.",
         en_line="Koyna sanctuary is part of the Western Ghats UNESCO site.",
         credit=("Suwarna tandale", "https://commons.wikimedia.org/wiki/File:View_from_vasota_fort.jpg")),
    dict(slug="shivsagar", themes="water adventure", w=960, h=720, mr="शिवसागर जलाशय", en="Shivsagar lake, Tapola and Bamnoli",
         tag="जलाशय", fact="कोयना धरणामुळे तयार झालेला विशाल जलाशय. तापोळा आणि बामणोली येथे नौकाविहार व कॅम्पिंग; वासोट्याचे प्रवेशद्वार.",
         en_line="Boating and lakeside camps on the Koyna reservoir; the gateway to Vasota.",
         credit=("Ameymodak", "https://commons.wikimedia.org/wiki/File:Shivasagar.jpg")),
]


def img(slug, w, h, alt, sizes, eager=False):
    src = f"{IMG_BASE}sc-explore-{slug}"
    load = 'loading="lazy"'
    return (f'<img src="{src}-960.webp" srcset="{src}-480.webp 480w, {src}-960.webp 960w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{alt}" {load} decoding="async">')


def explore():
    chips = "".join(
        f'<button type="button" class="ex-chip" data-theme="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>'
        for k, v in THEMES)
    f = FEATURE
    feat = f"""<article class="ex-feature" data-themes="{f['themes']}">
        <figure class="ex-media">{img(f['slug'], f['w'], f['h'], 'शिवसागर जलाशयाच्या काठावरील वासोटा किल्ल्याचा डोंगर', '(max-width:1000px) 100vw, 640px')}</figure>
        <div class="ex-body">
          <p class="ex-kicker">{f['kicker']}</p>
          <h3>{f['mr']}</h3><p class="en">{f['en']}</p>
          <p>{f['lead']}</p>
          <ul class="ex-facts">{''.join(f'<li>{x}</li>' for x in f['facts'])}</ul>
          <p class="en">{f['en_line']}</p>
        </div>
      </article>"""
    cards = "".join(f"""<article class="ex-card" data-themes="{c['themes']}">
        <figure class="ex-media">{img(c['slug'], c['w'], c['h'], c['mr'] + ' (' + c['en'] + ')', '(max-width:600px) 100vw, (max-width:1000px) 50vw, 380px')}<span class="ex-tag">{c['tag']}</span></figure>
        <div class="ex-body"><h3>{c['mr']}</h3><p class="en">{c['en']}</p><p>{c['fact']}</p><p class="en">{c['en_line']}</p></div>
      </article>""" for c in CARDS)
    credits = ", ".join(
        f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in [FEATURE["credit"]] + [c["credit"] for c in CARDS])
    return f"""<section class="section section-dark" id="explore">
    <div class="wrap">
      <div class="head"><h2>सातारा दर्शन</h2><p>Explore Satara by theme: forts, nature, adventure, forests and waterfalls.</p></div>
      <div class="ex-chips" role="group" aria-label="विषयानुसार निवडा">{chips}</div>
      {feat}
      <div class="ex-grid">{cards}</div>
      <p class="ex-empty" hidden>या विषयात अजून ठिकाणे नाहीत.</p>
      <p class="ex-all"><a class="btn btn-primary" href="darshan.html">जिल्हा व ११ तालुके सविस्तर पाहा</a></p>
      <p class="note">फोटो: Wikimedia Commons, CC BY-SA 4.0 ({credits}). माहिती: Wikipedia, Incredible India. भेट देण्यापूर्वी वेळा आणि परवानग्या तपासा.</p>
    </div>
  </section>"""
