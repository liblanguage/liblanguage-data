# liblanguage-data

Raw LanguageTool data snapshots used by [liblanguage](https://github.com/liblanguage/liblanguage).

This repository contains the original data files (XML rules and
disambiguation, dictionaries, synthesis data, models, word lists, manifests and
upstream license notices) for each supported language, plus the liblanguage
extension rules described below:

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
`data-2026.12.6-lt68`: the previous `data-2026.12.5-lt68` snapshot plus the
first fixes to Spanish LanguageTool rules (`grammar-fixes.xml`).

In addition to upstream LanguageTool resources, Spanish ships a published
liblanguage extension file, `data/es/grammar-extension.xml` (85 rules), loaded
after the upstream grammar/style rules (and compiled into `grammar.pack`). It
extends the public rules with Spanish punctuation (`PUNTUACION_REPETIDA`,
`INTERROGACION_PUNTO`), abbreviations (`ABBREVIATIONS_EEUU`), incorrect
expressions (`ACORDARSE_DE`), style (`FORMATO_FECHA_COMPLETO`), spelling
(`SABIA_SAVIA`), grammar (`TU_CONCORDANCIA`, `COMO_NO_TILDE`) and casing
(`ES_CHECKCASE_*`). User or distribution custom rules are not part of this
repository; they use the LanguageTool-compatible `grammar_custom.xml` filename
in a data directory.

`data/es/grammar-fixes.xml` holds fixes to rules of LanguageTool, so that
`grammar.xml` stays an unmodified copy. Each `<fix rule="ID">` or
`<fix rule="ID[n]">` adds antipatterns and examples to a rule that is already
loaded. New rules go in `grammar-extension.xml`. Versions of liblanguage that do
not know the file ignore it.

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

Data files are unmodified copies of upstream LanguageTool resources, except
`grammar-extension.xml` and `grammar-fixes.xml`, which are maintained here. Do not edit
the upstream files by hand; after editing one of these two, update its entry in `manifest.json`. Use `scripts/lt_data.py` to record source/license/provenance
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
