"""Rebuild the generated app and policy pages.

    python3 _generator/build.py

Writes into the site folder (the parent of _generator/). Generated:
  dailyallowance/{index,support,privacy,terms,delete-account}.html
  strata/index.html
  understory/{index,privacy,terms,legal-notice}.html
  hanjo/{index,privacy,terms,legal-notice}.html
  perapera/index.html (its policies are on the app's own site)
  surfwindow/{index,privacy,terms}.html, plus redirects at privacy-ja.html
    and terms-ja.html (the Surf Window app links them)
  tuck/{index,support,privacy}.html
  soracast/{index,support,privacy}.html
  lift/{index,support,privacy,terms}.html
  longmarch/{index,privacy,terms}.html (a game hosted elsewhere; not listed on
    the homepage or in the sitemap, the pages exist for its sign-in and policies)
  cortex/{index,privacy}.html (a private app; English only, not listed on the
    homepage or in the sitemap, the pages exist for its Google sign-in)
  caloriecount/{index,support,privacy,terms,delete-account}.html
  ja/<app>/... : the Japanese twin of each of those pages, except the
    legal notices, which are already in Japanese. Japanese text is in
    <app>_ja.py; keep it saying the same as the English. On privacy
    policies and terms, the English version governs.
  blog/index.html and blog/<slug>.html (posts are in blog_posts.py and
    blog_posts_<app>.py; English only)
  about/index.html and ja/about/index.html
The homepages (index.html, ja/index.html) and 404.html are written by hand. When style.css changes, bump
CSS_VERSION in chrome.py and the ?v= on the hand-written pages to match.
Jekyll skips folders starting with "_", so this folder is never published.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import about, blog, caloriecount, cortex, dailyallowance, hanjo, lift, longmarch, perapera, strata, surfwindow, tuck, understory, soracast  # noqa: E402

# perapera is hidden while its Supabase project is paused; add it back here,
# to blog.py and to the homepages and sitemap to bring it back.
for module in (caloriecount, cortex, dailyallowance, hanjo, lift, longmarch, strata, surfwindow, tuck, understory, soracast, blog, about):
    module.build(ROOT)
print("Rebuilt app pages in", ROOT)
