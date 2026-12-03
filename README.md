# dexstation documentation

English is the source language for the dexstation documentation site. Simplified Chinese and Japanese use the same page tree and share code samples, icons, and screenshots.

Build with Hugo v0.160 extended and [Hugo Book v0.16.0](https://github.com/alex-shpak/hugo-book/releases/tag/v0.16.0).

```sh
git submodule update --init
hugo --minify --panicOnWarning
hugo server
```

Build under a URL prefix with `hugo --minify --baseURL https://example.org/docs/` when publishing there.

The plugin, API, and configuration references follow dexstation public commit `1ef9035`. Regenerate the tables, source snippets, and icons from a checkout of that revision.

```sh
python3 scripts/generate_reference.py /path/to/dexstation_public
```

The translations of the generated English tables are in `assets/reference/zh/` and `assets/reference/ja/`. Update their rows alongside any changes to the English tables.
