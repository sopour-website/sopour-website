"""Shared helpers: repo paths, content loading, contact details and tiny inline formatting."""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, 'build')
CONTENT = os.path.join(ROOT, 'content')
STATIC = os.path.join(ROOT, 'static')
DIST = os.path.join(ROOT, 'dist')


def load(name):
    with open(os.path.join(CONTENT, name), encoding='utf-8') as f:
        return json.load(f)


SETTINGS = load('settings.json')


def esc(s):
    return html.escape(str(s or ''), quote=True)


def md_inline(s):
    """Escape text, then *words* become italics (the site's accent style)."""
    out = esc(s)
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', out)


def asset(path, root):
    """Content stores site paths like /img/x.webp; pages use relative paths."""
    p = str(path or '').strip()
    if re.match(r'^https?://', p):
        return p
    return root + p.lstrip('/')


# ---- contact details: templates carry the original values, swapped for the current settings ----
def _digits(s):
    return re.sub(r'\D', '', s or '')


def _dashed(s):
    d = _digits(s)
    return f'+{d[:2]}-{d[2:7]}-{d[7:]}' if len(d) == 12 else '+' + d


_ORIG = {'phone': '+91 91039 74744', 'whatsapp': '+91 93208 31772', 'email': 'socials@sopour.in', 'instagram': 'sopour.in'}


def _pairs():
    S = SETTINGS
    pairs = []
    for key in ('phone', 'whatsapp'):
        o, n = _ORIG[key], S.get(key) or _ORIG[key]
        pairs += [(_digits(o), _digits(n)), (o, n), (_dashed(o), _dashed(n))]
    pairs += [(_ORIG['email'], S.get('email') or _ORIG['email'])]
    ig = (S.get('instagram') or _ORIG['instagram']).lstrip('@')
    pairs += [('instagram.com/sopour.in', 'instagram.com/' + ig), ('@sopour.in', '@' + ig)]
    return pairs


def contacts(text):
    pairs = [(o, n) for o, n in _pairs() if o != n]
    if not pairs:
        return text
    tokens = []
    for i, (o, n) in enumerate(pairs):          # two passes so one swap never rewrites another
        t = f'\x00{i}\x00'
        text = text.replace(o, t)
        tokens.append((t, n))
    for t, n in tokens:
        text = text.replace(t, n)
    return text
