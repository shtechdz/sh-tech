"""Generate the SH-TECH static site into the repository root.

    python3 _generator/build.py            # build into the repo root (what GitHub Pages serves)
    python3 _generator/build.py /tmp/out   # build somewhere else (for testing)

French pages live at the root, English in /en/, Arabic in /ar/.
Only files this script generates are deleted and rewritten; README, .github, _generator are never touched.
"""
import os, shutil, sys, hashlib, datetime, json
sys.path.insert(0, os.path.dirname(__file__))
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from content import common as C
from content.fr import L as FR
from content.en import L as EN
from content.ar import L as AR

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..'))

LANGS = [FR, EN, AR]
DIRS = {'fr': '', 'en': 'en/', 'ar': 'ar/'}

for L in LANGS:  # defaults
    L.setdefault('h1', None)

env = Environment(loader=FileSystemLoader(os.path.join(HERE, 'templates')), autoescape=True,
                  undefined=StrictUndefined, trim_blocks=False, lstrip_blocks=False)

ver = hashlib.md5(open(os.path.join(HERE, 'assets/style.css'), 'rb').read() +
                  open(os.path.join(HERE, 'assets/app.js'), 'rb').read()).hexdigest()[:8]

def url(code, page):
    p = '' if page == 'index.html' else page
    return C.BASE_URL + DIRS[code] + p

def alternates(cur, page):
    root = '' if cur['code'] == 'fr' else '../'
    res = []
    for L in LANGS:
        href = root + DIRS[L['code']] + page
        if href.endswith('index.html'):
            href = href[:-len('index.html')] or './'
        if L['code'] == 'fr' and cur['code'] != 'fr' and page == 'index.html':
            href = '../index.html?lang=fr'
        res.append({'code': L['code'], 'short': L['short'], 'url': url(L['code'], page), 'href': href})
    return res

def org(L, page):
    return {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": C.BASE_URL + "#business",
            "name": "SH-TECH", "alternateName": "SH-TECH Network & IT Services", "slogan": "Connect. Secure. Maintain.",
            "url": url(L['code'], page), "image": C.BASE_URL + "og-image.jpg", "logo": C.BASE_URL + "apple-touch-icon.png",
            "telephone": C.PHONE_INTL, "email": C.EMAIL, "inLanguage": L['code'],
            "areaServed": {"@type": "Country", "name": "Algeria"},
            "founder": {"@type": "Person", "name": "Habib Salhi", "jobTitle": L['role']},
            "sameAs": [C.FACEBOOK, C.INSTAGRAM, C.TELEGRAM],
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": "SH-TECH", "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": L['D'][k]['title'],
                 "url": url(L['code'], C.SLUGS[k] + '.html')}} for k in C.KEYS]}}

def faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def crumbs(L, k):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": L['home'], "item": url(L['code'], 'index.html')},
        {"@type": "ListItem", "position": 2, "name": L['nav']['services'], "item": url(L['code'], 'services.html')},
        {"@type": "ListItem", "position": 3, "name": L['D'][k]['title'], "item": url(L['code'], C.SLUGS[k] + '.html')}]}

def render(tpl, L, page, **kw):
    ctx = dict(L=L, C=C, icon=C.icon, root='' if L['code'] == 'fr' else '../', ver=ver,
               canonical=url(L['code'], page), alternates=alternates(L, page))
    ctx.setdefault('fab_text', '')
    ctx.update(kw)
    html = env.get_template(tpl).render(**ctx)
    path = os.path.join(OUT, DIRS[L['code']], page)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(html)
    return path

# ---- clean previous output (generated files only) ----
GENERATED_DIRS = ['en', 'ar', 'assets']
ROOT_PAGES = ['index.html', 'services.html'] + [C.SLUGS[k] + '.html' for k in C.KEYS]
STATIC = sorted(os.listdir(os.path.join(HERE, 'static')))
os.makedirs(OUT, exist_ok=True)
for d in GENERATED_DIRS:
    shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
for f in ROOT_PAGES + STATIC + ['sitemap.xml', 'site.webmanifest']:
    p = os.path.join(OUT, f)
    if os.path.isfile(p):
        os.remove(p)
pages = []
for L in LANGS:
    render('card.html', L, 'index.html', ld=[org(L, 'index.html')]); pages.append((L['code'], 'index.html'))
    render('site.html', L, 'services.html', ld=[org(L, 'services.html'), faq(L['faq'])]); pages.append((L['code'], 'services.html'))
    for k in C.KEYS:
        D = L['D'][k]; page = C.SLUGS[k] + '.html'
        svc = {"@context": "https://schema.org", "@type": "Service", "name": D['title'], "description": D['meta'],
               "serviceType": D['alt'], "areaServed": {"@type": "Country", "name": "Algeria"},
               "provider": {"@id": C.BASE_URL + "#business", "@type": "ProfessionalService", "name": "SH-TECH", "telephone": C.PHONE_INTL},
               "url": url(L['code'], page), "inLanguage": L['code']}
        render('domain.html', L, page, k=k, ld=[svc, faq(D['faq']), crumbs(L, k)], fab_text=L['wa_direct'] + D['title'])
        pages.append((L['code'], page))

# static files
shutil.copytree(os.path.join(HERE, 'assets'), os.path.join(OUT, 'assets'))
for f in STATIC:
    shutil.copy(os.path.join(HERE, 'static', f), OUT)

# sitemap with hreflang
xs = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for code, page in pages:
    xs.append('  <url><loc>%s</loc><lastmod>%s</lastmod>' % (url(code, page), C.UPDATED))
    for L in LANGS:
        xs.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (L['code'], url(L['code'], page)))
    xs.append('  </url>')
xs.append('</urlset>')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('\n'.join(xs) + '\n')

# web app manifest ("add to home screen" from the QR card)
json.dump({"name": "SH-TECH – Network & IT Services", "short_name": "SH-TECH", "start_url": "./", "scope": "./",
           "display": "standalone", "background_color": "#071a33", "theme_color": "#071a33",
           "icons": [{"src": "apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}]},
          open(os.path.join(OUT, 'site.webmanifest'), 'w'), ensure_ascii=False, indent=1)
print('built', len(pages), 'pages into', OUT)
