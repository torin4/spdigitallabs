from icons import EXTERNAL
from chrome import EMAIL, hero, features, feature_rows, build_pages
from lift_ja import PAGES_JA

APP = "https://liftjp.web.app"
UPDATED = "November 26, 2026"
PRIVACY_UPDATED = "December 24, 2026"
SUPPORT_EMAIL = EMAIL.replace('class="email"', 'class="email" data-subject="Lift support"')

PRIVACY = f'''
<h1>Privacy Policy</h1>
<p class="updated">Last updated: {PRIVACY_UPDATED}</p>

<p>Lift is a workout log, available as a web app at liftjp.web.app and as apps for iPhone and Android, made by SP Digital Labs, the name under which Joseph Suzuki-Parker, an independent developer based in Japan, publishes apps ("we", "us"). This policy explains what information Lift collects, why, who it is shared with, and the choices you have.</p>

<div class="card">
  <p><strong>The short version:</strong> Lift works without an account, and then nothing you enter leaves your device. If you choose to sign in (with Google, with an email address and password, or in the iPhone app with Apple), your log is also stored in Google Firebase so it can be backed up and kept in step across your devices. Lift Pro, an optional paid plan, builds workouts with AI: what you pick, and a summary of your past week of workouts if you ask it to build on them, is sent to Anthropic to write the routine, and payment is handled by Stripe. Lift Pro is not sold in the iPhone or Android app. Lift has no analytics, advertising or tracking, and we don't sell data. You can export everything, and you can delete your account and everything synced with it from Settings.</p>
</div>

<h2>Information we collect</h2>

<h3>If you don't sign in</h3>
<p>Everything you enter is stored only on your device: in your browser, or inside the app on your phone. We can't see it. That covers:</p>
<ul>
  <li><strong>Your routines:</strong> the exercises you add, with their sets, target reps, rest times and weight steps, or a target time for cardio.</li>
  <li><strong>Your sessions:</strong> the date and length of each workout, the weight and reps of each set, the time and the speed or distance of cardio, sets you skipped, machine setup notes and any other notes you write.</li>
  <li><strong>Your body measurements:</strong> bodyweight, your waist, values from an InBody result sheet such as body fat and muscle mass, and any metrics you add yourself, with the names and units you give them. If you choose to enter them, also your height and sex, which are used only to show the normal ranges for those values.</li>
  <li><strong>Your birth year:</strong> only if you choose to enter it. It is used only to work out the target heart rates shown with cardio exercises, and that is done on your device.</li>
  <li><strong>Your settings:</strong> language, rest time and your weekly set targets.</li>
</ul>
<p>Like any website, the service that hosts Lift (Google Firebase Hosting) receives your IP address and basic details of the request when the app loads, and keeps them in logs for a limited time for security and reliability.</p>

<h3>If you sign in</h3>
<ul>
  <li><strong>Your account:</strong> Firebase Authentication receives your email address, name and profile picture from Google and creates a user ID. If you sign in with Apple in the iPhone app, it receives your name and an email address from Apple instead; if you choose Hide My Email, that is a private relay address that Apple forwards to you. If you sign in with an email address, Firebase Authentication stores that address and a protected (hashed) form of your password, and sends you emails to verify the address and to reset the password when you ask. Lift itself shows only your email address, in Settings. We never see your Google or Apple password, or your Lift password.</li>
  <li><strong>Your log:</strong> the routines, sessions, body measurements, birth year and settings listed above are stored in Cloud Firestore under your user ID. Access rules allow only your own signed-in account to read or change them.</li>
  <li><strong>If you subscribe to Lift Pro:</strong> whether your subscription is active and a Stripe customer ID are stored with your user ID, along with a count of the workouts you have generated this month. Your card details go straight to Stripe; we never see or store them.</li>
  <li><strong>If you generate a workout:</strong> the choices you tap (goal, focus, target muscles, time, equipment, experience), anything you type in the optional note, the names of the exercises in your library, including ones you added yourself, and which of them you have logged most often (up to 12, without counts or weights, so the AI can favour exercises you already do) are sent to Anthropic so its AI model can write the routine. If you choose "My last workout", a summary of the workouts you logged in the past seven days (up to six) is sent too: for each one, how many days ago it was, its name and length, and for each exercise its name, muscle group and equipment, how many sets you did, your typical reps, how many sets fell short of your target, and any note you wrote on that exercise. Your sessions are sent only when you choose "My last workout". Weights, cardio speeds and distances, body measurements, your height, sex and birth year, your name and your email address are never sent. We don't keep a copy of what you send or of the routine, other than the routine you choose to save in your log.</li>
</ul>

<h2>Body measurements</h2>
<p>Body measurements are information about your body. Lift stores them only because you enter them, and uses them only to show them back to you. They are synced only if you sign in. If you would rather they stay on your device, use Lift without signing in, or don't enter them.</p>

<h2>Device and browser</h2>
<ul>
  <li><strong>Stored in your browser:</strong> your log, a copy of the app so it works offline, and, once you sign in, your sign-in and Firebase's own offline copy of your synced data.</li>
  <li><strong>In the iPhone and Android apps:</strong> when a rest ends, Lift can show a notification, and the phone vibrates. The notification is scheduled on your phone; nothing about it is sent to us. You can turn notifications off in your phone's settings.</li>
  <li>Lift doesn't use your camera, microphone, location or contacts. If you leave "Keep screen awake" on, it asks your browser not to lock the screen during a workout.</li>
  <li>Lift has no analytics, advertising or tracking tools, and it loads no outside fonts or scripts, with one exception: Google's Firebase code for signing in and syncing, which is loaded only once you choose to sign in.</li>
</ul>

<h2>How we use it</h2>
<ul>
  <li>To run Lift: show your log, suggest weights from it, back it up and keep your devices in step.</li>
  <li>To provide Lift Pro: build the workouts you ask for, and manage your subscription.</li>
  <li>To keep your account secure.</li>
  <li>To answer your messages and requests.</li>
</ul>
<p>We don't use your information for advertising, and we don't sell it. We can technically open data stored in Firebase in order to run the service. We do that only to fix a problem you have asked us to fix, or if the law requires it.</p>

<h2>Where it is stored, and transfers abroad</h2>
<p>If you sign in, your data is stored in Google Firebase (Authentication and Cloud Firestore), and the app is served by Firebase Hosting. Google may store and process data in the United States or other countries. The United States has no comprehensive federal privacy law equivalent to Japan's. Google commits to protecting data under its own policies and contracts, linked below. Data is encrypted in transit and at rest. By signing in, you consent to this transfer.</p>
<p>If you use Lift Pro, Stripe processes your payment and Anthropic processes the request for each workout you generate. Both are based in the United States and may process data there or in other countries, under their own policies linked below. By subscribing and by generating a workout, you consent to these transfers.</p>

<h2>Who we share it with</h2>
<p>We share information only with the services that run Lift:</p>
<ul>
  <li><strong>Google</strong>, which provides Firebase for hosting, sign-in and storage. <a href="https://firebase.google.com/support/privacy">Firebase privacy</a> · <a href="https://cloud.google.com/terms/data-processing-addendum">Google Cloud data processing terms</a></li>
  <li><strong>Anthropic</strong>, whose AI model writes generated workouts (Lift Pro only). It receives the choices, note, exercise names and most-logged exercises described above, and the summary of your recent workouts if you choose "My last workout". <a href="https://www.anthropic.com/legal/privacy">Anthropic privacy policy</a></li>
  <li><strong>Apple</strong>, if you sign in with Apple in the iPhone app. Apple confirms who you are and gives Firebase your name and email address. <a href="https://www.apple.com/legal/privacy/">Apple privacy policy</a></li>
  <li><strong>Stripe</strong>, which takes payment for Lift Pro. It receives your email address and your card details. <a href="https://stripe.com/privacy">Stripe privacy policy</a></li>
</ul>
<p>We may also disclose information if the law requires it.</p>

<h2>How long we keep it</h2>
<ul>
  <li>On your device: until you delete it, clear your browser's data for the site, or remove the app.</li>
  <li>Synced data: until you delete it or your account. When you delete a session or a measurement it is removed from the cloud, and a note that it was deleted is kept for 90 days so that your other devices remove it too.</li>
  <li>Hosting and sign-in logs: kept by Google for a limited time.</li>
  <li>Subscription status and Stripe customer ID: for as long as you have an account. Stripe keeps payment records for as long as the law requires.</li>
</ul>

<h2>Your choices and rights</h2>
<ul>
  <li>Use Lift without an account. Nothing you enter then leaves your device.</li>
  <li>Save a copy of everything with Settings &gt; Export everything.</li>
  <li>Delete a session or a measurement in the app.</li>
  <li>Delete every routine, session and measurement with Settings &gt; Reset all data. If you are signed in, this deletes the synced copy too.</li>
  <li>Sign out in Settings, and choose whether your log stays on that device.</li>
  <li>Delete your account with Settings &gt; Delete account. This permanently deletes everything synced for your account, and the sign-in itself. If you signed in with Apple, it also ends Lift's access to your Apple ID. If you can't sign in, email us from the address on your account and we will delete it for you.</li>
  <li>Depending on where you live, you may have further rights, such as to see, correct or object to how we use your information, or to complain to a data protection authority. Contact us and we will help.</li>
</ul>

<h2>Children</h2>
<p>Lift is not directed at children under 13, and we don't knowingly collect their information. If you believe a child has given us information, contact us and we will delete it.</p>

<h2>Changes to this policy</h2>
<p>If we change this policy, we will update the date at the top.</p>

<h2>Contact</h2>
<p>Questions or requests about your privacy: {EMAIL}</p>
<p>This policy is also available in <a href="/ja/lift/privacy.html" lang="ja" hreflang="ja">Japanese</a>. If the two versions differ, the English version applies.</p>
'''

TERMS = f'''
<h1>Terms of Service</h1>
<p class="updated">Last updated: {UPDATED}</p>

<p>These terms apply to your use of Lift, a workout log web app made by SP Digital Labs, the name under which Joseph Suzuki-Parker, an independent developer based in Japan, publishes apps ("we", "us"). By using Lift, you agree to these terms. If you don't agree, please don't use it.</p>

<div class="card">
  <p><strong>The short version:</strong> Lift is a training log, not medical advice or coaching. Its suggested weights are worked out from your own log by fixed rules, and you decide what to lift. Your log is yours: you can export it or delete it at any time. Lift is free. Lift Pro is an optional paid plan that builds workouts for you.</p>
</div>

<h2>Suggestions are not medical advice or coaching</h2>
<p>Lift records what you tell it and suggests a next weight from those records. It does not know your health, your injuries, your technique or how a set felt. A suggested weight, a set target or a body measurement range is information, not medical, fitness or nutrition advice.</p>
<p>Training with weights can cause injury. Talk to a doctor before starting or changing a training programme if you have any health concern. Use equipment the way your gym instructs, stop if something hurts, and lift within your ability. You are responsible for your own training and safety.</p>
<p>The same applies to workouts generated with Lift Pro. They are written by an AI model from the choices you make, the exercises in the app, the exercises you log most often and, if you choose "My last workout", a summary of your recent sessions. The model can be wrong, and it does not know your body. Read a generated routine before you save it, change anything that doesn't suit you, and don't rely on it to work around an injury.</p>

<h2>Who can use Lift</h2>
<p>You must be at least 13 years old to use Lift. If you are under the age of majority where you live, you need a parent or guardian's permission.</p>

<h2>Your account</h2>
<ul>
  <li>Signing in is optional and uses Google Sign-In. Lift works without an account.</li>
  <li>Keep your sign-in secure. You are responsible for activity on your account.</li>
  <li>You can delete your account at any time with Settings &gt; Delete account. This can't be undone.</li>
</ul>

<h2>Your log</h2>
<p>Everything you record in Lift belongs to you. You give us permission to store and sync it only as needed to run the app for you, as described in our <a href="/lift/privacy.html">Privacy Policy</a>.</p>
<p>If you don't sign in, your log exists only on your device. Clearing your browser's data, removing the app or losing the device will lose it. Sign in, or save a copy with Settings &gt; Export everything, if it matters to you.</p>

<h2>Acceptable use</h2>
<p>Please don't:</p>
<ul>
  <li>use Lift for anything unlawful;</li>
  <li>access other people's data without permission, or interfere with the app or its servers;</li>
  <li>use automated tools to store data in bulk or otherwise overload the service;</li>
  <li>copy or resell Lift, except where the law allows it.</li>
</ul>
<p>We may suspend or close an account that breaks these terms. Where reasonable, we will tell you first and give you a chance to fix the problem.</p>

<h2>Lift Pro</h2>
<ul>
  <li><strong>What it is:</strong> an optional subscription that lets you generate workouts from the exercise library, up to 40 a month. Everything else in Lift stays free.</li>
  <li><strong>Price:</strong> ¥480 a month, including consumption tax. Payment is by card through Stripe.</li>
  <li><strong>Renewal:</strong> it starts as soon as payment completes and renews every month until you cancel.</li>
  <li><strong>Cancelling:</strong> cancel at any time in Settings &gt; Manage subscription. You keep Lift Pro until the end of the period you have paid for, and you are not charged again.</li>
  <li><strong>Refunds:</strong> payments aren't refunded for partly used periods, except where the law requires it or the service was unavailable because of a fault on our side.</li>
  <li><strong>Seller details:</strong> see the <a href="/lift/tokushoho.html">notice under the Act on Specified Commercial Transactions</a>.</li>
  <li><strong>Changes:</strong> if the price changes, we will tell you before your next renewal, and you can cancel before it applies.</li>
</ul>

<h2>Changes and availability</h2>
<p>Lift is free to use, and Lift Pro is optional. We work to keep it running, but we can't promise it will always be available or free of errors, and we may change or stop it. If we stop offering Lift, we will give reasonable notice where we can, so you can export your log.</p>

<h2>Disclaimer and limit of liability</h2>
<p>To the extent the law allows, Lift is provided "as is", without any promise that its suggestions are right for you, and we are not liable for any injury, loss or damage that results from how you train, or for a log that is lost. Nothing in these terms limits liability for our intentional misconduct or gross negligence, or any rights you have under consumer protection laws that can't be waived.</p>

<h2>Governing law</h2>
<p>These terms are governed by the laws of Japan. If you are a consumer, you also keep the protection of any mandatory laws of the country where you live.</p>

<h2>Changes to these terms</h2>
<p>If we change these terms, we will update the date at the top. If you keep using Lift after a change, the new terms apply.</p>

<h2>Contact</h2>
<p>Questions about these terms: {EMAIL}</p>
<p>These terms are also available in <a href="/ja/lift/terms.html" lang="ja" hreflang="ja">Japanese</a>. If the two versions differ, the English version applies.</p>
'''

SUPPORT = f'''
<h1>Support</h1>
<p class="updated">We're happy to help.</p>

<div class="card">
  <h3>Contact us</h3>
  <p>Email {SUPPORT_EMAIL}. We usually reply within two business days. Please tell us which phone and browser you use, and what you were doing when the problem happened.</p>
</div>

<h2>Getting started</h2>

<h3>How do I start?</h3>
<p>Open Lift. Sign in with Google, or tap "Continue without an account"; you can sign in later from Settings. Then tap New routine and add your machines in the order you use them. Or tap "Start from a sample machine circuit" for a ten-station routine you can edit. Then tap Start workout.</p>

<h3>How do I put Lift on my home screen?</h3>
<p>On iPhone, open Lift in Safari, tap the Share button, then Add to Home Screen. On Android, open it in Chrome, tap the menu, then Add to Home screen or Install app. Lift then opens full screen like any other app.</p>

<h3>Do I need an account?</h3>
<p>No. Lift works fully without one, and everything is saved on your device. Signing in is only for backing up your log and using it on more than one device.</p>

<h3>Does it work without a connection?</h3>
<p>Yes. After the first visit Lift opens and saves with no signal. If you are signed in, anything you log offline is synced when you are back online.</p>

<h2>Logging a workout</h2>

<h3>How do I log a set?</h3>
<p>The suggested weight is already filled in, and the reps box shows your target. Tap the check to log the set at those numbers and start the rest timer. To change a number, tap it first.</p>

<h3>How do I skip a set or a station?</h3>
<p>Tap the set number to mark that set as skipped, or tap Skip at the top of a station to skip all of it. Skipped sets are recorded as skipped and left out of your averages. If you skip part of an exercise, the next suggestion keeps the same weight until you finish every set. If you skip all of it, the suggestion works from the last session where you did it.</p>

<h3>I closed the app in the middle of a workout</h3>
<p>Open it again. Lift returns to the station you were on, with your sets, the clock and the rest timer as you left them.</p>

<h3>How do I fix a past workout, or add one I forgot to log?</h3>
<p>Open History, tap the session, then tap Edit this session. To add an old workout, tap "Log a past workout" in History and choose its date.</p>

<h3>My exercise isn't in the list</h3>
<p>Type its name in the search box when you add an exercise. If nothing matches, Lift offers to create it.</p>

<h2>Suggested weights</h2>

<h3>Where does the suggested weight come from?</h3>
<p>From your own log for that machine: what you lifted last time, whether every set reached the target, and whether you have been stuck at the same weight. Tap Why on the suggestion to see the sessions and the rule it used. Settings &gt; About &gt; Science and sources lists the research behind these rules, and says where a rule is our own judgment call.</p>

<h3>The suggestion isn't right for me today</h3>
<p>Type the weight you want. A suggestion never locks you in, and next time Lift works from what you actually did.</p>

<h3>The weight goes up by the wrong amount</h3>
<p>Machines differ. Tap Edit on the routine and change Step for that exercise to match its weight stack.</p>

<h2>Sync and accounts</h2>

<h3>How do I back up my log, or use it on two devices?</h3>
<p>Open Settings and tap "Sign in with Google". Your log is backed up, and kept in step on every device where you sign in with the same account.</p>

<h3>What happens when I sign out?</h3>
<p>Lift asks whether to keep your log on that device or remove it from the device. Nothing is deleted from your account either way.</p>

<h3>Someone else signed in on my device</h3>
<p>If a different Google account signs in on a device that already holds a log, Lift asks before it does anything. It never mixes two people's logs.</p>

<h3>Settings says "Not syncing"</h3>
<p>Your log is still saved on the device. Check your connection, then open Settings and tap Sync to try again.</p>

<h3>How do I delete my account?</h3>
<p>Open Settings and tap Delete account. This deletes everything synced for your account, and the sign-in itself. For your security it only works shortly after signing in, so you may be asked to sign out and sign in again first. The copy on your device is kept; use "Reset all data" to remove that too. If you can't sign in, email us from the address on your account and we will delete it for you.</p>

<h2>Lift Pro</h2>

<h3>What is Lift Pro?</h3>
<p>An optional subscription, ¥480 a month. It adds "Generate with AI": pick a goal, a time and your equipment, add a note if you like, and Lift builds a routine from the exercise library. Or have it build on your last workout instead. Each exercise comes with the reason it was chosen. Nothing is saved until you tap Save, and you can change anything first. Logging, suggested weights and sync stay free.</p>

<h3>How does "My last workout" work?</h3>
<p>In Generate a workout, set "Based on" to "My last workout". Lift looks at the workouts you logged in the past seven days and fills in the other choices: the same kind of workout, judged from your reps; the time and equipment of your last session; and a focus on what the week missed, leaving alone anything you worked hard in the last two days. You can change any choice, or set Focus to "AI picks". The AI is asked to avoid heavy work on muscles that are still recovering and to go lighter where your sets fell short. The workout opens with one line on how it follows from last time.</p>

<h3>It says there isn't enough to build from</h3>
<p>"My last workout" needs at least one logged workout. If your last one was more than five days ago, Lift says you are most likely recovered and builds a regular workout from your choices instead. Either way you still get a workout.</p>

<h3>How do I subscribe?</h3>
<p>Sign in, then tap "Generate with AI" on the home screen, or "Get Lift Pro" in Settings. Payment is by card on a page run by Stripe.</p>

<h3>How do I cancel, or change my card?</h3>
<p>Open Settings and tap "Manage subscription". You keep Lift Pro until the end of the period you have paid for.</p>

<h3>I've used all my workouts for the month</h3>
<p>Lift Pro includes 40 generated workouts a month. The count starts again on the 1st. Routines you have already saved are yours to keep and use.</p>

<h2>Your data</h2>

<h3>How do I save a copy of my data?</h3>
<p>Settings &gt; Export everything saves your routines, sessions, measurements and settings as one file. "Import a backup" puts a saved file back.</p>

<h3>How do I erase everything?</h3>
<p>Settings &gt; Reset all data deletes every routine, session and measurement on the device, and in your account too if you are signed in.</p>

<p>For the details, read our <a href="/lift/privacy.html">Privacy Policy</a>.</p>
'''

TOKUSHOHO = f'''
<h1>Notice under the Act on Specified Commercial Transactions</h1>
<p class="updated">Last updated: {UPDATED}</p>

<p>This notice covers Lift Pro, the paid subscription in Lift. The Japanese version, <a href="/ja/lift/tokushoho.html" lang="ja" hreflang="ja">特定商取引法に基づく表記</a>, is the legal notice; this page is a translation.</p>

<h2>Seller</h2>
<p>Joseph Torin Suzuki-Parker (trading as SP Digital Labs)</p>

<h2>Person responsible</h2>
<p>Joseph Torin Suzuki-Parker</p>

<h2>Address</h2>
<p>Chiba, Japan. The full address is disclosed without delay on request.</p>

<h2>Phone number</h2>
<p>Disclosed without delay on request. Please contact us by email.</p>

<h2>Email</h2>
<p>{SUPPORT_EMAIL}</p>

<h2>Price</h2>
<p>Lift Pro monthly plan: ¥480 (tax included)</p>

<h2>Other charges</h2>
<p>You pay your own internet connection costs.</p>

<h2>Payment method</h2>
<p>Credit or debit card, processed by Stripe.</p>

<h2>When you are charged</h2>
<p>The first month is charged when you subscribe. After that it renews and is charged automatically every month.</p>

<h2>When the service starts</h2>
<p>As soon as payment completes.</p>

<h2>Cancelling</h2>
<p>Cancel at any time in the app under Settings &gt; Manage subscription. You keep Lift Pro until the end of the period you have paid for, and you are not charged from the next renewal date.</p>

<h2>Returns and refunds</h2>
<p>Because this is a digital service, payments aren't refunded once you have subscribed, except where the law requires it or the service could not be provided because of a fault on our side.</p>

<h2>Supported environment</h2>
<p>A current version of Chrome, Safari, Edge or Firefox, on iPhone, Android or a computer.</p>

<p>See also the <a href="/lift/terms.html">Terms of Service</a> and <a href="/lift/privacy.html">Privacy Policy</a>.</p>
'''

OVERVIEW = hero("lift", "Web app",
    "Log the set in one tap. Know the next weight.",
    "Lift is for people who like to keep track of their training. Log each set in one tap, build your own routines, and follow your body measurements over time. Before every exercise it suggests a weight from your own history and shows you why. With Lift Pro, AI builds new workouts for you from the goal, time and equipment you choose, or to complement what you trained last.",
    f'<a class="button" href="{APP}/">Open Lift' + EXTERNAL + '</a><span class="label">Free · No account needed · Coming soon to the App Store and Google Play</span>') + """

<section aria-label="Main features">
""" + feature_rows([
    ("/assets/screens/lift-log.jpg", "A workout on station 5 of 10, the chest press. Two of three sets are ticked and a rest timer is counting down.", "One tap logs the set", "The suggested weight is filled in before you start, and the reps box shows your target. Tap the check and the set is logged and the rest timer starts. Change a number only when it changed. You can skip a set or a whole exercise, and Lift records it as skipped, not as a zero."),
    ("/assets/screens/lift-why.jpg", "A suggested weight of 47.5 kg for the pec deck, opened to show why: last time the final set dropped to 37.5 kg, so keep the weight and finish the last set.", "A suggestion that shows its reasoning", "Before each exercise Lift suggests a weight from what you actually did. Reach the target on every set and it adds one step. Fall short on the last set and it holds. Stay stuck for several sessions and it eases off. Tap Why to see the sessions and the rule it used. It is only a suggestion: type another number and Lift goes with yours."),
    ("/assets/screens/lift-ai.jpg", "The Generate a workout screen: tiles for goal, focus, time and equipment, with Build muscle, Upper body and 45 minutes selected, and a Generate workout button.", "AI builds the workout", "Tell Lift what you want: a goal, the part of the body, how long you have and the equipment you can use. Add a note in your own words if you like, such as an exercise to avoid. Or pick \"My last workout\" and the choices fill in from your past week, so the new workout complements it. One tap and AI puts together a routine from the exercise library. Part of Lift Pro."),
    ("/assets/screens/lift-ai-draft.jpg", "An AI draft called Upper Body Strength in the routine builder. Each exercise shows a one-line reason, with its sets, reps and rest ready to adjust.", "A draft you can read and change", "The workout arrives as a draft, not a finished plan. Every exercise comes with the reason it was chosen, and you can reorder, swap or remove anything, or change the sets and reps, before you save. Exercises you have logged before show the weight to start at, from your own log. After that it is a routine like any other."),
    ("/assets/screens/lift-history.jpg", "The history of the chest press: working weight rising from 45 kg to 52.5 kg over five weeks, with each session's sets listed below.", "Every exercise, over time", "Pick an exercise and see its working weight session by session, with every set underneath."),
    ("/assets/screens/lift-map.jpg", "The Stats screen: a front and back body map. Chest, back, shoulders and quads are in range, hamstrings are under target, and a Train these 4 button sits below the list of muscles most behind.", "See which muscles need work", "Stats counts your sets for each muscle over the last seven days and shades a body map: red for under your target, green for in range, orange for over. Exercises that help, like triceps in a bench press, count as half a set. With Lift Pro, one tap on Train these sends the muscles that are most behind to the AI, and it builds a workout aimed at them."),
    ("/assets/screens/lift-ja.jpg", "The same workout screen in Japanese, with the English name of the exercise shown under the Japanese one.", "English and Japanese", "Switch the whole app between English and Japanese, coaching notes included. Lift can also show both at once, with the second language under each exercise name. That helps when your gym labels things in the other one."),
]) + """
</section>

<section aria-labelledby="more-title">
  <h2 id="more-title" class="section-title">More</h2>
""" + features([
    ('Builds on your last workout', 'Pick "My last workout" in the AI builder and it reads your past week: the kind of workout you have been doing, your usual time and equipment, and what the week missed. Muscles you worked hard in the last two days are left alone. The draft opens with one line on how it follows from last time. Part of Lift Pro.'),
    ('Your own routines', 'Build routines from a library of more than 170 exercises: barbell, dumbbell, machine, cable and bodyweight. Add your own exercises, and set the sets, reps, rest and weight step for each.'),
    ('It remembers your setup', 'Note a seat height, a pin position or a grip once. It is waiting on the same exercise next session.'),
    ('Works with no signal', 'Everything is saved on your phone first, so it works where there is no signal. A workout in progress survives the app being closed.'),
    ('Opens like an app', 'Add Lift to your home screen from your browser and it opens full screen. Apps for iPhone and Android are coming soon to the App Store and Google Play.'),
    ('Sync if you want it', 'Sign in with Google to back up your log and use it on your other devices. Without an account, nothing leaves your phone.'),
    ('Body measurements', 'Enter the numbers from an InBody result sheet, or just your bodyweight, and follow weight, body fat and muscle over time.'),
    ('Your data is yours', 'Export everything as a file whenever you like. Delete your account, and everything synced with it, from Settings.'),
    ('Science and sources', 'Settings &gt; About lists the research behind how Lift suggests weights and builds workouts, with links to the studies. Where a rule is our own judgment call, it says so.'),
]) + f"""
</section>

<section aria-labelledby="plans-title">
  <h2 id="plans-title" class="section-title">Plans</h2>
  <div class="plans">
    <div class="plan"><h3>Free</h3><span class="price">Free</span><p>Logging, your own routines, suggested weights, history and stats, body measurements, and sync across your devices. No account needed to start.</p></div>
    <div class="plan"><h3>Lift Pro</h3><span class="price">¥480<small> / month</small></span><p>Everything in Free, plus AI-built workouts from your own choices, to complement your last workout, or to train the muscles your week missed: up to 40 a month, each with its reasons and fully editable before you save.</p></div>
  </div>
  <p class="plans-note">The price includes tax. Billed in Japanese yen through Stripe. Lift Pro renews monthly until you cancel; cancel any time in Settings and keep it through the period you have paid for.</p>
</section>

<section aria-labelledby="help-title">
  <h2 id="help-title" class="section-title">Help and policies</h2>
  <ul class="help-list">
    <li><a href="/lift/support.html">Support</a></li>
    <li><a href="/lift/privacy.html">Privacy Policy</a></li>
    <li><a href="/lift/terms.html">Terms of Service</a></li>
    <li><a href="/lift/tokushoho.html">Notice under the Act on Specified Commercial Transactions</a></li>
    <li>Lift is a training log, not medical advice or coaching.</li>
    <li>Questions: {EMAIL}</li>
  </ul>
</section>
"""

DELETE_ACCOUNT = f'''
<h1>Delete your account</h1>
<p class="updated">Last updated: {UPDATED}</p>

<div class="card">
  <p>Deleting your Lift account permanently removes the account and everything synced with it from our servers. It can't be undone.</p>
</div>

<h2>Delete in the app</h2>
<ol>
  <li>Open Lift and go to <strong>Settings</strong>.</li>
  <li>Under Account &amp; sync, tap <strong>Delete account</strong> and confirm.</li>
  <li>If it asks you to sign in again, sign out, sign back in, and delete within a few minutes. This proves it's you.</li>
</ol>
<p>Your account is deleted right away, along with everything listed below. The same steps work in the iPhone app, the Android app and the website.</p>

<h2>Can't open the app?</h2>
<p>Email <a class="email" data-subject="Delete my Lift account" href="support.html">support [at] spdigitallabs [dot] app</a> from the email address on your account, and say you want your account deleted. If you used Sign in with Apple with a hidden email, tell us roughly when you signed up instead. We will confirm and delete it within 30 days.</p>

<h2>What gets deleted</h2>
<ul>
  <li>Your account and sign-in details. If you signed in with Apple, Lift's access to your Apple ID is also ended.</li>
  <li>Your synced log: routines, workouts, body measurements and settings</li>
  <li>Your Lift Pro record and your count of generated workouts</li>
</ul>

<h2>What stays</h2>
<p>The log on your phone or browser is not removed, so you can keep using Lift without an account. To remove it too, use Settings &gt; Reset all data, or delete the app.</p>
<p>A Lift Pro subscription is billed by Stripe. Deleting your account does not cancel it by itself: cancel it first under Settings &gt; Manage subscription on the website, or email us.</p>
'''

PAGES = {
    "delete-account.html": ("Delete your account", "How to delete your Lift account and the data synced with it.", DELETE_ACCOUNT, "en", "wrap page"),
    "index.html": ("Lift", "A workout log: record sets in one tap, build your own routines, track body measurements, and get a suggested next weight that shows its reasoning. Optional AI-built workouts with Lift Pro. English and Japanese. Coming soon to iPhone and Android.", OVERVIEW, "en", "wrap app-page"),
    "support.html": ("Support", "Help with Lift: getting started, logging a workout, suggested weights, sync and your data.", SUPPORT, "en", "wrap page"),
    "privacy.html": ("Privacy Policy", "Lift works without an account and keeps your log on your device. If you sign in, it is synced through Google Firebase. No analytics or ads.", PRIVACY, "en", "wrap page"),
    "tokushoho.html": ("Specified Commercial Transactions notice", "Seller, price, payment, cancellation and refund details for Lift Pro, as required by Japan's Act on Specified Commercial Transactions.", TOKUSHOHO, "en", "wrap page"),
    "terms.html": ("Terms of Service", "The terms for using Lift, a free workout log. Its suggestions are not medical advice or coaching.", TERMS, "en", "wrap page"),
}


def build(root):
    build_pages(root, "lift", PAGES, PAGES_JA)
