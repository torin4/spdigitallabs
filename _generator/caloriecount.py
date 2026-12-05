from chrome import EMAIL, hero, features, feature_rows, build_pages
from caloriecount_policies import PRIVACY, TERMS, SUPPORT, DELETE_ACCOUNT, META
from caloriecount_ja import PAGES_JA

OVERVIEW = hero("caloriecount", "Available on iPhone",
    "Weight loss is simple. So is this app.",
    "People make losing weight complicated. You lose weight when you eat less than you burn. Calorie Count shows you that as one number, and AI estimates your meals from a photo.",
    '<a class="store-badge" href="https://apps.apple.com/app/id6839033824?ct=website"><img src="/assets/badges/app-store-en.svg" alt="Download on the App Store" width="144" height="48"></a><span class="label">Free · Premium optional · Coming soon to Google Play</span>') + """

<section aria-label="Main features">
""" + feature_rows([
    ("/assets/screens/caloriecount-less-in.jpg", "Opening screen that says: put in less than you put out.", "Eat less than you burn", "That is all weight loss is. There are no points to count, no meal plans to follow and no macros to track."),
    ("/assets/screens/caloriecount-today.jpg", "Today screen showing 1,045 kcal under, with 1,165 in and 2,210 out.", "One number on the screen", "The main screen shows how far under or over you are today. Stay under, day after day, and you lose weight."),
    ("/assets/screens/caloriecount-entries.jpg", "Today's list of four foods, added by photo, by description and by typing, with 1,165 kcal in total.", "AI does the counting", "Take a photo of your meal, or describe it in a few words, and AI estimates the calories. You can also type the number yourself."),
    ("/assets/screens/caloriecount-two-weeks.jpg", "Two-week view showing 3,790 kcal under in total, a bar for each day and a weight chart underneath.", "Two weeks at a glance", "A two-week view adds up the days and shows them beside your weight. Tap a day to see what you ate."),
]) + """
</section>

<section aria-labelledby="what-title">
  <h2 id="what-title" class="section-title">More</h2>
""" + features([
    ('What you burn, worked out for you', 'Tell the app about yourself once. It works out what you burn in a day from your size, your steps and your workouts. Steps and weigh-ins can come from Apple Health or Health Connect.'),
    ('Checked against your own weight', 'After two weeks of logging food and weighing in, the app checks its figure against your own numbers.'),
    ('A healthy range to aim for', 'The app shows a range to eat in each day. It is far enough under what you burn to lose weight, and not so far that it costs muscle. It tells you if you are losing weight too fast.'),
    ('Your usual foods, one tap away', 'Foods you have logged before appear when you add a meal. The ones you usually eat at that time of day come first.'),
    ('Your log stays on your phone', 'Everything you log is kept on your phone and works offline. Sign in only if you want a backup or to use a second phone. There are no ads.'),
    ('Free to use', 'Typing in calories is always free and unlimited, and you get one AI estimate a day. Premium removes the daily limit.'),
]) + f"""
</section>

<section aria-labelledby="help-title">
  <h2 id="help-title" class="section-title">Help and policies</h2>
  <ul class="help-list">
    <li><a href="/caloriecount/support.html">Support and questions</a></li>
    <li><a href="/caloriecount/privacy.html">Privacy Policy</a></li>
    <li><a href="/caloriecount/terms.html">Terms of Service</a></li>
    <li><a href="/caloriecount/delete-account.html">Delete your account</a></li>
    <li>The numbers are estimates, not medical advice.</li>
    <li>Questions: {EMAIL}</li>
  </ul>
</section>
"""

PAGES = {
    "index.html": ("Calorie Count", "Weight loss is simple: eat less than you burn. Calorie Count shows that as one number, and AI estimates your meals from a photo. Available on iPhone. Coming soon to Android.", OVERVIEW, "en", "wrap app-page"),
    "support.html": (*META["support"], SUPPORT, "en", "wrap page"),
    "privacy.html": (*META["privacy"], PRIVACY, "en", "wrap page"),
    "terms.html": (*META["terms"], TERMS, "en", "wrap page"),
    "delete-account.html": (*META["delete-account"], DELETE_ACCOUNT, "en", "wrap page"),
}


def build(root):
    build_pages(root, "caloriecount", PAGES, PAGES_JA)
