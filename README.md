# So[Pour] by NewLight: sopour.in

Static website for So[Pour], Srinagar. No database, no server code.

## How it works

- `content/`: everything editors change. The admin page at **sopour.in/admin** writes here.
  - `read/*.md`: notes for The Read (one file per note)
  - `journey.json`: Our Story chapters
  - `gallery.json`: the 14 gallery plates
  - `faq.json`: Good to know questions (also used for Google and AI search)
  - `settings.json`: phone, WhatsApp, email, Instagram, analytics and verification IDs
- `static/`: fixed files copied as they are: styles, scripts, fonts, images, videos, the admin page.
  - `static/img/uploads/`: photos uploaded through the admin page
- `build/`: Python scripts and templates that turn content into pages.
- `dist/`: the finished site. Created by the build, never edited by hand, not stored in Git.

Netlify runs `python3 build/build.py` after every change (see `netlify.toml`) and publishes `dist/`.

## Build locally

```
pip install -r requirements.txt
python3 build/build.py
cd dist && python3 -m http.server 8000
```

## What needs a developer

New sections or layouts, new videos (they are edited into seamless loops first), opening hours (also used by the reservation time slots and the open/closed badge), and floor information on the homepage.
