import json, re, sys
from pathlib import Path
SRC = Path(__file__).resolve().parent.parent
IDS = {'index':11,'about':12,'rules':13,'initiatives':14,'join':15,'contact':16}
LINK_IDS = dict(IDS, darshan=144)  # 144 = district & taluka hub (REST page, not Elementor)
LOGO192 = 'https://trusty-aquamarine-turkey-51.hostingersite.com/wp-content/uploads/2026/12/satarkar-connect-logo-192.png'

def fix(h):
    def rep(m):
        name, frag = m.group(1), m.group(2) or ''
        return f'href="/?page_id={LINK_IDS[name]}{frag}"'
    h = re.sub(r'href="(\w+)\.html(#[\w-]+)?"', rep, h)
    h = h.replace('src="assets/logo-192.png"', f'src="{LOGO192}"')
    assert 'assets/' not in h, h[:200]
    return h

def sections(main):
    # split top-level <section ...>...</section> blocks
    out, i = [], 0
    for m in re.finditer(r'<section\b', main):
        pass
    depth = 0; start = None
    for m in re.finditer(r'<(/?)section\b[^>]*>', main):
        if not m.group(1):
            if depth == 0: start = m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0: out.append(main[start:m.end()])
    return out

data = {'pages': {}}
for name in IDS:
    s = (SRC / f'{name}.html').read_text()
    if name == 'index':
        data['header'] = fix(s[s.index('<a class="skip"'):s.index('<main')])
        f = s[s.index('<footer'):s.index('</footer>') + 9]
        data['footer'] = fix(f)
    main = s[s.index('<main id="main">') + 16:s.index('</main>')]
    secs = [fix(x) for x in sections(main)]
    assert ''.join(secs).count('<section') == main.count('<section')
    data['pages'][IDS[name]] = secs
    # header active state differs per page; store per-page header
    data.setdefault('headers', {})[IDS[name]] = fix(s[s.index('<a class="skip"'):s.index('<main')])

css = (SRC / 'assets/style.css').read_text()
css = css.replace('*{box-sizing:border-box;margin:0;padding:0;min-width:0}',
    ':where(.sc,.sc *,.sc *::before,.sc *::after){box-sizing:border-box;margin:0;padding:0;min-width:0}')
css = css.replace(':where(.sc,.sc *,.sc *::before,.sc *::after){box-sizing:border-box;margin:0;padding:0;min-width:0}',
    ':where(.sc,.sc *,.sc *::before,.sc *::after){box-sizing:border-box;margin:0;padding:0;min-width:0}\n'
    '/* beat theme element margins (same specificity, later in cascade) */\n'
    ':where(.sc) :is(ul,ol,li,p,h1,h2,h3,h4,h5,h6,blockquote,figure,dl,dd,form,fieldset,legend,address,table,pre,hr){margin:0;padding:0}\n'
    ':where(.sc) :is(h1,h2,h3,h4,h5,h6,blockquote,p,li,label,legend,small,strong,em,b){color:inherit}\n'
    ':where(.sc) :is(input,select,textarea,button){font-family:inherit}')
css = css.replace('img,svg{display:block;max-width:100%}', ':where(.sc) :is(img,svg){display:block;max-width:100%}')
css = css.replace('a{color:inherit}', ':where(.sc) a{color:inherit}')
css += '''
/* Elementor container reset: each section sits in a full-width container with class "sc" */
.e-con.sc{--padding-top:0px;--padding-bottom:0px;--padding-left:0px;--padding-right:0px;--gap:0px;--row-gap:0px;--column-gap:0px;--margin-top:0px;--margin-bottom:0px;padding:0;gap:0}
.e-con.sc>.elementor-widget{width:100%}
.sc .elementor-widget-container{margin:0;padding:0}
.sc-header{position:sticky;top:0;z-index:50}
body.admin-bar .sc-header{top:32px}
@media (max-width:782px){body.admin-bar .sc-header{top:46px}}
@media (max-width:600px){body.admin-bar .sc-header{top:0}}
/* Theme scroll-to-top button in brand colours */
#ast-scroll-top{background:var(--red);color:#fff;border-radius:50%;width:44px;height:44px;line-height:44px}
#ast-scroll-top:hover{background:var(--ink)}
'''
data['css'] = css
data['js'] = (SRC / 'assets/site.js').read_text()
# District & taluka guide: hub page + one post per place, stored as raw HTML (Elementor Canvas template)
sys.path.insert(0, str(SRC / 'src'))
import darshan as dz
from build import POST_IDS
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anek+Devanagari:wght@400;500;600;700&family=Tiro+Devanagari+Marathi&display=swap">'
links = {k: f'/?p={v}' for k, v in POST_IDS.items()}
hub_link = f'/?page_id={LINK_IDS["darshan"]}'
dh = (SRC / 'darshan.html').read_text()
dheader = fix(dh[dh.index('<a class="skip"'):dh.index('<main')])
def wrap(body):
    return ('<!-- wp:html -->\n' + FONTS + f'<div class="sc sc-header">{dheader}</div><main id="main" class="sc">{body}</main>'
            f'<div class="sc sc-footer">{data["footer"]}<script>{data["js"]}</script></div>\n<!-- /wp:html -->')
data['darshan'] = {'hub': {'id': LINK_IDS['darshan'], 'title': 'जिल्हा व तालुके', 'html': wrap(dz.hub_body(links))},
                   'posts': {POST_IDS[p['key']]: {'title': p['name'] if p['key'] == 'district' else f"{p['name']} तालुका",
                                                  'excerpt': p['teaser'], 'html': wrap(dz.post_body(p, links, hub_link))}
                             for p in dz.PLACES}}
out = Path(sys.argv[1]); out.write_text(json.dumps(data, ensure_ascii=False))
print({k: len(v) for k, v in data['pages'].items()}, len(css))
