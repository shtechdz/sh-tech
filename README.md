# SH-TECH – Network & IT Services

Website of **SH-TECH** (Habib Salhi, network & security engineer, registered auto-entrepreneur, Algeria).
Trilingual: French, English, Arabic (right-to-left).

| | URL |
|---|---|
| QR business card | https://shtechdz.github.io/sh-tech/ |
| Full website | https://shtechdz.github.io/sh-tech/services.html |
| English / Arabic | `/en/` · `/ar/` |

The QR code points to the root URL. The card opens in the language the visitor chose last time (`?lang=fr` forces French).

## Repository layout

```
index.html                QR business card (FR)
services.html             full website (FR)
reseaux.html … telecom.html   one page per service domain (FR)
en/  ar/                  same pages in English and Arabic
assets/                   style.css, app.js, logo.jpg, favicon.png (shared)
SH-TECH.vcf               "Save contact" file
og-image.jpg              link preview image (WhatsApp, Facebook…)
sitemap.xml  site.webmanifest  404.html  apple-touch-icon.png

_generator/               source of every page above (not published)
  content/common.py       phone, e-mail, links, ANAE number, icons
  content/fr.py en.py ar.py   all texts, one file per language
  templates/              page layouts (Jinja2)
  assets/  static/        files copied as-is into the site
  build.py                generates the site
  check.py                tests (links, anchors, SEO tags, JSON-LD…)
.github/workflows/check.yml   runs build + tests on every push
```

**Do not edit the generated `.html` files by hand**: change `_generator/` and rebuild.

## Edit and publish

```bash
pip install jinja2
# edit a text in _generator/content/fr.py (and en.py / ar.py)
python3 _generator/build.py      # rebuild the 24 pages
python3 _generator/check.py      # run the checks
git add -A && git commit -m "Update texts" && git push
```

GitHub Pages publishes `main` automatically within a minute or two. The **Check website** workflow fails if the pages were not rebuilt or a link is broken.

## Content rules

- Only real business facts: no invented prices, certificates, brands or customer reviews.
- Photos of real work and genuine reviews can be added later (placeholders are noted in `templates/site.html`).
- Change `UPDATED` in `content/common.py` when the content changes (used in `sitemap.xml`).
