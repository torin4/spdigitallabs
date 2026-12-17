"""Cortex: a private, single-user app. Unlisted. These pages exist for its Google sign-in (read Gmail, save drafts, send approved replies)."""
from chrome import EMAIL, hero, build_pages

PRIVACY = f'''
<h1>Privacy Policy</h1>
<p class="updated">Last updated: December 17, 2026</p>

<p>Cortex is a personal assistant made by SP Digital Labs, the name under which Joseph Suzuki-Parker, an independent developer based in Japan, publishes apps. It runs on its owner's own computer and is built for the owner's own use. It is not offered to the public.</p>

<div class="card">
  <p><strong>The short version:</strong> Cortex can read Gmail, save a reply as a draft, and send a reply when the owner approves it. It never sends on its own, and it does not change or delete received mail. What it reads is stored encrypted on the owner's computer. There is no Cortex server, and SP Digital Labs collects nothing through it. It has no ads or analytics, and no data is sold.</p>
</div>

<h2>Google data Cortex uses</h2>
<p>With permission, given on Google's own sign-in page, Cortex asks for two Gmail permissions:</p>
<ul>
  <li>Read access (<code>gmail.readonly</code>), to read messages from about the last 180 days: who they are from and to, the subject, the date, the labels and the text. It does not open attachments.</li>
  <li>Managing drafts and sending (<code>gmail.compose</code>), to save or update a reply the owner asked for, and to send it. Google has no smaller permission that covers drafts. This one is optional: without it, Cortex only reads.</li>
</ul>
<p>A reply is sent only after the owner sees its text and recipient, presses Send and then confirms. It goes to the person in the original conversation.</p>

<h2>How it is used</h2>
<ul>
  <li>To show conversations waiting for a reply, promises and due dates, and bills or payments.</li>
  <li>To search and answer the owner's questions about their own mail, using an AI model that runs on the owner's own computer.</li>
  <li>To draft replies for the owner to edit, save or send.</li>
</ul>
<p>It is not used for advertising, sold, or used to train AI models.</p>

<h2>Where it is stored</h2>
<ul>
  <li>Messages are kept in an encrypted database on the owner's computer. The database key and the Google sign-in token are kept in that computer's keychain.</li>
  <li>The owner's own paired devices can view it over a private, encrypted connection. Other people can't.</li>
</ul>

<h2>Who it is shared with</h2>
<p>No one by default, other than the recipient of a reply the owner sends, which goes through Gmail. Cortex has an optional feature, off unless the owner turns it on, that sends short excerpts needed to answer a question to an AI model run by <a href="https://tinfoil.sh/privacy">Tinfoil</a> in a protected environment. Cortex first removes details it recognises, such as email addresses, links, passwords and account numbers, and never sends messages it recognises as sign-in codes or password resets. Cortex keeps a record of everything it sends.</p>

<h2>Google API Limited Use</h2>
<p>Cortex's use and transfer to any other app of information received from Google APIs will adhere to the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>

<h2>How long it is kept, and how to remove it</h2>
<ul>
  <li>Messages deleted in Gmail within the last 180 days stop appearing in Cortex after its next sync. An earlier copy can remain in the encrypted database until the database is deleted.</li>
  <li>Deleting the database from the computer removes everything Cortex has stored.</li>
  <li>Access can be withdrawn at any time in <a href="https://myaccount.google.com/connections">Google Account connections</a>.</li>
</ul>

<h2>Changes to this policy</h2>
<p>If this policy changes, the date at the top will be updated.</p>

<h2>Contact</h2>
<p>Questions about privacy: {EMAIL}</p>
'''

OVERVIEW = hero("cortex", "Private app",
    "A private assistant for one person.",
    "Cortex brings its owner's email, budget and journal together on their own computer, shows what needs attention and answers questions about it. It reads Gmail, and sends a reply only when its owner approves it. It is a personal project and isn't available to download.",
    '<a class="button" href="/cortex/privacy.html">Read the privacy policy</a>')

PAGES = {
    "index.html": ("Cortex", "A private personal assistant that runs on its owner's own computer.", OVERVIEW, "en", "wrap app-page"),
    "privacy.html": ("Privacy Policy", "What Cortex reads, where it is kept and how to remove it.", PRIVACY, "en", "wrap page"),
}


def build(root):
    build_pages(root, "cortex", PAGES)
