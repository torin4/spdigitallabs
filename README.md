# SP Digital Labs

Website for SP Digital Labs, the name under which Joseph Suzuki-Parker publishes apps. Live at https://spdigitallabs.app (GitHub Pages, custom domain set in `CNAME`).

Plain static HTML, no build step. Preview locally with `python3 -m http.server` and open http://localhost:8000.

## Layout

- `index.html` - studio home and app list; `ja/index.html` is its Japanese twin
- `style.css`, `email.js` - shared by every page (`email.js` builds the contact address in the browser so it isn't in the page source). Colors, type and spacing follow the SP Digital Labs design system. Every page links it as `/style.css?v=<version>`: when you change `style.css`, bump the version in all pages so browsers don't pair a new page with an old cached stylesheet.
- `fonts/` - self-hosted M PLUS Rounded 1c (headings) and IBM Plex Mono (labels)
- `assets/` - the SP logo tile, app icons, store badges and screenshots; `apple-touch-icon.png` is the iPhone home-screen icon
- One folder per app (`dailyallowance/`, `strata/`, `understory/`, `surfwindow/`, `hanjo/`, `tuck/`, `lift/`, `caloriecount/`, `soracast/`, `longmarch/`, `cortex/`) - its home page plus whichever privacy policy, terms, support and account deletion pages it needs. Japanese twins live under `ja/`. All are generated (see below). `longmarch/` and `cortex/` (English only) are deliberately left off the homepage and sitemap.
- `about/` - the About page
- `blog/` - the blog, linked from the homepage footer
- `404.html` - not-found page

To add an app, add a card to the list in `index.html` and, once it needs legal pages, a folder like `dailyallowance/`.

## Generated pages

The app pages and their policies are built from `_generator/` (Python 3, no dependencies):

    python3 _generator/build.py

Edit the text in `_generator/<app>.py` (English) and `_generator/<app>_ja.py` (Japanese), then rebuild. That regenerates every app page and policy, their Japanese twins under `ja/`, the blog and the About pages. Each page and its twin link to each other with hreflang tags and a language switch in the header. When you change an English page, change its Japanese twin too; for privacy policies and terms, the English version governs. Blog posts are HTML strings in `_generator/blog_posts.py` (Daily Allowance) and `_generator/blog_posts_<app>.py` (Hanjo, Tuck, PeraPera, Lift); add a post there, rebuild, and add its URL to `sitemap.xml`. To give another app posts here, add a `blog_posts_<app>.py`, import it in `_generator/blog.py` and add the app to `APPS` there. Strata, Understory and Surf Window keep their posts on their own sites; the hub lists them from `_generator/external_posts.json`. The homepages (`index.html`, `ja/index.html`) and `404.html` are written by hand. Jekyll skips folders starting with `_`, so `_generator/` is never published.
