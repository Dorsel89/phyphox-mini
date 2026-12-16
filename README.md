# phyphox:mini

Source of <https://dorsel89.github.io/phyphox-mini/>: the info page of the phyphox:mini, a sensor module
in key-fob size for the smartphone app [phyphox](https://phyphox.org). German and English, built with
[MkDocs Material](https://squidfunk.github.io/mkdocs-material/) and
[mkdocs-static-i18n](https://ultrabug.github.io/mkdocs-static-i18n/).

The firmware documentation is a separate site:
<https://dorsel89.github.io/phyphox-mini-firmware/> (repository `Dorsel89/phyphox-mini-firmware`).

## Structure

| Path | Content |
|------|---------|
| `docs/<page>.de.md`, `docs/<page>.en.md` | pages, one file per language (German is the default, English is served under `/en/`) |
| `docs/experiments.*.md` | **generated** by `tools/build_assets.py` – do not edit by hand |
| `docs/assets/` | images, icons, QR codes (generated, committed) |
| `docs/stylesheets/extra.css` | layout of the home page and the experiment cards |
| `tools/build_assets.py` | builds `docs/assets/` and the experiment pages |
| `.github/workflows/pages.yml` | builds and publishes the site on every push to `main` |
