"""Search, sharing and AI-search data for So[Pour]. Facts here must match the site copy."""
import html, json
from common import load, esc

SITE = 'https://sopour.in/'
NAME = 'So[Pour] by NewLight'
PHONE = '+91-91039-74744'
WHATSAPP = '+91-93208-31772'
EMAIL = 'socials@sopour.in'
IG = 'https://www.instagram.com/sopour.in/'
ADDRESS = {
    '@type': 'PostalAddress',
    'streetAddress': 'Al Farooq Chowk, near Jawahar Nagar',
    'addressLocality': 'Srinagar',
    'addressRegion': 'Jammu and Kashmir',
    'postalCode': '190008',
    'addressCountry': 'IN',
}
MAP = 'https://www.google.com/maps/search/?api=1&query=So%5BPour%5D+by+NewLight%2C+Al+Farooq+Chowk%2C+Jawahar+Nagar%2C+Srinagar+190008'

# Questions people (and AI assistants) ask. Answers use only confirmed facts.
FAQ = [(esc(x['q']), esc(x['a'])) for x in load('faq.json')['questions'] if x.get('q') and x.get('a')]


def _strip(s):
    return s.replace('&rsquo;', '’').replace('&amp;', '&')


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>'


def org():
    return {'@type': 'Organization', '@id': SITE + '#newlight', 'name': 'NewLight', 'legalName': 'NewLight Hospitality Pvt Ltd',
            'foundingDate': '1947', 'foundingLocation': {'@type': 'Place', 'name': 'Sopore, Jammu and Kashmir'},
            'url': SITE, 'logo': SITE + 'img/logo-600.png', 'sameAs': [IG]}


def place():
    return {
        '@type': ['Bakery', 'CafeOrCoffeeShop', 'Restaurant'], '@id': SITE + '#place',
        'name': NAME, 'alternateName': ['So[Pour]', 'SoPour', 'So Pour', 'So[Pour] Srinagar'],
        'description': 'A traditional bakery, espresso bar and casual dining house in Srinagar, by NewLight, a name from Sopore since 1947.',
        'url': SITE, 'image': [SITE + 'img/og.jpg', SITE + 'img/facade-day.webp', SITE + 'img/day-dining.webp'],
        'logo': SITE + 'img/logo-600.png', 'telephone': PHONE, 'email': EMAIL,
        'address': ADDRESS, 'hasMap': MAP,
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
                                       'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
                                       'opens': '09:00', 'closes': '23:00'}],
        'acceptsReservations': True,
        'servesCuisine': ['Bakery', 'Coffee'],
        'sameAs': [IG], 'parentOrganization': {'@id': SITE + '#newlight'},
        'contactPoint': [{'@type': 'ContactPoint', 'contactType': 'reservations', 'telephone': PHONE, 'email': EMAIL, 'areaServed': 'IN'},
                         {'@type': 'ContactPoint', 'contactType': 'customer service', 'telephone': WHATSAPP, 'contactOption': 'WhatsApp'}],
        'potentialAction': {'@type': 'ReserveAction', 'target': {'@type': 'EntryPoint', 'urlTemplate': SITE + 'reserve/', 'actionPlatform': ['http://schema.org/DesktopWebPlatform', 'http://schema.org/MobileWebPlatform']},
                            'result': {'@type': 'FoodEstablishmentReservation', 'name': 'Table at So[Pour]'}},
    }


def website():
    return {'@type': 'WebSite', '@id': SITE + '#website', 'url': SITE, 'name': NAME, 'inLanguage': 'en-IN', 'publisher': {'@id': SITE + '#newlight'}}


def faq_page():
    return {'@type': 'FAQPage', '@id': SITE + '#faq', 'mainEntity': [
        {'@type': 'Question', 'name': _strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': _strip(a)}} for q, a in FAQ]}


def crumbs(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + p} for i, (n, p) in enumerate(items)]}


def home_schema():
    return ld({'@context': 'https://schema.org', '@graph': [place(), org(), website(), faq_page()]})


def page_schema(kind, name, path, desc):
    page = {'@type': kind, '@id': SITE + path + '#page', 'url': SITE + path, 'name': name, 'description': desc,
            'isPartOf': {'@id': SITE + '#website'}, 'about': {'@id': SITE + '#place'}, 'inLanguage': 'en-IN'}
    return ld({'@context': 'https://schema.org', '@graph': [page, crumbs([('Home', ''), (name, path)]), org(), website()]})


def faq_html():
    items = ''.join(f'<details class="faq-i"><summary><span>{q}</span><i aria-hidden="true"></i></summary><p>{a}</p></details>' for q, a in FAQ)
    return items
