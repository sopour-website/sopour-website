"""robots, sitemap, llms.txt, security.txt, manifest and Netlify headers."""
import json, datetime
from seo import FAQ, _strip

TODAY = datetime.date.today().isoformat()
PAGES = [('', '1.0', 'weekly'), ('journey/', '0.8', 'monthly'), ('reserve/', '0.9', 'monthly'), ('the-read/', '0.7', 'weekly'), ('privacy/', '0.2', 'yearly')]


def csp(cfg):
    script, connect, img = ["'self'"], ["'self'"], ["'self'", 'data:', 'blob:']
    if cfg.get('ga4_measurement_id'):
        script += ['https://www.googletagmanager.com']
        connect += ['https://*.google-analytics.com', 'https://*.analytics.google.com', 'https://www.googletagmanager.com']
        img += ['https://*.google-analytics.com', 'https://www.googletagmanager.com']
    if cfg.get('meta_pixel_id'):
        script += ['https://connect.facebook.net']
        connect += ['https://www.facebook.com', 'https://connect.facebook.net']
        img += ['https://www.facebook.com']
    return '; '.join([
        "default-src 'self'", 'script-src ' + ' '.join(script), "style-src 'self' 'unsafe-inline'",
        'img-src ' + ' '.join(img), "media-src 'self' blob:", "font-src 'self'", 'connect-src ' + ' '.join(connect),
        "manifest-src 'self'", "worker-src 'self'", "frame-src 'none'", "object-src 'none'", "base-uri 'self'",
        "form-action 'self'", "frame-ancestors 'none'", 'upgrade-insecure-requests'])


def build_static(write, cfg, notes=()):
    write('robots.txt', '\n'.join([
        '# So[Pour] by NewLight. Search engines and AI assistants are welcome.',
        'User-agent: *', 'Allow: /', 'Disallow: /the-read/sample/', '',
        '# AI search and assistants (explicitly allowed)',
        *[f'User-agent: {b}\nAllow: /\n' for b in ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User',
                                                  'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'Bingbot']],
        'Sitemap: https://sopour.in/sitemap.xml', '']))
    urls = ''.join(f'  <url><loc>https://sopour.in/{p}</loc><lastmod>{TODAY}</lastmod><changefreq>{f}</changefreq><priority>{pr}</priority></url>\n' for p, pr, f in PAGES)
    urls += ''.join(f'  <url><loc>https://sopour.in/the-read/{n["slug"]}/</loc><lastmod>{n["date"].isoformat()}</lastmod><changefreq>yearly</changefreq><priority>0.6</priority></url>\n' for n in notes)
    write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    faq = '\n'.join(f'- {_strip(q)} {_strip(a)}' for q, a in FAQ)
    notes_md = ('\n## Notes from The Read\n' + ''.join(f'- [{n["title"].replace("*", "")}](https://sopour.in/the-read/{n["slug"]}/)\n' for n in notes)) if notes else ''
    write('llms.txt', f'''# So[Pour] by NewLight

> A traditional bakery, espresso bar and casual dining house in Srinagar, Kashmir, by NewLight, a name that began in Sopore in 1947 (the New Light Hotel & Restaurant, bakers and confectioners).

- Address: Al Farooq Chowk, near Jawahar Nagar, Srinagar, Jammu and Kashmir 190008, India
- Hours: every day, 10 am to 9:30 pm (winter hours)
- Reservations: https://sopour.in/reserve/ (up to 7 days ahead, 1 to 50 guests), call +91 91039 74744, WhatsApp +91 93208 31772
- Email: socials@sopour.in
- Instagram: https://www.instagram.com/sopour.in/
- Floors: ground floor Traditional Bakery and Espresso Bar; first floor Casual Dining; third floor Food and Art Gallery (opening soon); rooftop Terrace Dining (opening soon)
- Name: So[Pour] joins Sopore, where NewLight began, with the pour. The brackets stand for a held space.

## Pages
- [Home](https://sopour.in/): spaces, gallery, visit details and answers to common questions
- [Our Story](https://sopour.in/journey/): the NewLight story from Sopore in 1947 to Srinagar
- [Reserve a table](https://sopour.in/reserve/)
- [The Read](https://sopour.in/the-read/): short notes by Yasir
- [Privacy](https://sopour.in/privacy/)
{notes_md}
## Common questions
{faq}
''')
    exp = (datetime.date.today() + datetime.timedelta(days=365)).isoformat()
    write('.well-known/security.txt', f'Contact: mailto:socials@sopour.in\nExpires: {exp}T00:00:00.000Z\nPreferred-Languages: en\nCanonical: https://sopour.in/.well-known/security.txt\n')
    write('site.webmanifest', json.dumps({
        'name': 'So[Pour] by NewLight', 'short_name': 'So[Pour]', 'start_url': '/', 'display': 'standalone',
        'background_color': '#EFEBE3', 'theme_color': '#33231C',
        'icons': [{'src': '/img/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                  {'src': '/img/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                  {'src': '/img/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]}, indent=1))
    page_rules = ''.join(f"""{p}
  Content-Security-Policy: {csp(cfg)}
  Cross-Origin-Opener-Policy: same-origin

""" for p in ['/', '/index.html', '/journey/*', '/reserve/*', '/the-read/*', '/privacy/*', '/404.html'])
    write('_headers', f'''/*
  Strict-Transport-Security: max-age=31536000
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()
  X-Permitted-Cross-Domain-Policies: none

{page_rules}/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/js/vendor/*
  Cache-Control: public, max-age=31536000, immutable

/media/*
  Cache-Control: public, max-age=86400, stale-while-revalidate=604800

/img/*
  Cache-Control: public, max-age=86400, stale-while-revalidate=604800

/the-read/sample/*
  X-Robots-Tag: noindex

/admin/*
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-eval' 'unsafe-inline' blob: https://unpkg.com https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; img-src 'self' data: blob: https://*.githubusercontent.com https://github.com; media-src 'self' data: blob: https://*.githubusercontent.com; font-src 'self' data: https://cdn.jsdelivr.net; connect-src 'self' blob: data: https://api.github.com https://*.githubusercontent.com https://github.com https://api.netlify.com https://unpkg.com https://cdn.jsdelivr.net https://www.githubstatus.com; frame-src 'self' blob:; worker-src 'self' blob:; object-src 'none'; base-uri 'self'; frame-ancestors 'none'
  X-Robots-Tag: noindex, nofollow
  Cache-Control: no-cache
''')


