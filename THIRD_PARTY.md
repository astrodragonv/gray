# Licences

| Part | Licence |
|---|---|
| Source code: `src/`, `build.py`, `tools/`, `tests/`, `mobile/` (own files), and the artwork in `assets/` | [MIT](LICENSE) |
| Darija word list: `data/darija_constantine.csv` | [CC BY 4.0](LICENSES/CC-BY-4.0.txt), credit "Gray contributors" |
| Italian and English course data and frequency lists: `data/it.json`, `data/en.json`, `data/frequency_*.txt` | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt), because word order and ranks come from wordfreq |

## Third-party material

**Word frequencies.** Derived from [wordfreq](https://github.com/rspeer/wordfreq) by Robyn Speer, whose data is
distributed under CC BY-SA 4.0. Changes made: only the most frequent Italian and English words were kept, as ordered lists
without frequency values. wordfreq itself credits, among others, OPUS OpenSubtitles 2018 (OpenSubtitles.org), the SUBTLEX
word lists by Marc Brysbaert et al. (which are freely available data), Wikipedia, ParaCrawl, the Leeds Internet Corpus and
[Google Books Ngram Viewer](http://books.google.com/ngrams).

**Fonts** in `fonts/`, under the SIL Open Font License 1.1, packaged by [Fontsource](https://fontsource.org):
[Fraunces](LICENSES/OFL-fraunces.txt), [Figtree](LICENSES/OFL-figtree.txt),
[Plus Jakarta Sans](LICENSES/OFL-plus-jakarta-sans.txt), [Noto Naskh Arabic](LICENSES/OFL-noto-naskh-arabic.txt).

**Map of Algeria.** Outline from [Natural Earth](https://www.naturalearthdata.com), public domain.

**Android shell.** Based on the [Capacitor](https://capacitorjs.com) template (MIT). The npm packages in
`mobile/package.json` (MIT) and the Android libraries (AndroidX, Apache 2.0) are downloaded at build time and are not part of
this repository. The Gradle wrapper is under Apache 2.0.

**Sounds.** There are no audio files. The app synthesises its effects, and the device's own voices read Italian and English.
