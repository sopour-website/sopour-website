import json, os
from common import BUILD, load, esc, asset
from read_pages import home_card
from seo import home_schema, faq_html
from partials import BR_L, BR_R, head, nav, foot, scripts, logo

def build_home(write, notes=None):
    R = ''
    floors = [
      dict(l='G', k='Ground floor', name='Traditional Bakery', sign='Traditional Bakery', t='Breads and bakes at the counter, to stay with or to carry home.', chip='Open every day, 10 am to 9:30 pm', soon=False, media='video', src='media/floor-bakery', night='media/floor-bakery-night', alt='The Daily Loaf bakery island on the ground floor', cta=('Plan a visit', '#visit')),
      dict(l='G', k='Ground floor', name='Espresso Bar', sign='Espresso Bar', t='Pulled slowly, poured with patience. The first cup of the day starts here.', chip='Open every day, 10 am to 9:30 pm', soon=False, media='video', src='media/floor-espresso', night='media/floor-espresso-night', alt='The espresso bar on the ground floor', cta=('Plan a visit', '#visit')),
      dict(l='1', k='First floor', name='Casual Dining', sign='Casual Dining', t='Long lunches and easy evenings, under the mountains on the wall.', chip='Open every day, 10 am to 9:30 pm', soon=False, media='video', src='media/floor-dining', night='media/floor-dining-night', alt='The first floor dining room', cta=('Reserve a table', 'reserve/index.html')),
      dict(l='3', k='Third floor', name='Food and Art Gallery', sign='Food &amp; Art Gallery', t='Plates and walls, in conversation. A floor for food that is also art.', chip='Opening soon', soon=True, media='video', src='media/floor-gallery', alt='The roots mural at So[Pour]', cta=('See the plates', '#gallery')),
      dict(l='T', k='Rooftop', name='Terrace Dining', sign='Terrace Dining', t='Dinner under the Srinagar sky. The last floor, and the highest.', chip='Opening soon', soon=True, media='video', src='media/floor-terrace', alt='The mountains and rooftops of Srinagar from the terrace', cta=('Hear first, join Letters', '#letters')),
    ]
    plates = ''.join(
        f'<button class="plate" type="button" data-f="{i}" aria-label="{f["k"]}, {f["name"]}">'
        f'<span class="tp"></span><span class="bt"></span><span class="sd"></span><span class="sd l"></span>'
        f'<span class="fc"><b>{f["l"]}</b>{f["sign"]}</span></button>' for i, f in enumerate(floors))

    def fmedia(f):
        if f['media'] == 'video':
            night = f' data-night="{f["night"]}.mp4" data-poster-night="{f["night"]}.jpg" data-poster-day="{f["src"]}.jpg"' if f.get('night') else ''
            m = f'<video muted loop playsinline preload="none" poster="{f["src"]}.jpg" data-src="{f["src"]}.mp4"{night} aria-label="{f["alt"]}"></video>'
        else:
            m = f'<img src="{f["src"]}" alt="{f["alt"]}" loading="lazy">'
        tag = '<span class="soon-tag">[ Opening soon ]</span>' if f['soon'] else ''
        return f'<div class="media">{m}{tag}</div>'

    panels = ''
    for i, f in enumerate(floors):
        soon = ' soon' if f['soon'] else ''
        panels += (f'\n      <article class="fp" data-f="{i}"><div>'
                   f'<div class="big" aria-hidden="true">{f["l"]}</div>'
                   f'<span class="k">{f["k"]}</span><h3 class="h2">{f["name"]}</h3>'
                   f'<p class="t">{f["t"]}</p><span class="chip{soon}"><i></i>{f["chip"]}</span>'
                   f'<div class="btns" style="margin-top:1.4rem"><a class="btn" href="{f["cta"][1]}">{f["cta"][0]}</a></div>'
                   f'</div>{fmedia(f)}</article>')
    cube = ''.join(f'<span class="f">{logo()}</span>' for _ in range(4)) + '<span class="f"></span><span class="f"></span>'
    # the wall is a 5 x 3 grid: 14 plates plus the label card (the admin page asks for exactly 14)
    food = [(p['image'], p.get('caption', '')) for p in load('gallery.json')['plates'] if p.get('image')][:14]
    # mosaic order: plate 1 sits in the centre cell (7), the label card in cell 13
    order = list(food[1:]); order.insert(min(7, len(order)), food[0]); order.insert(min(13, len(order)), None)
    tiles = []
    for k, item in enumerate(order):
        if item is None:
            tiles.append('<div class="tile txt" data-k="%d"><span class="lbl">The Gallery</span><p>%d plates from <em>our kitchen.</em></p><small>Tap any plate</small></div>' % (k, len(food)))
            continue
        n, a = item
        idx = food.index(item)
        src, a = esc(asset(n, R)), esc(a)
        tiles.append(f'<button class="tile{" mid" if k == 7 else ""}" type="button" data-k="{k}" data-i="{idx}" data-full="{src}" data-cap="{a}" aria-label="Plate {idx+1}, {a}">'
                     + (f'<img src="{src}" alt="{a}" decoding="async"></button>' if k == 7 else f'<img data-src="{src}" alt="{a}" decoding="async"></button>'))
    cards = ''.join(tiles)
    prog = ''.join('<i></i>' for _ in floors)

    body = open(os.path.join(BUILD, 'home_body.html'), encoding='utf-8').read()
    body = (body.replace('{{PLATES}}', plates).replace('{{PANELS}}', panels).replace('{{CUBE}}', cube)
                .replace('{{CARDS}}', cards).replace('{{PROG}}', prog).replace('{{LOGO}}', logo()).replace('{{FAQ}}', faq_html()).replace('{{READ_CARD}}', home_card(notes or []) or open(os.path.join(BUILD, 'read_card_default.html'), encoding='utf-8').read().strip()).replace('{{BL}}', BR_L).replace('{{BR}}', BR_R))

    html = head(R, 'So[Pour] by NewLight | Bakery, Espresso and Dining in Srinagar',
                'A traditional bakery, espresso bar and dining house in Srinagar, by NewLight. Rooted in Kashmir, growing through generations.',
                '<link rel="preload" as="image" href="media/hero-day.jpg" fetchpriority="high">', path='', schema=home_schema())
    html += '<body class="home">\n'
    html += f'<div class="pre" id="pre" aria-hidden="true"><div class="pre-h pre-l"></div><div class="pre-h pre-r"></div><div class="pre-logo">{logo()}</div></div>\n'
    html += nav(R, home=True) + body + foot(R, home=True) + scripts(R, 'home') + '</body>\n</html>\n'
    write('index.html', html)
