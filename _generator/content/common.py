"""Shared facts and icons. Only real business details from the brief."""

BASE_URL = "https://shtechdz.github.io/sh-tech/"
PHONE = "213797539054"
PHONE_INTL = "+213797539054"
PHONE_DISPLAY = "+213 797 539 054"
EMAIL = "s.h.techdz@gmail.com"
FACEBOOK = "https://www.facebook.com/shtechdz/"
INSTAGRAM = "https://www.instagram.com/s.h.techdz/"
TELEGRAM = "https://t.me/shtechdz"
AE_ID = "108907040087524658"
ANAE = "https://anae.dz/id/YrE7s7VuCdYnu4turRuF"
YEAR = "2026"
UPDATED = "2026-12-14"   # date shown to Google in sitemap.xml: change it when you edit the content

# Order of the six domains everywhere on the site
KEYS = ["net", "sec", "sup", "ins", "mon", "tel"]
SLUGS = {"net": "reseaux", "sec": "securite", "sup": "support",
         "ins": "installation", "mon": "supervision", "tel": "telecom"}

_S = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'


def svg(paths, w="1.9"):
    return f'<svg {_S.format(w=w)}>{paths}</svg>'


ICON_PATHS = {
    # domains
    "net": '<circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="19" r="2.2"/><circle cx="19" cy="19" r="2.2"/><path d="M12 7.2v4.3M12 11.5 6 17M12 11.5 18 17"/>',
    "sec": '<path d="M3 8h11a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H3z"/><path d="m16 11 5-2.5v7L16 14"/>',
    "sup": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/><path d="M19 19c0 1.5-2 2.5-5 2.5"/>',
    "ins": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3.5 17.3a1.8 1.8 0 0 0 2.5 2.5l5.8-5.8a4 4 0 0 0 5.2-5.4l-2.4 2.4-2.3-.4-.4-2.3z"/>',
    "mon": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="m7 11 3-3 3 3 4-4M9 20h6M12 16v4"/>',
    "tel": '<path d="M12 12v9M8 21h8"/><circle cx="12" cy="10" r="2"/><path d="M7.5 5.5a6.4 6.4 0 0 0 0 9M16.5 5.5a6.4 6.4 0 0 1 0 9"/>',
    # contact
    "wa": '<path d="M3 21l1.6-4.7A8.5 8.5 0 1 1 8 19.5z"/><path d="M9 8.5c.5 2.5 2.5 4.5 5 5l1.2-1.2-2-1-.8.8c-.8-.4-1.6-1.2-2-2l.8-.8-1-2z"/>',
    "tg": '<path d="M21.5 3.5 2.5 11l6 2.2 2.3 6.3 3-4 5 3.5z"/><path d="M8.5 13.2 21.5 3.5"/>',
    "fb": '<path d="M14 8h2.5V4.5H14A4 4 0 0 0 10 8.5V11H7.5v3.5H10V21h3.5v-6.5H16l.5-3.5h-3V8.8c0-.5.2-.8.5-.8z"/>',
    "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6"/>',
    "ph": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    "ml": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    # misc
    "shield": '<path d="M12 3 4 6v6c0 4.5 3.2 7.8 8 9 4.8-1.2 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "pin": '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "doc": '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>',
    "user_add": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M19 8v6M16 11h6"/>',
    "share": '<circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="m8.2 10.8 7.6-4.4M8.2 13.2l7.6 4.4"/>',
    "building": '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M9 21v-4h6v4M8 7h2M14 7h2M8 11h2M14 11h2"/>',
    "shop": '<path d="M3 9 4.5 4h15L21 9M3 9h18v1.5a2.5 2.5 0 0 1-4.5 1.5 2.5 2.5 0 0 1-4.5 0 2.5 2.5 0 0 1-4.5 0A2.5 2.5 0 0 1 3 10.5zM5 12v9h14v-9M10 21v-5h4v5"/>',
    "home": '<path d="M3 11 12 4l9 7M5 10v10h14V10"/><path d="M9 20v-6h6v6"/>',
    "sites": '<rect x="2" y="9" width="7" height="12" rx="1"/><rect x="15" y="3" width="7" height="18" rx="1"/><path d="M9 14h6M5 13h1M5 17h1M18 7h1M18 11h1M18 15h1"/>',
    "alert": '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>',
    "bulb": '<path d="M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.3 1 2.1V17h6v-.2c0-.8.4-1.6 1-2.1A7 7 0 0 0 12 2z"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3.5 6 1 1 2-2M3.5 12l1 1 2-2M3.5 18l1 1 2-2"/>',
    "layers": '<path d="M12 2 3 7l9 5 9-5zM3 12l9 5 9-5M3 17l9 5 9-5"/>',
    "sliders": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>',
    "checkbox": '<path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
    "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13" width="4" height="6" rx="1.5"/><rect x="17" y="13" width="4" height="6" rx="1.5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
}


def icon(name, w="1.9"):
    return svg(ICON_PATHS[name], w)
