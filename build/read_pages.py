"""The Read: markdown notes in content/read become pages, the list, the homepage card and sitemap entries."""
import datetime, glob, json, os, re
import markdown, yaml
from common import CONTENT, esc, md_inline, asset
from partials import head, nav, foot, scripts
from seo import ld, org, website, crumbs, SITE

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
FALLBACK = '/img/g-lamps.webp'


def _date(v):
    if isinstance(v, datetime.datetime):
        return v.date()
    if isinstance(v, datetime.date):
        return v
    try:
        return datetime.date.fromisoformat(str(v)[:10])
    except Exception:
        return datetime.date.today()


def _slug(s):
    s = re.sub(r'[^a-z0-9]+', '-', str(s).lower()).strip('-')
    return s[:70] or 'note'


def _clean(html):
    """Editors are trusted, but keep pages safe: no scripts, frames or inline handlers."""
    html = re.sub(r'<\s*(script|iframe|object|embed|style)[^>]*>.*?<\s*/\s*\1\s*>', '', html, flags=re.S | re.I)
    html = re.sub(r'<\s*(script|iframe|object|embed|style)[^>]*/?>', '', html, flags=re.I)
    html = re.sub(r'\son\w+\s*=\s*("[^"]*"|\'[^\']*\'|[^\s>]+)', '', html, flags=re.I)
    html = re.sub(r'(href|src)\s*=\s*"\s*javascript:[^"]*"', r'\1="#"', html, flags=re.I)
    return html


def fmt_date(d):
    return f'{d.day} {MONTHS[d.month - 1]} {d.year}'


def load_notes():
    notes = []
    for path in glob.glob(os.path.join(CONTENT, 'read', '*.md')):
        raw = open(path, encoding='utf-8').read()
        m = re.match(r'^---\s*\n(.*?)\n---\s*\n?(.*)$', raw, re.S)
        meta, body = (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, raw)
        if meta.get('draft') or not meta.get('title'):
            continue
        d = _date(meta.get('date'))
        words = len(re.findall(r'\w+', body))
        slug = _slug(meta.get('slug') or os.path.splitext(os.path.basename(path))[0])
        notes.append({
            'title': str(meta['title']), 'slug': slug, 'date': d,
            'author': str(meta.get('author') or 'Yasir'),
            'cover': meta.get('cover') or '', 'cover_alt': str(meta.get('cover_alt') or ''),
            'summary': str(meta.get('summary') or '').strip(),
            'html': _clean(markdown.markdown(body, extensions=['extra', 'sane_lists', 'smarty'])),
            'mins': max(1, round(words / 200)),
        })
    notes.sort(key=lambda n: n['date'], reverse=True)
    seen = set()
    for n in notes:                       # two notes with the same title still get their own address
        base, k = n['slug'], 2
        while n['slug'] in seen:
            n['slug'] = f'{base}-{k}'; k += 1
        seen.add(n['slug'])
    return notes


def _plain(s):
    return re.sub(r'\*', '', s)


def _desc(n):
    if n['summary']:
        return n['summary'][:200]
    text = re.sub(r'<[^>]+>', '', n['html'])
    return (text[:180].rsplit(' ', 1)[0] + '...') if len(text) > 180 else text


def build_notes(write, notes):
    for i, n in enumerate(notes):
        R2 = '../../'
        cover = n['cover'] or FALLBACK
        path = f'the-read/{n["slug"]}/'
        desc = _desc(n)
        schema = ld({'@context': 'https://schema.org', '@graph': [
            {'@type': 'BlogPosting', '@id': SITE + path + '#post', 'headline': _plain(n['title'])[:110], 'description': desc,
             'datePublished': n['date'].isoformat(), 'dateModified': n['date'].isoformat(),
             'author': {'@type': 'Person', 'name': n['author']}, 'publisher': {'@id': SITE + '#newlight'},
             'image': SITE + cover.lstrip('/'), 'mainEntityOfPage': SITE + path, 'inLanguage': 'en-IN',
             'isPartOf': {'@type': 'Blog', 'name': 'The Read', 'url': SITE + 'the-read/'}},
            crumbs([('Home', ''), ('The Read', 'the-read/'), (_plain(n['title']), path)]), org(), website()]})
        nxt = notes[i + 1] if i + 1 < len(notes) else (notes[0] if len(notes) > 1 else None)
        nxt_html = (f'<a class="next-note" href="../{nxt["slug"]}/index.html"><span class="lbl">Next note</span>'
                    f'<span class="t">{md_inline(nxt["title"])}</span></a>') if nxt and nxt is not n else ''
        page = head(R2, f'{_plain(n["title"])} | The Read | So[Pour]', esc(desc), path=path, schema=schema,
                    image=cover.lstrip('/'), article=True) + '<body class="inner">\n<div class="progress" id="progress"></div>\n' + nav(R2) + f'''
<main id="main">
  <header class="page-head" style="padding-bottom:40px">
    <a class="back" href="../index.html">&larr; The Read</a><br>
    <span class="lbl">By {esc(n["author"])} &middot; {fmt_date(n["date"])} &middot; {n["mins"]} min</span>
    <h1 class="h1" data-split style="font-size:clamp(2.6rem,6vw,5.6rem);max-width:16ch">{md_inline(n["title"])}</h1>
  </header>
  <article class="article">
    <div class="article-cover media"><img src="{esc(asset(cover, R2))}" alt="{esc(n["cover_alt"])}"></div>
    <div class="prose">
{n["html"]}
    </div>
    {nxt_html}
  </article>
</main>
''' + foot(R2) + scripts(R2, 'article') + '</body>\n</html>\n'
        write(path + 'index.html', page)


def list_html(notes):
    if not notes:
        return None
    cards = ''.join(
        f'<a class="note-card" href="{n["slug"]}/index.html" data-reveal>'
        f'<span class="media"><img src="{esc(asset(n["cover"] or FALLBACK, "../"))}" alt="{esc(n["cover_alt"])}" loading="lazy"></span>'
        f'<span class="meta">{fmt_date(n["date"])} &middot; {n["mins"]} min</span>'
        f'<span class="t">{md_inline(n["title"])}</span>'
        f'<span class="s">{esc(_desc(n))}</span></a>' for n in notes)
    return f'<div class="notes">{cards}</div>'


def home_card(notes):
    """The homepage stack shows the newest note, or the 'being written' card before the first one."""
    if not notes:
        return None
    n = notes[0]
    return (f'<a class="stack" id="stack" href="the-read/{n["slug"]}/index.html" aria-label="Read: {esc(_plain(n["title"]))}">'
            '<span class="sheet s1"></span><span class="sheet s2"></span><span class="sheet top" id="sheet">'
            f'<span class="img"><img src="{esc(asset(n["cover"] or FALLBACK, ""))}" alt="" loading="lazy"></span>'
            f'<span><span class="lbl">Latest note &middot; {fmt_date(n["date"])}</span><span class="h3" style="display:block;margin-top:.6rem">{md_inline(n["title"])}</span>'
            f'<span style="display:block;color:var(--soft);font-size:14.5px;margin-top:.6rem">{esc(_desc(n))}</span></span></span></a>')
