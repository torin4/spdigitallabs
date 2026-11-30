from chrome import EMAIL, hero, features, build_pages
from soracast_ja import PAGES_JA

SUPPORT_EMAIL = EMAIL.replace('class="email"', 'class="email" data-subject="SoraCast support"')

PRIVACY = f'''
<h1>Privacy Policy</h1>
<p class="updated">Last updated: November 30, 2026</p>

<p>SoraCast is an iPhone app, with home screen widgets, made by SP Digital Labs, the name under which Joseph Suzuki-Parker, an independent developer based in Japan, publishes apps ("we", "us"). This policy explains what the app uses, where it goes, and the choices you have.</p>

<div class="card">
  <p><strong>The short version:</strong> to show your weather, the app sends your approximate location (rounded to about 1 km) to our server, which asks a weather service for the forecast. We don't store your location, and the app has no account, no analytics, no ads and no tracking.</p>
</div>

<h2>Information the app uses</h2>
<ul>
  <li><strong>Approximate location:</strong> with your permission, the app reads your location at low accuracy and rounds it to two decimal places (about 1 km) before it leaves your phone. It is sent each time the forecast is refreshed.</li>
  <li><strong>Your settings:</strong> the language of the app, and whether you've said you are sensitive to pollen or heat, are sent with the location so the forecast is scored for you.</li>
  <li><strong>Places you search for:</strong> if you look up a city, what you type is sent to our server to find matching places. The weather for a saved place is fetched with that place's coordinates instead of your location.</li>
</ul>
<p>We don't ask for your name, email address or any account, and we don't collect contacts, photos, identifiers for advertising or anything else.</p>

<h2>How it is used</h2>
<p>Our server uses the rounded location to fetch the forecast and air quality for that spot, works out what matters most, and sends the result back to your phone. It does not save your location or the forecast it made for you. Our hosting provider keeps short-lived request logs (which include the internet (IP) address the request came from and the rounded location) to keep the service running and secure.</p>
<p>We don't use any of this for advertising, we don't build a profile of you, and we don't sell data.</p>

<h2>What stays on your phone</h2>
<ul>
  <li>The last forecast, so the app opens instantly and works offline. It is shared with the app's own widgets on your phone.</li>
  <li>Your settings and the places you've saved.</li>
</ul>
<p>Deleting the app removes them.</p>

<h2>The radar map</h2>
<p>When you open the Radar tab, your phone loads the radar images and base map directly: in Japan from the <strong>Japan Meteorological Agency</strong> (JMA) and the <strong>Geospatial Information Authority of Japan</strong> (GSI), and in the United States from <strong>NOAA</strong> and the <strong>U.S. Geological Survey</strong> (USGS). Like any website you visit, they receive your IP address and which map area is shown. Your location is used on your phone to center the map and is not sent to them.</p>

<h2>Who we share it with</h2>
<p>Only the services that run the app:</p>
<ul>
  <li><strong>Vercel</strong>, which hosts our server. <a href="https://vercel.com/legal/privacy-policy">Vercel privacy</a></li>
  <li><strong>Apple (WeatherKit)</strong>, which provides the forecast and next-hour rain. It receives the rounded location from our server, not from your phone, so it doesn't see your IP address. <a href="https://www.apple.com/legal/privacy/">Apple privacy</a></li>
  <li><strong>Open-Meteo</strong>, which provides air quality data and the city search. It receives only the rounded location or the search text, from our server, never your IP address. Neither is stored by us. <a href="https://open-meteo.com/en/terms">Open-Meteo terms</a></li>
  <li><strong>JMA</strong> and <strong>GSI</strong> (Japan) or <strong>NOAA</strong> and <strong>USGS</strong> (United States), government agencies, as described above, only if you open the radar. <a href="https://www.jma.go.jp/jma/en/copyright.html">JMA terms</a> · <a href="https://www.gsi.go.jp/ENGLISH/page_e30286.html">GSI terms</a></li>
</ul>

<h2>Transfers abroad</h2>
<p>Vercel's servers may be in the United States or other countries, Apple may process requests in the United States and other countries, and Open-Meteo runs its service in Europe. The United States has no comprehensive federal privacy law equivalent to Japan's; these providers commit to protecting data under their own policies, linked above. Data is encrypted in transit.</p>

<h2>Your choices</h2>
<ul>
  <li>You can turn location off for the app at any time in your phone's settings. The app then can't load a forecast for where you are, but you can still choose a place by name.</li>
  <li>The app asks for approximate location only. If you have given it precise location, it still rounds before sending.</li>
  <li>Deleting the app removes everything it kept on your phone. We hold nothing about you to delete.</li>
</ul>
<p>If you have chosen to share analytics with app developers in your phone's settings, Apple may give us crash reports and usage statistics that do not identify you. You can turn this off in your phone's privacy settings.</p>

<h2>Children</h2>
<p>The app is not directed at children and collects no information that identifies anyone.</p>

<h2>Changes to this policy</h2>
<p>If we change this policy, we will update the date at the top.</p>

<h2>Contact</h2>
<p>Questions about your privacy: {EMAIL}</p>
<p>This policy is also available in <a href="/ja/soracast/privacy.html" lang="ja" hreflang="ja">Japanese</a>. If the two versions differ, the English version applies.</p>
'''

SUPPORT = f'''
<h1>Support</h1>
<p class="updated">We're happy to help.</p>

<div class="card">
  <h3>Contact us</h3>
  <p>Email {SUPPORT_EMAIL}. We usually reply within two business days. Please include your phone model, its system version, and the area you were checking.</p>
</div>

<h2>Location</h2>

<h3>The app says location is off</h3>
<p>The app needs your approximate location to show your weather. On iPhone, open Settings &gt; Privacy &amp; Security &gt; Location Services, make sure Location Services is on, then choose this app and select While Using the App. The app's Open Settings button takes you there.</p>

<h3>Why approximate location?</h3>
<p>Weather doesn't change from one street to the next, so the app rounds your location to about 1 km before sending it. Precise location is never needed.</p>

<h2>The forecast</h2>

<h3>What does "What matters" show?</h3>
<p>The one thing worth acting on next, such as an umbrella, a coat, a mask or sun protection. In the morning it covers the day ahead. From noon it covers the rest of the afternoon and tonight. From 6 pm it covers tomorrow morning, with anything notable tonight and on the morning commute. Rain starting or stopping within the hour goes on top.</p>

<h3>How often does it update?</h3>
<p>Each time you open the app, and when you pull down on the screen. Widgets update through the day as your phone allows, and switch from today to tomorrow on their own in the evening.</p>

<h3>Where does the data come from?</h3>
<p>Forecasts and next-hour rain come from Apple Weather. Air quality and the city search come from Open-Meteo (CC BY 4.0; place names from GeoNames). The radar comes from the Japan Meteorological Agency in Japan, on a base map from the Geospatial Information Authority of Japan, and from NOAA in the United States, on a base map from the USGS.</p>

<h2>Widgets</h2>

<h3>How do I add a widget?</h3>
<p>On iPhone, touch and hold your Home Screen, tap Edit &gt; Add Widget, and choose the app. Open the app once first so the widget has a forecast to show.</p>

<h3>The widget is blank or out of date</h3>
<p>Open the app to refresh it. If location is off, the widget can't update.</p>

<p>For how your location is handled, read our <a href="/soracast/privacy.html">Privacy Policy</a>.</p>
'''

OVERVIEW = hero("soracast", "iPhone app",
    "The weather that matters next.",
    "Most weather apps show you now, or ten days you can't plan around. This one shows the one thing worth acting on next: an umbrella this afternoon, a coat tonight, sun protection tomorrow. Made in Japan, for anywhere.",
    '<span class="label">Coming soon to the App Store</span>') + f"""

<section aria-labelledby="more-title">
  <h2 id="more-title" class="section-title">Features</h2>
""" + features([
    ('What matters next', 'Rain, cold, heat, air quality and UV, scored for the hours ahead. In the evening it turns to tomorrow morning on its own.'),
    ('Rain within the hour', '"Rain starts in 20 min" when a shower is on its way, and when it will stop.'),
    ('A sky that matches', 'The background follows the weather and the real sunrise and sunset where you are.'),
    ('Quiet widgets', 'Plain black and white widgets for your home screen, with the day ahead at a glance.'),
    ('Rain radar', 'Rain over the last two hours from the Japan Meteorological Agency in Japan (plus the next hour) and NOAA in the United States.'),
    ('Private', 'No account, no ads and no tracking. Your location is rounded to about 1 km and never stored.'),
]) + f"""
</section>

<section aria-labelledby="help-title">
  <h2 id="help-title" class="section-title">Help and policies</h2>
  <ul class="help-list">
    <li><a href="/soracast/support.html">Support</a></li>
    <li><a href="/soracast/privacy.html">Privacy Policy</a></li>
    <li>Questions: {EMAIL}</li>
  </ul>
</section>
"""

PAGES = {
    "index.html": ("SoraCast", "The one thing worth acting on next: rain, cold, heat, air quality and more. A weather app for iPhone, coming soon to the App Store.", OVERVIEW, "en", "wrap app-page"),
    "support.html": ("Support", "Help with location, the forecast and widgets.", SUPPORT, "en", "wrap page"),
    "privacy.html": ("Privacy Policy", "Your approximate location is used to fetch your forecast and is never stored. No account, ads or tracking.", PRIVACY, "en", "wrap page"),
}


def build(root):
    build_pages(root, "soracast", PAGES, PAGES_JA)
