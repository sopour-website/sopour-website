"""Builds the So[Pour] site into dist/ from build/ templates, content/ and static/.
Run locally with: python3 build/build.py   (Netlify runs the same command on every save.)"""
import os, shutil, sys, re, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, STATIC, DIST, SETTINGS, contacts
from seo import page_schema
from partials import head, nav, foot, scripts, logo
from read_pages import load_notes, build_notes, list_html

_hashes = {}
def _bust(m):
    # media/<name>.<ext> gets ?v=<content hash>, so a replaced video or poster is fetched fresh, never from an old cache
    rel = m.group(2)
    if rel not in _hashes:
        fp = os.path.join(STATIC, rel)
        _hashes[rel] = hashlib.md5(open(fp, 'rb').read()).hexdigest()[:8] if os.path.exists(fp) else ''
    h = _hashes[rel]
    return m.group(1) + rel + ('?v=' + h if h else '')

def write(path, html):
    full = os.path.join(DIST, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    html = re.sub(r'((?:\.\./)*)(media/[A-Za-z0-9_.\-]+\.(?:mp4|jpg|webp|png))(?![?\w])', _bust, html)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(contacts(html))

# fresh output: copy the fixed files (styles, scripts, fonts, images, videos, admin)
if os.path.isdir(DIST):
    shutil.rmtree(DIST)
shutil.copytree(STATIC, DIST, ignore=shutil.ignore_patterns('.gitkeep', '.DS_Store'))
for d, _, files in os.walk(os.path.join(DIST, 'js')):
    if 'vendor' in d:
        continue
    for f in files:
        p = os.path.join(d, f)
        with open(p, encoding='utf-8') as fh:
            txt = fh.read()
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(contacts(txt))

NOTES = load_notes()

# ---------- HOME ----------
from home_page import build_home
build_home(write, NOTES)

# ---------- RESERVE ----------
R = '../'
RD = 'Request a table at So[Pour] in Srinagar, up to seven days ahead, for one to fifty guests. We confirm on WhatsApp.'
reserve = head(R, 'Reserve a table | So[Pour] Srinagar', RD, path='reserve/', schema=page_schema('WebPage', 'Reserve a table', 'reserve/', RD)) + '<body class="inner">\n' + nav(R) + '''
<main id="main">
  <header class="page-head">
    <span class="lbl" data-reveal>Reserve</span>
    <h1 class="h1" data-split>Keep a <em>table.</em></h1>
    <p class="lead" data-reveal>Up to seven days ahead, for one to fifty guests. Choose a time, and we'll confirm on WhatsApp.</p>
  </header>
  <section class="res">
    <div class="res-grid">
      <form id="res-form" name="reservation" method="POST" data-netlify="true" netlify-honeypot="company" novalidate>
        <input type="hidden" name="form-name" value="reservation">
        <input class="vh" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
        <input type="hidden" name="date" id="r-date-v">
        <input type="hidden" name="time" id="r-time-v">

        <div class="step">
          <h2>When <small id="r-today"></small></h2>
          <div class="days" id="r-days" role="radiogroup" aria-label="Date"></div>
        </div>
        <div class="step">
          <h2>Time <small>Last seating 8:30 pm</small></h2>
          <div id="r-slots"></div>
          <p class="fld"><span class="err" id="e-time"></span></p>
        </div>
        <div class="step">
          <h2>Guests <small>1 to 50</small></h2>
          <div class="stepper">
            <button type="button" data-g="-1" aria-label="Fewer guests">&minus;</button>
            <input id="r-guests" name="guests" type="number" inputmode="numeric" min="1" max="50" value="2" aria-label="Number of guests">
            <button type="button" data-g="1" aria-label="More guests">+</button>
          </div>
          <div class="pills" style="margin-top:22px" role="radiogroup" aria-label="Seating">
            <label class="pill"><input type="radio" name="seating" value="No preference" checked><span>No preference</span></label>
            <label class="pill"><input type="radio" name="seating" value="Indoors"><span>Indoors</span></label>
            <label class="pill"><input type="radio" name="seating" value="Outdoors"><span>Outdoors</span></label>
          </div>
        </div>
        <div class="step">
          <h2>You</h2>
          <div class="fields">
            <div class="fld"><label for="r-name">Name</label><input id="r-name" name="name" autocomplete="name" maxlength="80" required><span class="err" id="e-name"></span></div>
            <div class="fld"><label for="r-phone">Mobile number</label><input id="r-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="+91" maxlength="20" pattern="[0-9+ ()-]{7,20}" required><span class="err" id="e-phone"></span></div>
            <div class="fld full"><label for="r-email">Email (optional)</label><input id="r-email" name="email" type="email" autocomplete="email" maxlength="120"><span class="err" id="e-email"></span></div>
          </div>
        </div>
        <div class="step">
          <h2>The occasion <small>Optional</small></h2>
          <div class="pills" role="radiogroup" aria-label="Occasion">
            <label class="pill"><input type="radio" name="occasion" value="Just because" checked><span>Just because</span></label>
            <label class="pill"><input type="radio" name="occasion" value="Birthday"><span>Birthday</span></label>
            <label class="pill"><input type="radio" name="occasion" value="Anniversary"><span>Anniversary</span></label>
            <label class="pill"><input type="radio" name="occasion" value="Business"><span>Business</span></label>
            <label class="pill"><input type="radio" name="occasion" value="Family"><span>Family</span></label>
          </div>
          <div class="fields" style="margin-top:26px">
            <div class="fld"><label for="r-bday">Your birthday (optional)</label><input id="r-bday" name="birthday" type="date"></div>
            <div class="fld"><label for="r-anniv">Your anniversary (optional)</label><input id="r-anniv" name="anniversary" type="date"></div>
            <div class="fld full"><label for="r-note">Anything we should know</label><textarea id="r-note" name="note" maxlength="400" placeholder="A high chair, a quiet corner, a surprise"></textarea></div>
          </div>
          <p class="note">We use these details to confirm your table. If you share a birthday or anniversary, we'll remember it for next year. Nothing else. <a href="../privacy/index.html">How we look after it</a>.</p>
        </div>
      </form>

      <aside class="res-side" aria-label="Your request">
        <div class="sum" id="r-sum">
          <span class="lbl">Your table</span>
          <dl>
            <dt>Date</dt><dd id="s-date">Choose a day</dd>
            <dt>Time</dt><dd id="s-time">Choose a time</dd>
            <dt>Guests</dt><dd id="s-guests">2</dd>
            <dt>Seating</dt><dd id="s-seat">No preference</dd>
          </dl>
          <button class="btn solid" type="submit" form="res-form">Request this table</button>
          <p class="small">A request, not a booking yet. We confirm every table personally on WhatsApp. Prefer to call? <a href="tel:+919103974744">+91 91039 74744</a></p>
          <p class="consent-note">By sending a request you agree that we may contact you about it on WhatsApp, by phone or by email. <a href="../privacy/index.html">Privacy note</a></p>
        </div>
        <div class="done-card" id="r-done" aria-live="polite" tabindex="-1">
          <span class="lbl" id="r-done-lbl">Request received</span>
          <h2 class="h2" id="r-done-h" style="font-size:clamp(2rem,3.4vw,3rem)">We have your <em>request.</em></h2>
          <p id="r-done-text">We will confirm your table shortly on WhatsApp or by phone.</p>
          <div class="btns">
            <a class="btn solid" id="r-home" href="../index.html">Back to the site</a>
            <a class="btn" id="r-wa" href="https://wa.me/919320831772" target="_blank" rel="noopener">Also send on WhatsApp</a>
          </div>
          <p class="small" id="r-done-small" style="margin-top:18px">Sending it on WhatsApp is optional, but usually gets the quickest reply. Need to change something? Message us there or call <a href="tel:+919103974744">+91 91039 74744</a>.</p>
        </div>
        <div class="side-pic media"><img src="../img/day-dining.webp" alt="The dining room by day" loading="lazy"></div>
      </aside>
    </div>
  </section>
</main>
''' + foot(R) + scripts(R, 'reserve') + '</body>\n</html>\n'
write('reserve/index.html', reserve)

# ---------- THE READ ----------
TD = 'Short notes on coffee, Srinagar and staying a little longer. Written by Yasir for So[Pour].'
read = head(R, 'The Read | Notes from So[Pour], Srinagar', TD, path='the-read/', schema=page_schema('CollectionPage', 'The Read', 'the-read/', TD)) + '<body class="inner">\n' + nav(R) + '''
<main id="main">
  <header class="page-head">
    <span class="lbl" data-reveal>The Read</span>
    <h1 class="h1" data-split>Short notes, <em>written slowly.</em></h1>
    <p class="lead" data-reveal>On coffee, the city and staying a little longer. Written by Yasir. Three minutes each, give or take.</p>
  </header>
  <section class="read-list" aria-label="Notes">
''' + (list_html(NOTES) or '''    <div class="read-empty" id="read-list">
      <div data-reveal>
        <span class="lbl">First notes</span>
        <p class="h2" style="font-size:clamp(2rem,3.6vw,3.4rem)">Being written <em>now.</em></p>
        <p class="lead">The first notes arrive soon. Leave your email under Letters and they reach you first.</p>
        <div class="btns"><a class="btn" href="#letters">Join Letters</a><a class="btn" href="sample/index.html">See how a note will look</a></div>
      </div>
      <div class="media" style="aspect-ratio:4/5;max-height:70vh" data-reveal><img src="../img/g-plaque.webp" alt="Rooted, still growing, on the wall at So[Pour]" loading="lazy"></div>
    </div>
''') + '''
  </section>
</main>
''' + foot(R) + scripts(R) + '</body>\n</html>\n'
write('the-read/index.html', read)
build_notes(write, NOTES)

# ---------- ARTICLE TEMPLATE (sample layout, not linked) ----------
R2 = '../../'
art = head(R2, 'Sample note | The Read | So[Pour]', 'Sample layout for a note in The Read.', noindex=True) + '<body class="inner">\n<div class="progress" id="progress"></div>\n' + nav(R2) + '''
<main id="main">
  <header class="page-head" style="padding-bottom:40px">
    <span class="sample-flag">Sample layout. Not published.</span><br>
    <span class="lbl">By Yasir &middot; 3 min</span>
    <h1 class="h1" data-split style="font-size:clamp(2.6rem,6vw,5.6rem);max-width:14ch">The title of the <em>note</em> sits here.</h1>
  </header>
  <article class="article">
    <div class="article-cover media"><img src="../../img/g-lamps.webp" alt="Lamp light over the mural"></div>
    <div class="prose">
      <p>Each note in The Read runs 300 to 400 words: one idea, told slowly, in Yasir's voice. The first letter drops into a large serif capital, the column stays narrow so the eye never has to travel far, and the type is set larger than the rest of the site.</p>
      <p>A note can carry a single pull quote, set in italics between two Lantern brackets, and one full-width picture. Nothing else competes with the words.</p>
      <blockquote>One line worth stopping for goes here.</blockquote>
      <p>At the end, the next note is offered, and a thin line at the top of the screen shows how far the reader has come.</p>
    </div>
  </article>
</main>
''' + foot(R2) + scripts(R2, 'article') + '</body>\n</html>\n'
write('the-read/sample/index.html', art)


# ---------- PRIVACY ----------
R = '../'
PD = 'How So[Pour] by NewLight collects, uses and protects the details you share on this website.'
priv = head(R, 'Privacy | So[Pour] by NewLight', PD, path='privacy/', schema=page_schema('WebPage', 'Privacy', 'privacy/', PD)) + '<body class="inner">\n' + nav(R) + """
<main id="main">
  <header class="page-head">
    <span class="lbl">Privacy</span>
    <h1 class="h1" style="font-size:clamp(2.6rem,6vw,5rem)">Your details, <em>kept carefully.</em></h1>
    <p class="lead">Last updated 11 December 2026</p>
  </header>
  <article class="legal">
    <p>This note explains what So[Pour] by NewLight (NewLight Hospitality Pvt Ltd, Al Farooq Chowk, near Jawahar Nagar, Srinagar, Jammu and Kashmir 190008) collects through this website, why, and the choices you have. Questions go to <a href="mailto:socials@sopour.in">socials@sopour.in</a>.</p>
    <h2>What we collect</h2>
    <ul>
      <li><strong>When you request a table:</strong> the day, time, number of guests and seating you choose, your name, your mobile number, and if you add them, your email, the occasion, a birthday or anniversary date, and a note.</li>
      <li><strong>When you join Letters:</strong> your email address.</li>
      <li><strong>In your own browser:</strong> your Day or Night choice, saved on your device so the site remembers it. It is not sent to us.</li>
    </ul>
    <p>The site has no accounts and takes no payments.</p>
    <h2>Why we use it</h2>
    <ul>
      <li>To confirm and look after your table, usually on WhatsApp, sometimes by phone or email.</li>
      <li>If you share a birthday or anniversary, to remember it and wish you on the day.</li>
      <li>If you join Letters, to send occasional news. Every letter has a way to stop them.</li>
    </ul>
    <p>We never sell your details, and we do not share them with anyone for their own marketing.</p>
    <h2>Where it is kept</h2>
    <p>Form submissions are received by our website host, Netlify, and passed to our team inbox. Reservations are confirmed through WhatsApp. Only the people who look after reservations at So[Pour] can see them.</p>
    <h2>Analytics and advertising</h2>
    <p>If we use tools to count visits or measure our advertising (such as Google Analytics or the Meta Pixel), they load only after you agree to them in the notice at the bottom of the screen. You can change your choice at any time through Cookie settings in the footer.</p>
    <h2>How long we keep it</h2>
    <p>We keep reservation details for as long as we need them to look after your visits, and Letters addresses until you unsubscribe. You can ask us to delete your details at any time.</p>
    <h2>Your choices</h2>
    <p>You can ask to see, correct or delete the details we hold about you, or withdraw your consent, by writing to <a href="mailto:socials@sopour.in">socials@sopour.in</a>. We reply within 30 days. If you are not happy with our answer, you may also raise it with the Data Protection Board of India.</p>
    <h2>Changes</h2>
    <p>If this note changes, the new version will appear here with a new date.</p>
  </article>
</main>
""" + foot(R) + scripts(R) + '</body>\n</html>\n'
write('privacy/index.html', priv)

from journey_page import build_journey
build_journey(write)

# ---------- 404 ----------
R = '/'
lost = head(R, 'Not found | So[Pour]', 'This page does not exist.', noindex=True) + '<body class="inner">\n' + nav(R) + '''
<main id="main" class="lost">
  <div>
    <div class="br" aria-hidden="true"><span>[</span><span>]</span></div>
    <h1 class="h2">Nothing between these brackets. <em>Yet.</em></h1>
    <div class="btns" style="justify-content:center"><a class="btn" href="/index.html">Back home</a></div>
  </div>
</main>
''' + scripts(R) + '</body>\n</html>\n'
write('404.html', lost)
from static_files import build_static
build_static(write, SETTINGS, NOTES)
print('built')
