# Gray

**Learn the darija of Constantine, Algeria, and Italian and American English, with spaced repetition.**

**[Try Gray in your browser](https://astrodragonv.github.io/gray/)**

Gray is a small web app that schedules each word so that it comes back just before you forget it. It runs entirely in the
browser, can be used offline from a local copy, and has no account, no ads and no tracking. An Android project wraps the
same app.

The interface is in French, because Gray was made for French speakers.

| Home | Italian | Night mode | Handwriting |
|---|---|---|---|
| ![Home screen in darija](docs/screenshots/home-darija.png) | ![Home screen in Italian](docs/screenshots/home-italian.png) | ![Home screen at night](docs/screenshots/home-night.png) | ![Writing an Arabic word by hand](docs/screenshots/handwriting.png) |

## Why the darija of Constantine?

Darija is the Arabic people speak every day in Algeria. It differs from the Standard Arabic taught in most courses, and it
varies from one region to another. Resources often treat "Algerian" as a single language, or mix it with Moroccan. Gray sticks to
one place, Constantine, and leaves a gap rather than inventing a word.

### How the words were confirmed

The list contains 271 entries, in arabizi (Latin letters and digits), Arabic script and French.

Entries were confirmed using local online discussions, a linguistic thesis and native speakers. The discussions themselves are not
published, out of respect for the people who wrote them.

**Corrections from native speakers are welcome.** If a word, a spelling or a meaning looks wrong to you, please
[tell us](CONTRIBUTING.md). You do not need to know how to code.

The thesis is:

> سهام سراوي (Siham Seraoui), *لهجة الشرق الجزائري، قسنطينة وسكيكدة، في ضوء اللسانيات الجغرافية: مقاربة جيولسانية*
> [The dialect of eastern Algeria, Constantine and Skikda, in the light of geographical linguistics: a geolinguistic approach],
> doctoral thesis, Abdelhafid Boussouf University Centre, Mila, December 2022.
> [University repository](https://dspace.univ-mila.dz/jspui/handle/123456789/2369)

It was used as a reference. Its author did not take part in this project.

## Features

- Spaced repetition based on FSRS-5, with several exercise types and a placement test
- Learning to read the Arabic script, step by step, and to write words by hand
- Verb and pronoun tables that only show confirmed forms
- Italian and English: reading, dictation, everyday dialogues, grammar for French speakers, conjugation
- Short games, a daily word grid and a weekly summary
- Your own word lists and recordings, stored on your device only

Darija has no audio in this repository. You can add your own recordings from the profile page.

## Run it on a computer

You need Python 3.9 or later, and nothing else.

```
git clone https://github.com/astrodragonv/gray.git
cd gray
python build.py
python -m http.server 8000 --directory dist
```

Then open http://localhost:8000. The `dist` folder is a static site that any web host can serve.

## Build the Android app

> **Not tested yet.** The Android version has not been compiled or tested from this repository. Reports are welcome.

You need [Node.js](https://nodejs.org) 22 or later and [Android Studio](https://developer.android.com/studio).

```
python build.py --mobile
cd mobile
npm install
npx cap sync android
npx cap open android
```

Wait for the Gradle sync to finish in Android Studio, then press **Run**.

## Optional AI features

Gray was first built as an artifact on claude.ai. When it runs there, the app can also offer conversation, writing correction,
generated stories, explanations of mistakes, automatic reading of your handwriting, voice input and progress sync. **Everywhere
else these features are hidden**, and handwriting becomes a self-check against the model. Nothing is sent to any AI service.

## Project layout

| Path | Content |
|---|---|
| `src/app.html` | The app: markup, styles and code |
| `data/` | Word lists, sentences, frequency lists |
| `assets/`, `fonts/` | Neutral emblem and icon, local fonts |
| `build.py` | Assembles everything into `dist/` |
| `mobile/` | Android project (Capacitor) |
| `tests/test_app.py` | Browser test of every screen |

## Known limits

- The Italian and English translations and examples were written with the help of an AI and have not been reviewed by native speakers.
- The CEFR levels shown for Italian and English are estimates based on vocabulary only. Darija has none.
- Progress stays in one browser. Use the export on the profile page to back it up or move it.

## Licence

Code: [MIT](LICENSE). Darija word list: [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Italian and English data:
[CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt). Details and credits: [THIRD_PARTY.md](THIRD_PARTY.md).
