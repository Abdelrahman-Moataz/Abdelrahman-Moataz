# -*- coding: utf-8 -*-
"""Compose README.md in the Mervin Praison shape with Abdelrahman's content.

Run from anywhere: python3 scripts/build_readme.py (rewrites README.md at the repo root).

Every link here was opened and returned 200 on 1 January 2027, and every
screenshot is a real capture of the app it sits under.
"""
import os

APPS = [
    dict(name="Hams", kind="Web &middot; APK", img="hams",
         alt="Hams: a bedtime story playing at night, the title and the first lines in Arabic",
         href="https://abdelrahman-moataz.github.io/Hams/",
         text="A story at bedtime in one tap, read aloud in Arabic or English while you leave the room.",
         links=[("APK", "https://github.com/Abdelrahman-Moataz/Hams/releases/latest"),
                ("Code", "https://github.com/Abdelrahman-Moataz/Hams")]),
    dict(name="EggQuest", kind="Play &middot; APK", img="eggquest",
         alt="EggQuest: a level in play, the bird between green pipes with the score at the top",
         href="https://abdelrahman-moataz.github.io/EggFlap-Level-Journey/",
         text="Five spare minutes, one tap to flap: 200 levels that get harder without ever asking you to sign up.",
         links=[("APK", "https://github.com/Abdelrahman-Moataz/EggFlap-Level-Journey/releases/download/latest-apk/eggflap.apk"),
                ("Code", "https://github.com/Abdelrahman-Moataz/EggFlap-Level-Journey")]),
    dict(name="SeedRoad", kind="Web &middot; APK", img="seedroad",
         alt="SeedRoad: an idea check scoring a marketplace idea, with the weak parts named",
         href="https://abdelrahman-moataz.github.io/Ideaforge/",
         text="Type the messy version of your idea and find out what is weak about it before you spend a week building.",
         links=[("APK", "https://github.com/Abdelrahman-Moataz/Ideaforge/releases/download/latest-apk/ideaforge.apk"),
                ("Code", "https://github.com/Abdelrahman-Moataz/Ideaforge")]),
    dict(name="KnowOthers", kind="Web", img="knowothers",
         alt="KnowOthers: a searchable list of people with star ratings",
         href="https://b-fh-bbc87.web.app",
         text="Rate the people you actually know, not strangers, and see how the people you trust score them.",
         links=[("Code", "https://github.com/Abdelrahman-Moataz/KnowOthers")]),
    dict(name="Fahem", kind="Web &middot; APK", img="fahem",
         alt="Fahem: today's situation in Egyptian Arabic with three replies to choose from",
         href="https://abdelrahman-moataz.github.io/fahem/",
         text="Read what a situation actually means before you answer: three replies, and what each one costs you.",
         links=[("APK", "https://github.com/Abdelrahman-Moataz/fahem/releases/latest"),
                ("Code", "https://github.com/Abdelrahman-Moataz/fahem")]),
    dict(name="Qataf", kind="Web", img="qataf",
         alt="Qataf: a link or a phrase going in, and the columns and pages of the table coming out",
         href="https://abdelrahman-moataz.github.io/qataf/",
         text="Paste a link or a search phrase and get an editable Excel table of the listings, instead of copying rows by hand.",
         links=[("Code", "https://github.com/Abdelrahman-Moataz/qataf")]),
    dict(name="Tarot", kind="Web &middot; APK", img="tarot",
         alt="Tarot: the deck's home screen in Arabic, with the spread you can ask for",
         href="https://abdelrahman-moataz.github.io/Tarot/",
         text="Draw a spread and get the reading in Egyptian Arabic, so the cards mean something without a translation app.",
         links=[("APK", "https://github.com/Abdelrahman-Moataz/Tarot/releases/download/latest-apk/app-release.apk"),
                ("Code", "https://github.com/Abdelrahman-Moataz/Tarot")]),
    dict(name="Super Geidi", kind="Play &middot; APK", img="supergeidi",
         alt="Super Geidi: the Arabic title screen with the farmer and the start button",
         href="https://abdelrahman-moataz.github.io/super-geidi/",
         text="A hundred levels of platforming with an Arabic interface: pick a level, jump, and it saves where you stopped.",
         links=[("APK", "https://github.com/Abdelrahman-Moataz/super-geidi/releases/latest"),
                ("Code", "https://github.com/Abdelrahman-Moataz/super-geidi")]),
    dict(name="Bashraf", kind="APK", img="bashraf",
         alt="The Bashraf app icon",
         href="https://github.com/Abdelrahman-Moataz/Bashraf/releases/latest",
         text="Your own music library, browsed like a printed record catalogue and playing with no connection.",
         links=[("Code", "https://github.com/Abdelrahman-Moataz/Bashraf")]),
    dict(name="Coverage agent", kind="Tool &middot; Web", img="coverage",
         alt="The coverage agent: peak requirement, shift hours, a coverage chart and the shift plan",
         href="https://abdelrahman-moataz.github.io/wfm-coverage-agent/",
         text="Work out how many people a shift actually needs, and see the gaps in the plan, without opening a spreadsheet.",
         links=[("Code", "https://github.com/Abdelrahman-Moataz/wfm-coverage-agent")]),
]


def app_cell(app):
    links = ' &middot; '.join('<a href="%s">%s</a>' % (u, t) for t, u in app["links"])
    return (
        '    <td align="center" width="50%%" valign="top">\n'
        '      <a href="%s"><img src="assets/apps/%s.png" width="200" alt="%s"/></a><br/>\n'
        '      <b>%s</b> &middot; <sub>%s</sub><br/>\n'
        '      <sub>%s</sub><br/>\n'
        '      <sub>%s</sub>\n'
        '    </td>\n'
        % (app["href"], app["img"], app["alt"], app["name"], app["kind"], app["text"], links))


def app_grid():
    rows = []
    for i in range(0, len(APPS), 2):
        rows.append("  <tr>\n" + app_cell(APPS[i]) + app_cell(APPS[i + 1]) + "  </tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


TECH = {
    "Languages & Frameworks": [
        ("Flutter", "02569B", "flutter", "white", "https://flutter.dev"),
        ("Dart", "0175C2", "dart", "white", "https://dart.dev"),
        ("Godot", "478CBF", "godotengine", "white", "https://godotengine.org"),
        ("React", "61DAFB", "react", "black", "https://react.dev"),
        ("TypeScript", "3178C6", "typescript", "white", "https://www.typescriptlang.org"),
        ("JavaScript", "F7DF1E", "javascript", "black", "https://developer.mozilla.org/docs/Web/JavaScript"),
    ],
    "Backend & Data": [
        ("Firebase", "FFCA28", "firebase", "black", "https://firebase.google.com"),
        ("Supabase", "3FCF8E", "supabase", "white", "https://supabase.com"),
        ("Python", "3776AB", "python", "white", "https://www.python.org"),
        ("REST APIs", "6E6E6E", "swagger", "white", "https://swagger.io"),
        ("Gemini", "8E75B2", "googlegemini", "white", "https://ai.google.dev"),
        ("WooCommerce", "96588A", "woocommerce", "white", "https://woocommerce.com"),
    ],
    "Delivery & Tooling": [
        ("GitHub Actions", "2088FF", "githubactions", "white", "https://github.com/features/actions"),
        ("GitHub Pages", "181717", "github", "white", "https://pages.github.com"),
        ("Vercel", "000000", "vercel", "white", "https://vercel.com"),
        ("Git", "F05032", "git", "white", "https://git-scm.com"),
        ("Postman", "FF6C37", "postman", "white", "https://www.postman.com"),
        ("Android", "3DDC84", "android", "white", "https://developer.android.com"),
    ],
}


def tech_block():
    groups = []
    for group, items in TECH.items():
        anchors = []
        for name, colour, logo, lc, href in items:
            url = "https://img.shields.io/badge/%s-%s?style=for-the-badge&logo=%s&logoColor=%s" % (
                name.replace(" ", "_"), colour, logo, lc)
            anchors.append('  <a href="%s"><img src="%s" alt="%s"/></a>' % (href, url, name))
        groups.append("**%s**\n\n<p align=\"left\">\n%s\n</p>" % (group, "\n".join(anchors)))
    return "\n\n".join(groups)


README = """![Abdelrahman Moataz, Flutter developer: one Dart codebase, an Android build and a web build](assets/hero.svg)

<h1 align="center">Hi, I'm Abdelrahman Moataz 👋</h1>

<p align="center">
  Flutter developer in 6th of October City, Egypt. One Dart codebase, built twice: an Android APK and a web build, both online.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white" alt="Flutter"/>
  <img src="https://img.shields.io/badge/Dart-0175C2?style=for-the-badge&logo=dart&logoColor=white" alt="Dart"/>
  <img src="https://img.shields.io/badge/Firebase-FFCA28?style=for-the-badge&logo=firebase&logoColor=black" alt="Firebase"/>
  <img src="https://img.shields.io/badge/Supabase-3FCF8E?style=for-the-badge&logo=supabase&logoColor=white" alt="Supabase"/>
  <img src="https://img.shields.io/badge/Android-3DDC84?style=for-the-badge&logo=android&logoColor=white" alt="Android"/>
  <img src="https://img.shields.io/badge/Web-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Web"/>
</p>

**TL;DR:** every app below is one Dart codebase built twice, an Android build and a web build. Nine of the ten open in a browser from this page; the tenth, Bashraf, is an Android app.

* [Hams](https://abdelrahman-moataz.github.io/Hams/): a bedtime story in one tap, read aloud in Arabic or English.
* [EggQuest](https://abdelrahman-moataz.github.io/EggFlap-Level-Journey/): 200 levels of flappy, playable in the browser with no account.
* [SeedRoad](https://abdelrahman-moataz.github.io/Ideaforge/): the weak parts of an idea, named before you build it.
* [Qataf](https://abdelrahman-moataz.github.io/qataf/): a link in, an Excel table out.
* [Tarot](https://abdelrahman-moataz.github.io/Tarot/): a 78-card deck read in Egyptian Arabic.

---

## 🧠 About Me

**Flutter developer and app shipper**

I build apps that go to Android and the browser from the same code, and I keep them running after they ship. Most of what is on this page has a link you can open on a phone right now.

- 🔹 Flutter and Dart for the apps, Firebase or Supabase behind them
- 🔹 Arabic and English interfaces, including Egyptian Arabic copy written by hand
- 🔹 Godot for the games that are not Flutter, Python for the tools that clean data
- 🔹 GitHub Actions builds and signs the APKs, Pages and Vercel serve the web builds
- 🔹 Also: [portfolio](https://abdelrahman-moataz.github.io/Portofolio/) with a workforce track and a Flutter track

---

## 🛠️ Tech Stack

{TECH}

---

## ⭐ Featured: EggQuest

**A flappy-style game that keeps handing you a reason to play one more level.** Two hundred levels across twenty-three places, each with its own sky, ground and pipes, from Spring Bloom to a sea of cloud. Pipes start moving at level 11, and from level 31 every place pushes back in its own way: rising columns lift you, desert thermals pulse, Storm Reach throws lightning.

Eggs you collect buy the fifteen birds in the aviary, and each one changes how you fly: a slower fall, a wider gap, an egg magnet, a smaller hitbox. A three-lane night racer opens at level 70 and an 8x8 block puzzle at level 100, and the eggs you win there spend in the same shop.

| The tour map | In a level | The aviary |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/Abdelrahman-Moataz/EggFlap-Level-Journey/main/docs/screenshots/live-levels.png" width="210" alt="EggQuest: the tour map, one page per place"/> | <img src="https://raw.githubusercontent.com/Abdelrahman-Moataz/EggFlap-Level-Journey/main/docs/screenshots/live-game.png" width="210" alt="EggQuest: a level in play"/> | <img src="https://raw.githubusercontent.com/Abdelrahman-Moataz/EggFlap-Level-Journey/main/docs/screenshots/live-roster.png" width="210" alt="EggQuest: the aviary, with the roster of birds"/> |

Three stars a level, a daily challenge that is the same run for everyone, an endless mode, and progress saved on the device. No account, no login, no network needed to play.

**[Play it in the browser](https://abdelrahman-moataz.github.io/EggFlap-Level-Journey/)** · **[Android APK](https://github.com/Abdelrahman-Moataz/EggFlap-Level-Journey/releases/download/latest-apk/eggflap.apk)** · **[Source](https://github.com/Abdelrahman-Moataz/EggFlap-Level-Journey)**

---

## 🚀 Apps

{NINE} apps and a staffing tool. The screenshot in each card is that app running, and the link under it goes to the app itself.

{APPS}

---

## 📈 Contribution Activity

<p align="center">
  <img src="assets/metrics.svg" alt="A snapshot card: public repositories, contributions in the last year, stars and Dart repositories, counted from the GitHub API" />
</p>

<p align="center">
  <img src="assets/activity.svg" alt="Contribution calendar for the last year: one square per day, darker where more contributions landed" />
</p>

<p align="center">
  <img src="assets/snake.svg" alt="A gold snake crossing my contribution grid from 1 October 2026 and eating the squares as it passes" />
</p>

<sub>The card and the calendar are rebuilt by GitHub Actions every night from the GitHub API, and the gold snake eats the grid once per loop. The calendar is the same squares, one per day, before the snake gets to them. If an image fails to load, the counts are written out in [Counting](#how-the-numbers-on-this-page-are-counted).</sub>

---

## 🕒 Recently Shipped

| Date | What went out |
| :--- | :--- |
| 30 Dec 2026 | [Hams 1.3.1](https://github.com/Abdelrahman-Moataz/Hams/releases/tag/apk-1.3.1-2018) |
| 29 Dec 2026 | [Qwen2.5-7B prompt-engineering model](https://github.com/Abdelrahman-Moataz/qwen2.5-7b-prompt-engineering): adapter and GGUF on [Hugging Face](https://huggingface.co/escap-abdo/qwen2.5-7b-prompt-engineering-lora) |
| 28 Dec 2026 | [Fahem 0.1.1](https://github.com/Abdelrahman-Moataz/fahem/releases/tag/apk-0.1.1-2) |
| 25 Dec 2026 | [Tarot 0.1.9](https://github.com/Abdelrahman-Moataz/Tarot/releases/tag/v0.1.9) and a [Super Geidi build](https://github.com/Abdelrahman-Moataz/super-geidi/releases/tag/unlocked) |
| 19 Dec 2026 | [Bashraf 1.13.0](https://github.com/Abdelrahman-Moataz/Bashraf/releases/tag/v1.13.0) |
| 7 Dec 2026 | [EggQuest APK](https://github.com/Abdelrahman-Moataz/EggFlap-Level-Journey/releases/download/latest-apk/eggflap.apk) |

Not apps: a [Qwen2.5-7B fine-tune](https://github.com/Abdelrahman-Moataz/qwen2.5-7b-prompt-engineering) for prompt engineering, weights on [Hugging Face](https://huggingface.co/escap-abdo/qwen2.5-7b-prompt-engineering-lora), and [OmniAgent](https://github.com/Abdelrahman-Moataz/Personal-Intelligence), a React and Gemini experiment whose hosted build is not loading at the moment.

---

## 🔎 How the Numbers on This Page Are Counted

| Measure | On 1 January 2027 | What it counts |
| :--- | ---: | :--- |
| Pages open in a browser | 9 | A page I control that opens the app or tool itself, checked for a working response that day |
| Android builds | 7 | A release APK on this account's Releases pages |
| Public repositories | 41 | The GitHub API, with forks excluded |
| Dart repositories | 20 | The primary language GitHub reports for each repo |
| Published model | 1 | Weights and model card on Hugging Face |

The first four rows are counted by `scripts/gen_overview.py` from the GitHub API and the public contribution calendar, and the workflow in `.github/workflows/overview.yml` rewrites the card, the calendar and the snake every night at 04:23 UTC.

Stars, followers and download counts are left out of the design on purpose: at this size they say nothing about whether the apps work. The links are the evidence.

---

## 🤝 Find Me Online

<p align="left">
  <a href="https://abdelrahman-moataz.github.io/Portofolio/"><img src="https://img.shields.io/badge/Portfolio-abdelrahman--moataz.github.io-181717?style=for-the-badge&logo=github&logoColor=white" alt="Portfolio"/></a>
  <a href="https://www.linkedin.com/in/abdelrahman-moataz-704315105"><img src="https://img.shields.io/badge/LinkedIn-abdelrahman--moataz-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:Abdelrahman.MoatazRefaat@gmail.com"><img src="https://img.shields.io/badge/Email-Abdelrahman.MoatazRefaat-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
</p>

<p align="center">
  <i>📱 Every app above runs on a phone and in a browser. The links are the proof.</i>
</p>
""".replace("{TECH}", tech_block()).replace("{APPS}", app_grid()).replace("{NINE}", str(len(APPS) - 1))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(README)
print("written", len(README), "chars,", len(APPS), "cards")
