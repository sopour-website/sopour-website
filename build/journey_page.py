from partials import head, nav, foot, scripts
from seo import page_schema
from common import load, esc, md_inline, asset

R = '../'


def build_journey(write):
    J = load('journey.json')
    chs = [c for c in J.get('chapters', []) if c.get('title')]
    years = ''.join(f'<span data-y="{i}">{md_inline(c.get("marker", ""))}</span>' for i, c in enumerate(chs)) + f'<span data-y="{len(chs)}"><em>[ ]</em></span>'
    places = '|'.join([esc(c.get('place', '')) for c in chs] + ['Next'])
    cards = []
    for i, c in enumerate(chs):
        cls = 'sepia' if c.get('old_photo') else ''
        note = f'<span class="slot">[ {esc(c["note"])} ]</span>' if c.get('note') else ''
        kicker = f'Chapter {i + 1:02d} &middot; {esc(str(c.get("place", "")).split("·")[0].strip())}'
        img = (f'<div class="ph"><img src="{esc(asset(c["image"], R))}" alt="{esc(c.get("alt", ""))}" loading="lazy"></div>\n'
               if c.get('image') else '')
        text = ''.join(f'<p>{md_inline(p)}</p>' for p in str(c.get('text', '')).split('\n\n') if p.strip())
        cards.append(
            f'      <article class="ch {cls}" data-i="{i}">\n        {img}'
            f'        <span class="k">{kicker}</span><h2>{md_inline(c["title"])}</h2>{text}{note}\n'
            f'      </article>\n')
    cards.append(
        f'      <article class="ch next" data-i="{len(chs)}">\n'
        '        <div class="ph" aria-hidden="true">[ ]</div>\n'
        f'        <span class="k">Next</span><h2>{md_inline(J.get("next_title", ""))}</h2><p>{md_inline(J.get("next_text", ""))}</p>\n'
        '      </article>\n')
    D = 'The NewLight story: from the New Light Hotel in Sopore, est. 1947, to So[Pour] in Srinagar.'
    body = (
        '<main id="main">\n'
        '  <header class="jy-hero">\n'
        '    <span class="lbl" data-reveal>Our Story &middot; NewLight</span>\n'
        f'    <h1 class="h1" data-split>{md_inline(J.get("title", ""))}</h1>\n'
        f'    <p class="lead" data-reveal>{md_inline(J.get("intro", ""))}</p>\n'
        '    <span class="est" aria-hidden="true">1947</span>\n'
        '  </header>\n'
        '  <section class="jy" aria-label="Timeline">\n'
        '    <div class="jy-year" aria-hidden="true">\n'
        '      <span class="lbl">NewLight</span>\n'
        f'      <div class="num" id="jy-num">{years}</div>\n'
        f'      <span class="place" id="jy-place" data-places="{places}">{esc(chs[0].get("place", "")) if chs else ""}</span>\n'
        '    </div>\n'
        '    <div class="jy-chs">\n' + ''.join(cards) + '    </div>\n'
        '  </section>\n'
        '  <section class="jy-end">\n'
        f'    <p class="q" data-reveal>{md_inline(J.get("closing", ""))}</p>\n'
        f'    <div class="btns" data-reveal><a class="btn" href="{R}index.html#visit">Visit us</a><a class="btn solid" href="{R}reserve/index.html">Reserve a table</a></div>\n'
        '  </section>\n'
        '</main>\n')
    html = (head(R, 'Our Story | NewLight since 1947 | So[Pour]', D, path='journey/', schema=page_schema('AboutPage', 'Our Story', 'journey/', D))
            + '<body class="inner journey">\n' + nav(R) + '\n' + body + foot(R) + scripts(R, 'journey') + '</body>\n</html>\n')
    write('journey/index.html', html)
