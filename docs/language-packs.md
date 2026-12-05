# Kotoba Atlas languages and storage

Kotoba Atlas 1.1.0 beta 2 publishes **10 native language packs** for the
Japanese dictionary. Each pack shares the same lexical core and English
fallback. Coverage varies by source and spelling or reading. These are
dictionary output languages. App interface languages and OCR languages have
their own support lists.

## Pick a language

Counts are Japanese-source entries with primary-language material. English
counts include names. Sizes use decimal MB and come from the published release
manifest. Entries without an applicable primary-language sense use English once.

| Language | Japanese-source entries | Material | Download | Installed |
| --- | ---: | --- | ---: | ---: |
| Arabic (`ar`) | 31,166 | Translation equivalents | [12.3 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_ar.sqlite.gz) | 68.6 MB |
| Chinese (`zh`) | 50,927 | Translation equivalents | [24.2 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_zh.sqlite.gz) | 130.4 MB |
| English (`en`) | 1,056,822 | Definitions + Proper-name translations | [249.0 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_en.sqlite.gz) | 1244.7 MB |
| French (`fr`) | 91,746 | Definitions + Translation equivalents | [40.2 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_fr.sqlite.gz) | 228.2 MB |
| German (`de`) | 129,159 | Definitions | [28.1 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_de.sqlite.gz) | 186.2 MB |
| Indonesian (`id`) | 68,404 | Definitions + Translation equivalents | [34.3 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_id.sqlite.gz) | 191.0 MB |
| Japanese (`ja`) | 94,003 | Definitions | [82.0 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_ja.sqlite.gz) | 356.4 MB |
| Portuguese (`pt`) | 70,259 | Translation equivalents | [30.5 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_pt.sqlite.gz) | 169.6 MB |
| Russian (`ru`) | 69,419 | Definitions | [13.7 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_ru.sqlite.gz) | 84.2 MB |
| Spanish (`es`) | 118,384 | Definitions + Translation equivalents | [52.5 MB](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/Kotoba_Atlas_1_1_0_beta_2_es.sqlite.gz) | 289.1 MB |

## Install only what you need

- **dict. on iPhone, iPad, and Mac** includes the core and English. Use the
  app's language downloads to add selected packs. An additional language
  needs about **69–356 MB** installed. An update can need temporary space
  while the old dictionary remains available.
- **dict. Android 0.1.1 preview** bundles the core and English. Its current
  reader does not install additional packs.
- **Other native readers** need schema 2 with the capabilities listed in the
  [consumer contract](consumer-contract.md). Use the
  [release manifest](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/consumer-manifest.json)
  to select a matching core, English fallback, and any additional language.
  All packs must match the same core and revision. The optional source-record
  archive is for provenance inspection and is not required for lookup.
- **Yomitan and Migaku** use the
  [English or German browser ZIP](../README.md#browser-zips).
  Keep the ZIP compressed for import. The native SQLite files are for
  compatible native readers.

The core and English together are **723 MB** to transfer and **3.13 GB**
installed. Even installing all ten languages uses about **4.83 GB** for
the dictionary files, plus app storage and temporary update space. A
German pack on top of the bundled dictionary adds about **186 MB**.
Chinese adds about **130 MB**.

## Source coverage for future packs

The pinned JMdict input also contains these Japanese entries with
nonempty glosses. These counts describe upstream records. A language
becomes installable when Atlas publishes a matching pack and the reader
supports it.

| Language | Japanese JMdict entries with glosses |
| --- | ---: |
| Hungarian | 41,901 |
| Dutch | 41,831 |
| Swedish | 14,518 |
| Slovenian | 8,777 |

These counts were obtained from the SHA-256-verified `jmdict-simplified`
snapshot in the [source lock](../data/sources-v2.lock.json), counting an
entry once per language. Atlas currently has no published packs for
those four languages.

## Check release files without storing them

The release manifest is small. The optional verification command streams the
core and all ten compressed packs and checks each size and SHA-256. It reads
about **1.04 GB** over the network and holds one 1 MiB chunk at a time. It
does not unpack or save the dictionary files.

```sh
curl -fL https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/consumer-manifest.json -o consumer-manifest.json
python3 scripts/report_language_packs.py consumer-manifest.json
python3 scripts/report_language_packs.py consumer-manifest.json --verify-downloads
```

[Release coverage and consumer checks](releases/atlas-v1.1.0-beta.2.md) ·
[Attribution and licenses](../DATA-LICENSES.md)
