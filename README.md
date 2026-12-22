# liblanguage-data

Raw LanguageTool data snapshots used by [liblanguage](https://github.com/liblanguage/liblanguage).

This repository contains only the original data files (XML rules and
disambiguation, dictionaries, synthesis data, models, word lists, manifests and
upstream license notices) for each supported language:

| Language | Directory | Upstream data |
|---|---|---|
| Spanish | `data/es/` | LanguageTool Spanish + helper English tagger data, `spanish-pos-dict`, `english-pos-dict` |
| Galician | `data/gl/` | LanguageTool Galician + Hunspell data |
| Italian | `data/it/` | LanguageTool Italian + Morfologik dictionary |
| Danish | `data/da/` | LanguageTool Danish + Hunspell data |
| Slovak | `data/sk/` | LanguageTool Slovak + Morfologik dictionary |
| Romanian | `data/ro/` | LanguageTool Romanian + FSA dictionaries |
| English | `data/en/` | LanguageTool English + OpenNLP models + variant extras |
| French | `data/fr/` | LanguageTool French + dictionaries/speller data |
| Asturian | `data/ast/` | LanguageTool Asturian + `asturian-pos-dict` (GPL-3.0 dictionaries) |
| Breton | `data/br/` | LanguageTool Breton + Apertium POS dictionary (GPL) and speller dictionary |
| Portuguese | `data/pt/` | LanguageTool Portuguese (with `pt-PT`, `pt-BR`, `pt-AO`, `pt-MZ` extras) + `portuguese-pos-dict` + helper English tagger data |
| German | `data/de/` | LanguageTool German (with `de-DE-AT` and `de-CH` extras) + `german-pos-dict` (CC BY-SA 4.0), jWordSplitter word lists, Hunspell dictionaries (GPL) + helper English tagger data |
| Catalan | `data/ca/` | LanguageTool Catalan (with `ca-ES-valencia` extras) + `catalan-pos-dict` 3.3 (LGPL-2.1 / GPL-2.0) + helper English tagger data |

The current snapshot is **LanguageTool 6.8-compatible (December 2026)**, tagged
`data-2026.12.1-lt68`: the previous `data-2026.12-lt68` snapshot plus Asturian, Breton,
Portuguese, German and Catalan.

## Usage

The library repository does not commit this data. From a checkout of
`liblanguage`, download and verify the pinned snapshot with:

```console
$ python3 scripts/fetch_data.py
```

That extracts this repository's `data/` directory into `data/` in the library
checkout and verifies every `data/<lang>/manifest.json` (per-file size and
SHA-256). The fetched directory is ignored by Git.

To verify a checkout manually:

```console
$ python3 scripts/lt_data.py verify data/es
```

## Updating data

Data files are unmodified copies of upstream LanguageTool resources. Do not edit
them by hand. Use `scripts/lt_data.py` to record source/license/provenance
manifests and to import updated LanguageTool resources:

```console
$ python3 scripts/lt_data.py import --lang fr --lt-root /path/to/LanguageTool-6.8 --data-dir data/fr --force
$ python3 scripts/lt_data.py verify data/fr
```

Compiled packs (`.pack`), complete single-file bundles (`.llpack`) and other
user-facing artifacts are **not** stored here; they are built and published as
release assets from the main `liblanguage` repository.

## Licenses

Each language directory contains its upstream license/notice files (for
example `LICENSE-LanguageTool.txt`); see [`THIRD_PARTY_NOTICES.md`](https://github.com/liblanguage/liblanguage/blob/main/THIRD_PARTY_NOTICES.md)
in the main library repository for the summary.
