"""Static checks for the built SH-TECH site.

    python3 _generator/check.py          # check the repo root
    python3 _generator/check.py /tmp/out # check another build

Fails (exit code 1) on: broken internal links or anchors, duplicate ids, images without alt,
pages without exactly one <h1>, invalid JSON-LD, missing hreflang alternates, target=_blank without rel=noopener,
duplicate <title>, missing required files.
"""
import os, re, sys, json, html
from html.parser import HTMLParser

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..'))
SKIP_DIRS = {'.git', '_generator', '.github', 'node_modules'}
REQUIRED = ['index.html', 'services.html', 'en/index.html', 'ar/index.html', 'assets/style.css', 'assets/app.js',
            'assets/logo.jpg', 'SH-TECH.vcf', 'og-image.jpg', 'apple-touch-icon.png', 'sitemap.xml', '404.html',
            'site.webmanifest']
problems = []


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.h1 = [], [], 0
        self.noalt = self.blank = 0
        self.hreflang = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag == 'h1': self.h1 += 1
        if tag == 'img' and 'alt' not in a: self.noalt += 1
        if tag == 'a' and a.get('target') == '_blank' and 'noopener' not in (a.get('rel') or ''): self.blank += 1
        if tag == 'link' and a.get('rel') == 'alternate' and a.get('hreflang'): self.hreflang.add(a['hreflang'])
        if tag == 'link':  # local assets only (skip canonical/alternate absolute URLs and preconnects)
            if a.get('rel') in ('stylesheet', 'icon', 'apple-touch-icon', 'manifest') and a.get('href'):
                self.links.append(a['href'])
            return
        for k in ('href', 'src'):
            if a.get(k): self.links.append(a[k])


pages = {}
for dp, dn, fs in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP_DIRS]
    for f in fs:
        if f.endswith('.html'):
            p = os.path.join(dp, f)
            src = open(p, encoding='utf-8').read()
            pg = Page(); pg.feed(src); pg.src = src
            pages[p] = pg

for r in REQUIRED:
    if not os.path.exists(os.path.join(ROOT, r)): problems.append('missing required file: ' + r)

titles = {}
for p, pg in pages.items():
    rel = os.path.relpath(p, ROOT)
    is404 = rel == '404.html'
    dup = sorted({i for i in pg.ids if pg.ids.count(i) > 1})
    if dup: problems.append(f'{rel}: duplicate ids {dup}')
    if pg.h1 != 1: problems.append(f'{rel}: {pg.h1} <h1> (expected 1)')
    if pg.noalt: problems.append(f'{rel}: {pg.noalt} <img> without alt')
    if pg.blank: problems.append(f'{rel}: {pg.blank} target=_blank links without rel=noopener')
    m = re.search(r'<title>(.*?)</title>', pg.src, re.S)
    if not m: problems.append(f'{rel}: no <title>')
    else: titles.setdefault(m.group(1).strip(), []).append(rel)
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', pg.src, re.S):
        try: json.loads(block)
        except Exception as e: problems.append(f'{rel}: invalid JSON-LD ({e})')
    if not is404 and not {'fr', 'en', 'ar', 'x-default'} <= pg.hreflang:
        problems.append(f'{rel}: hreflang alternates incomplete {sorted(pg.hreflang)}')
    for h in pg.links:
        h = html.unescape(h)
        if re.match(r'(https?:|mailto:|tel:|data:|//)', h): continue
        if is404 and h.startswith('/sh-tech/'): continue  # absolute link, valid on GitHub Pages
        path, _, frag = h.partition('#'); path = path.split('?')[0]
        tgt = os.path.normpath(os.path.join(os.path.dirname(p), path)) if path else p
        if os.path.isdir(tgt): tgt = os.path.join(tgt, 'index.html')
        if not os.path.exists(tgt): problems.append(f'{rel}: broken link {h}'); continue
        if frag and tgt in pages and frag not in pages[tgt].ids: problems.append(f'{rel}: missing anchor {h}')

for t, ps in titles.items():
    if len(ps) > 1: problems.append(f'duplicate <title> on {ps}')

print(f'checked {len(pages)} pages in {ROOT}')
for pr in problems: print('  ✗', pr)
print('OK' if not problems else f'{len(problems)} problem(s)')
sys.exit(1 if problems else 0)
