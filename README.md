# kotoba-atlas

[Get dict. for iPhone, iPad and Mac](https://apps.apple.com/app/id6836307774) · [Download dictionary data](#download)

Versioned Japanese dictionary data for offline lookup, with English and German editions, readings, kanji, pitch accent and frequency.

[Dictionary downloads](https://github.com/Somamill/kotoba-atlas/releases) · [Setup and licenses](README.md)

**Documentation:** English · [日本語](OVERVIEW.ja.md) · [Deutsch](OVERVIEW.de.md)

<p align="center"><img src="docs/media/atlas-icon.svg" width="112" height="112" alt="Kotoba Atlas icon"></p>

<h1 align="center">Kotoba Atlas</h1>

<p align="center">A Japanese dictionary for the reading tools you already use.</p>

<p align="center">
  <a href="https://github.com/Somamill/kotoba-atlas/releases"><img src="https://img.shields.io/badge/Download-Releases-255B63?style=flat&amp;logo=github&amp;logoColor=white" alt="GitHub releases"></a>
  <a href="https://www.reddit.com/user/dot-app/"><img src="https://img.shields.io/badge/Reddit-dot.%20apps-AD3000?style=flat&amp;logo=reddit&amp;logoColor=white" alt="dot. on Reddit"></a>
</p>

<p align="center">
  <a href="#download">Download</a> |
  <a href="#install">Install</a> |
  <a href="docs/language-packs.md">Languages and storage</a> |
  <a href="docs/compatibility.md">Compatibility</a> |
  <a href="DATA-LICENSES.md">Source licences</a>
</p>

Kotoba Atlas combines Japanese vocabulary, phrases, names, and kanji with pitch accent and frequency data. The browser editions are English and German. The native preview has **10 downloadable definition and translation packs** that share a single offline dictionary core.

## Download

### Browser ZIPs

| Edition | English | German with English fallback |
| --- | --- | --- |
| [**Stable · 1.0.3**](https://github.com/Somamill/kotoba-atlas/releases/tag/atlas-v1.0.3) | [Download ZIP](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.0.3/Kotoba_Atlas_English_v1_0_3.zip) | [Download ZIP](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.0.3/Kotoba_Atlas_German_v1_0_3.zip) |
| [**Preview · 1.1.0 beta 3**](https://github.com/Somamill/kotoba-atlas/releases/tag/atlas-v1.1.0-beta.3) | [Download ZIP](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.3/Kotoba_Atlas_English_v1_1_0_beta_3.zip) | [Download ZIP](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.3/Kotoba_Atlas_German_v1_1_0_beta_3.zip) |

The preview adds German travel and conversation lookups, including Erzgebirge → エルツ山地 and Guten Rutsch! → 良いお年を. Use the stable edition if your workflow depends on it. [Stable checksums](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.0.3/SHA256SUMS) | [Preview notes and verification](docs/releases/atlas-v1.1.0-beta.3.md)

### Native language packs

**Arabic, Chinese, English, French, German, Indonesian, Japanese, Portuguese, Russian, and Spanish.**
Use a compatible schema-2 reader. Install only the languages you want. Chinese,
Arabic, and Portuguese supply translation equivalents, with English fallback
where applicable.

[Pick a language and check its size](docs/language-packs.md) · [Native preview release](https://github.com/Somamill/kotoba-atlas/releases/tag/atlas-v1.1.0-beta.3)

## Install

1. Download one ZIP for your preferred definition language.
2. Keep the ZIP compressed and import it in Yomitan, Migaku, or another compatible Yomichan-format reader.
3. Enable Kotoba Atlas in your reader’s dictionary settings.

[English](docs/install.en.md) | [Deutsch](docs/install.de.md) | [日本語](docs/install.ja.md)

The preview ZIPs passed the pinned Yomitan parser and the legacy Migaku importer. Live installs in current browser extensions remain unverified. Pitch graphs, frequency sorting, and kanji display depend on your reader. [Compatibility details](docs/compatibility.md)

## Look inside

<img src="docs/media/entry-preview.png" width="100%" alt="Examples from the German dictionary showing definitions, pitch accent, frequency notes, and English fallback.">

Examples from the German 1.0.3 dictionary, presented as a readable preview.

| What you can look up | What the dictionary supplies |
| --- | --- |
| Words and phrases | Definitions, spelling variants, and source-covered slang, usage notes, and examples. |
| Names and kanji | Proper-name entries, meanings, and on/kun readings. |
| Pronunciation and frequency | Pitch accent and frequency records where sources supply them. |

[Coverage and counts](docs/coverage.md) | [Dictionary sources and licences](DATA-LICENSES.md)

## Integrate or build

The native preview provides one shared lexical core, an English fallback pack, and optional language packs. Use a schema-2 reader that supports the manifest’s declared capabilities. The ten definition families have different coverage, and some supply translation equivalents only. [Consumer manifest](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.3/consumer-manifest.json) | [Consumer contract](docs/consumer-contract.md) | [Coverage by language](docs/releases/atlas-v1.1.0-beta.3.md#japanese-source-primary-coverage)

To build the browser ZIPs locally, use Python 3.11+ and 7-Zip 26.06:

```sh
python3 scripts/build.py
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s tests
```

The build verifies pinned inputs and checks the transfer budget. [Release reports](docs/releases/1.0.3) | [Source audit](docs/folder-audit.md) | [Historical releases](https://github.com/Somamill/kotoba-atlas/releases)

## Development roadmap

Atlas supplies versioned dictionary data to readers and study apps. Its producer tests already exercise structured senses and English fallback.

- **Definition accuracy.** Reproduce German 半分 and English ノリのいい against a named downloadable pack. Compare with the upstream sense and the generated record, then exercise a consumer lookup. The existing regression covers part of the English report, so check the published artifact before closing either issue. [German report](https://github.com/Somamill/kotoba-atlas/issues/16) · [English report](https://github.com/Somamill/kotoba-atlas/issues/5) · [Producer tests](tests/test_structured.py)
- **Name coverage.** Check 隠密局 and 公儀隠密局 against the licensed sources. Document the expected result, reading and fallback when a source lacks an entry. [Names report](https://github.com/Somamill/kotoba-atlas/issues/6)
- **Pack cost and compatibility.** Compare compressed size, installed size and cold exact-form lookup against the previous pack using the same corpus and device. Exercise one compatible consumer before promoting a new artifact. [Producer validation](docs/validation/producer-reliability.md)

## Part of dot.

Kotoba Atlas powers Japanese lookup in **dict.** and is part of the [dot. app family](https://github.com/Somamill/dot-brand-kit/blob/main/CATALOGUE.md). Project code is MIT-licensed. Dictionary data and artwork retain their respective licences.

Got a question, a missing entry, or a correction? [Email Max](mailto:max@miller-max.com) or [open an issue](https://github.com/Somamill/kotoba-atlas/issues/new/choose). [Support on Ko-fi](https://ko-fi.com/somamill)
