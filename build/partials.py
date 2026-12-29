import json as _json, os as _os
from common import BUILD, SETTINGS
LOGO_INNER = open(_os.path.join(BUILD, 'logo_inner.svg')).read()

def logo(cls='', label='So[Pour] by NewLight'):
    return f'<svg class="{cls}" viewBox="6 77 272 115" role="img" aria-label="{label}">{LOGO_INNER}</svg>'

CFG = SETTINGS

def _ogv(image):
    import hashlib
    try: return image + '?v=' + hashlib.md5(open(_os.path.join(BUILD, '..', 'static', image), 'rb').read()).hexdigest()[:8]
    except OSError: return image

def head(root, title, desc, extra='', path=None, schema='', image='img/og.jpg', noindex=False, article=False):
    ogimg = _ogv(image)
    url = 'https://sopour.in/' + (path or '')
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">'
    canon = '' if (noindex or path is None) else f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n'
    return f'''<!DOCTYPE html>
<html lang="en-IN" data-mode="day">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
{canon}<meta name="theme-color" content="#33231C">
<meta name="format-detection" content="telephone=no">
{('<meta name="google-site-verification" content="' + CFG['google_site_verification'] + '">') if CFG.get('google_site_verification') else ''}{('<meta name="msvalidate.01" content="' + CFG['bing_site_verification'] + '">') if CFG.get('bing_site_verification') else ''}
<meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="So[Pour] by NewLight">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://sopour.in/{ogimg}">
{'<meta property="og:image:width" content="1200">' + chr(10) + '<meta property="og:image:height" content="630">' + chr(10) if image == 'img/og.jpg' else ''}<meta property="og:image:alt" content="So[Pour] by NewLight, Srinagar">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://sopour.in/{ogimg}">
<link rel="icon" href="{root}img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{root}img/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{root}img/apple-touch-icon.png">
<link rel="manifest" href="{root}site.webmanifest">
<link rel="preload" href="{root}fonts/playfair-display-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}fonts/poppins-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}css/site.css">
<script src="{root}js/mode.js"></script>
{schema}
{extra}
</head>
'''

def nav(root, home=False):
    h = '' if home else f'{root}index.html'
    return f'''<a class="vh" href="#main">Skip to content</a>
<header class="nav" id="nav">
  <a class="brand" href="{root}index.html" aria-label="So[Pour] home">{logo()}</a>
  <nav class="nav-links" aria-label="Main">
    <a href="{root}journey/index.html">Our Story</a>
    <a href="{h}#ascending">Spaces</a>
    <a href="{h}#gallery">Gallery</a>
    <a href="{root}the-read/index.html">The Read</a>
    <a href="{h}#visit">Visit</a>
  </nav>
  <div class="nav-r">
    <div class="mode" role="group" aria-label="Day or night">
      <button type="button" data-set-mode="day" aria-pressed="false"><span>Day</span></button>
      <button type="button" data-set-mode="night" aria-pressed="false"><span>Night</span></button>
    </div>
    <a class="btn solid" href="{root}reserve/index.html">Reserve</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">[ Menu ]</button>
  </div>
</header>
<div class="menu" id="menu" aria-hidden="true">
  <button class="menu-close" type="button">[ Close ]</button>
  <nav aria-label="Mobile">
    <a class="big" href="{root}index.html">Home</a>
    <a class="big" href="{root}journey/index.html">Our Story</a>
    <a class="big" href="{h}#ascending">Spaces</a>
    <a class="big" href="{h}#gallery">Gallery</a>
    <a class="big" href="{root}the-read/index.html">The Read</a>
    <a class="big" href="{h}#visit">Visit</a>
    <a class="big" href="{root}reserve/index.html">Reserve</a>
  </nav>
  <div class="meta">
    <div class="mode" role="group" aria-label="Day or night">
      <button type="button" data-set-mode="day" aria-pressed="false"><span>Day</span></button>
      <button type="button" data-set-mode="night" aria-pressed="false"><span>Night</span></button>
    </div>
    <span>Every day, 10 am to 9:30 pm</span>
    <a href="https://instagram.com/sopour.in">@sopour.in</a>
  </div>
</div>
<div class="mbar" id="mbar" aria-label="Quick actions">
  <a class="mb-res" href="{root}reserve/index.html"><span>[</span> Reserve a table <span>]</span></a>
  <a class="mb-wa" href="https://wa.me/919320831772" target="_blank" rel="noopener">WhatsApp</a>
</div>
<div class="cur" id="cur" aria-hidden="true"><span></span></div>
'''

def foot(root, home=False):
    h = '' if home else f'{root}index.html'
    return f'''<footer class="foot" id="letters">
  <div class="foot-q">
    {logo()}
    <p>Rooted in Kashmir. <em>Growing through generations.</em></p>
  </div>
  <div class="foot-cols">
    <div>
      <span class="k">Visit</span>
      <p>Al Farooq Chowk, near Jawahar Nagar<br>Srinagar, J&amp;K 190008</p>
      <a href="https://www.google.com/maps/search/?api=1&amp;query=So%5BPour%5D+by+NewLight%2C+Al+Farooq+Chowk%2C+Jawahar+Nagar%2C+Srinagar+190008">Get directions</a>
    </div>
    <div>
      <span class="k">Hours</span>
      <p>Every day<br>10 am to 9:30 pm</p>
      <a href="{root}reserve/index.html">Reserve a table</a>
    </div>
    <div>
      <span class="k">Talk to us</span>
      <a href="tel:+919103974744">+91 91039 74744</a>
      <a href="https://wa.me/919320831772">WhatsApp us</a>
      <a href="mailto:socials@sopour.in">socials@sopour.in</a>
      <a href="https://instagram.com/sopour.in">Instagram @sopour.in</a>
    </div>
    <div>
      <span class="k">Letters</span>
      <p style="color:var(--soft);font-size:14px;line-height:1.6">Rarely sent. Always worth opening.</p>
      <form class="f-form" name="letters" method="POST" data-netlify="true" netlify-honeypot="company" novalidate>
        <input type="hidden" name="form-name" value="letters">
        <input class="vh" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
        <label class="vh" for="f-email">Email address</label>
        <input id="f-email" name="email" type="email" placeholder="Your email" autocomplete="email" maxlength="120" required>
        <button type="submit" aria-label="Subscribe">&rarr;</button>
      </form>
      <p class="f-msg" aria-live="polite"></p>
      <p class="consent-note">Unsubscribe any time. <a href="{root}privacy/index.html">Privacy</a></p>
    </div>
  </div>
  <div class="foot-base">
    <span>&copy; 2026 So[Pour] by NewLight &middot; Est. 1947</span>
    <span class="foot-legal"><a href="{root}privacy/index.html">Privacy</a><button type="button" data-cookie-settings hidden>Cookie settings</button></span>
    <span>Srinagar. Next, [ &nbsp; &nbsp; ].</span>
  </div>
</footer>
'''

def scripts(root, *names):
    s = ''.join(f'<script src="{root}js/vendor/{n}"></script>\n' for n in ['gsap.min.js','ScrollTrigger.min.js','lenis.min.js'])
    if CFG.get('ga4_measurement_id') or CFG.get('meta_pixel_id'):
        s += f'<script src="{root}js/consent.js" data-ga4="{CFG.get("ga4_measurement_id", "")}" data-pixel="{CFG.get("meta_pixel_id", "")}"></script>\n'
    s += f'<script src="{root}js/site.js"></script>\n'
    s += ''.join(f'<script src="{root}js/{n}.js"></script>\n' for n in names)
    return s


# the So[Pour] bracket, traced from the logo (thick stem, hairline arms)
BR_L = '<svg class="brk" viewBox="87.25 107.8 11.17 62.24" preserveAspectRatio="none" aria-hidden="true"><path d="M 98.418 107.809 L 87.254 107.809 L 87.254 170.039 L 98.418 170.039 L 98.418 168.797 L 93.129 168.797 L 93.129 109.047 L 98.418 109.047 Z"/></svg>'
BR_R = '<svg class="brk" viewBox="243.7 107.8 11.17 62.24" preserveAspectRatio="none" aria-hidden="true"><path d="M 243.707 107.809 L 254.871 107.809 L 254.871 170.039 L 243.707 170.039 L 243.707 168.797 L 248.996 168.797 L 248.996 109.047 L 243.707 109.047 Z"/></svg>'
