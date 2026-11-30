from icons import EXTERNAL
from chrome import EMAIL, hero, build_pages
from longmarch_ja import PAGES_JA

GAME_URL = "https://the-long-march.vercel.app/"

PRIVACY = f'''
<h1>Privacy Policy</h1>
<p class="updated">Last updated: November 30, 2026</p>

<p>The Long March is a tower defence game played in a web browser, operated by SP Digital Labs, the name under which Joseph Suzuki-Parker, an independent developer based in Japan, publishes apps ("we", "us"). This policy explains what information The Long March collects, why, who it is shared with, and the choices you have.</p>

<div class="card">
  <p><strong>The short version:</strong> you can play without an account, and then your progress stays in your own browser and we receive nothing about you. If you choose to make an account for cloud saves, we keep your email address and a copy of your game progress so it can follow you between devices. That is all. The game has no ads and no analytics, and we don't sell your data.</p>
</div>

<h2>Information we collect</h2>

<h3>Playing without an account</h3>
<ul>
  <li>Your progress (your upgrades, honours, records, the run you are on and your settings) is saved in your browser's storage on your device. It is not sent to us.</li>
  <li>Clearing your browser's site data, or using "Start over from scratch" in the game, deletes it.</li>
</ul>

<h3>If you make an account for cloud saves</h3>
<ul>
  <li><strong>Email address</strong> and a <strong>user ID</strong>, whether you sign up with an email and password or with Google.</li>
  <li>If you sign in with <strong>Google</strong>, Google also gives us the basic profile attached to that account: your name and the address of your profile picture. We don't use them for anything, and the game doesn't show them.</li>
  <li>If you sign up with a <strong>password</strong>, it is stored only in scrambled (hashed) form by our sign-in provider. We can't read it.</li>
  <li>Your <strong>game progress</strong>: the same data described above, except your sound and speed settings, which stay on your device.</li>
  <li>When your save was last updated.</li>
</ul>

<h3>Device and browser</h3>
<ul>
  <li>The Long March doesn't use your camera, microphone, contacts or location.</li>
  <li>The game has no analytics, advertising or tracking tools.</li>
  <li>The game loads its fonts from Google Fonts, so Google receives your IP address when the page loads.</li>
  <li>Like any website, the services that host the game receive your IP address and browser details when you load it, and keep them briefly in their logs.</li>
</ul>

<h2>How we use it</h2>
<ul>
  <li>To sign you in and keep your progress in step between your devices.</li>
  <li>To send the emails an account needs: confirming your address, and resetting a forgotten password.</li>
  <li>To answer your messages and requests.</li>
</ul>
<p>We don't use your information for advertising, and we don't sell it.</p>

<h2>Where it is stored, and transfers abroad</h2>
<p>Accounts and cloud saves are stored with Supabase, in a data centre in Australia. The game itself is served by Vercel, a company in the United States. Data is encrypted in transit and at rest. These countries' privacy laws differ from Japan's; the providers commit to protecting data under their own policies and contracts, linked below. By making an account, you consent to this transfer.</p>

<h2>Who we share it with</h2>
<p>We share information only with the services that run The Long March:</p>
<ul>
  <li><strong>Supabase</strong>, which handles sign-in and stores accounts and cloud saves. <a href="https://supabase.com/privacy">Supabase privacy</a></li>
  <li><strong>Vercel</strong>, which hosts the game. <a href="https://vercel.com/legal/privacy-policy">Vercel privacy</a></li>
  <li><strong>Google</strong>, if you choose to sign in with Google, and for the fonts the game loads. <a href="https://policies.google.com/privacy">Google privacy</a></li>
</ul>
<p>We may also disclose information if the law requires it.</p>

<h2>How long we keep it</h2>
<ul>
  <li>Your account and cloud save are kept until you delete your account.</li>
  <li>Progress saved in your browser stays there until you clear it.</li>
</ul>

<h2>Your choices and rights</h2>
<ul>
  <li>Play without an account. Nothing is sent to us.</li>
  <li>Sign out at any time on the game's Cloud Save screen. Your progress stays on that device.</li>
  <li>Change a forgotten password with "Forgot your password?" on the same screen.</li>
  <li>Delete your account with "Delete account" on the game's Cloud Save screen. This permanently deletes your account and your cloud save straight away; progress saved in that browser stays until you clear it. If you can't sign in, email us from the address on the account and we will delete it within 30 days.</li>
  <li>Depending on where you live, you may have further rights, such as to see, correct or object to how we use your information, or to complain to a data protection authority. Contact us and we will help.</li>
</ul>

<h2>Children</h2>
<p>The Long March is not directed at children under 13, and we don't knowingly collect their information. If you believe a child has made an account, contact us and we will delete it.</p>

<h2>Changes to this policy</h2>
<p>If we change this policy, we will update the date at the top. For significant changes, we will also say so in the game.</p>

<h2>Contact</h2>
<p>Questions or requests about your privacy: {EMAIL}</p>
<p>This policy is also available in <a href="/ja/longmarch/privacy.html" lang="ja" hreflang="ja">Japanese</a>. If the two versions differ, the English version applies.</p>
'''

TERMS = f'''
<h1>Terms of Use</h1>
<p class="updated">Last updated: November 30, 2026</p>

<p>These terms apply to your use of The Long March, a tower defence game played in a web browser, operated by SP Digital Labs, the name under which Joseph Suzuki-Parker, an independent developer based in Japan, publishes apps ("we", "us"). By playing The Long March or making an account, you agree to these terms. If you don't agree, please don't use it.</p>

<div class="card">
  <p><strong>The short version:</strong> The Long March is free to play and has nothing to buy. An account is optional and only there to save your progress online. The game is still being developed, so things will change, and a save can occasionally be lost or reset. Play fair, and don't interfere with the game or other players' accounts.</p>
</div>

<h2>Who can use The Long March</h2>
<p>You must be at least 13 years old to make an account. If you are under the age of majority where you live, you need a parent or guardian's permission.</p>

<h2>Your account</h2>
<ul>
  <li>An account is optional. You sign in with an email address and password, or with Google. Keep your sign-in details secure; you are responsible for activity on your account.</li>
  <li>Tell us right away if you think someone else has used your account.</li>
  <li>You can sign out or delete your account at any time on the game's Cloud Save screen. Deleting it can't be undone. See our <a href="/longmarch/privacy.html">Privacy Policy</a>.</li>
</ul>

<h2>Your progress and cloud saves</h2>
<ul>
  <li>Without an account, your progress is kept only in your browser. If you clear your browser's data or change device, it is gone.</li>
  <li>With an account, a copy of your progress is kept online so it can follow you between devices. When two devices disagree, the game asks which save to keep; the one you don't choose is replaced.</li>
  <li>The game is in active development. We may rebalance it, change what progress is worth, or, rarely, need to reset saves. Progress has no monetary value and can't be exchanged for anything.</li>
</ul>

<h2>Price</h2>
<p>The Long March is free. There are no purchases, subscriptions or ads in the game. If that ever changes, these terms will be updated first.</p>

<h2>Acceptable use</h2>
<p>Please don't:</p>
<ul>
  <li>use The Long March for anything unlawful;</li>
  <li>access other people's accounts or saves, or interfere with the game or its servers;</li>
  <li>use automated tools to create accounts or to load the servers;</li>
  <li>copy, resell or republish the game or its artwork and music, except where the law allows it.</li>
</ul>
<p>We may suspend or close an account that breaks these terms. Where reasonable, we will tell you first and give you a chance to fix the problem.</p>

<h2>Ownership</h2>
<p>The Long March, including its code, artwork, text and design, belongs to its makers. Its music and sound effects are used under licence from their creators. These terms don't give you any rights in them beyond playing the game.</p>

<h2>Changes and availability</h2>
<p>We work to keep The Long March running, but we can't promise it will always be available or free of errors. We may update, change or stop parts of it, or all of it.</p>

<h2>Disclaimer and limit of liability</h2>
<p>To the extent the law allows, The Long March is provided "as is", and we are not liable for indirect or consequential losses, or for lost or reset game progress. Nothing in these terms limits liability for our intentional misconduct or gross negligence, or any rights you have under consumer protection laws that can't be waived.</p>

<h2>Governing law</h2>
<p>These terms are governed by the laws of Japan. If you are a consumer, you also keep the protection of any mandatory laws of the country where you live.</p>

<h2>Changes to these terms</h2>
<p>If we change these terms, we will update the date at the top. For significant changes, we will also say so in the game. If you keep playing after a change, the new terms apply.</p>

<h2>Contact</h2>
<p>Questions about these terms: {EMAIL}</p>
<p>These terms are also available in <a href="/ja/longmarch/terms.html" lang="ja" hreflang="ja">Japanese</a>. If the two versions differ, the English version applies.</p>
'''

OVERVIEW = hero("longmarch", "Web game",
    "Hold the road. March on.",
    "The Long March is a medieval tower defence game with the shape of a roguelike: pick your route, hold each stop against the raiders, and carry what you win into the next battle. It plays in any web browser, on a phone or a computer, and it is free.",
    f'<a class="button" href="{GAME_URL}">Play The Long March' + EXTERNAL + '</a><span class="label">Free · Works in any browser</span>') + f"""

<section aria-labelledby="help-title">
  <h2 id="help-title" class="section-title">Help and policies</h2>
  <ul class="help-list">
    <li><a href="/longmarch/privacy.html">Privacy Policy</a></li>
    <li><a href="/longmarch/terms.html">Terms of Use</a></li>
    <li>Delete your account on the game's Cloud Save screen, under "Delete account".</li>
    <li>Questions: {EMAIL}</li>
  </ul>
</section>
"""

PAGES = {
    "index.html": ("The Long March", "A medieval tower defence roguelike that plays in any web browser. Free.", OVERVIEW, "en", "wrap app-page"),
    "privacy.html": ("Privacy Policy", "How The Long March collects, uses and protects your information.", PRIVACY, "en", "wrap page"),
    "terms.html": ("Terms of Use", "The terms for playing The Long March and using its cloud saves.", TERMS, "en", "wrap page"),
}

def build(root):
    build_pages(root, "longmarch", PAGES, PAGES_JA)

