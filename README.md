# phyphox:mini – product page

Source of <https://dorsel89.github.io/phyphox-mini/>: the product page of the phyphox:mini, a sensor module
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
| `docs/assets/` | images, icons, QR codes, downloads (generated, committed) |
| `docs/stylesheets/extra.css` | layout of the home page and the experiment cards |
| `tools/build_assets.py` | builds `docs/assets/` and the experiment pages from the surrounding `phyphox-tools` folder |
| `.github/workflows/pages.yml` | builds and publishes the site on every push to `main` |

## Preview locally

```bash
pip install -r requirements.txt
mkdocs serve            # http://127.0.0.1:8000, English under /en/
```

## Update images and experiments

`tools/build_assets.py` reads from the `phyphox-tools` folder this repository sits in
(`Fotos/phyphox_mini/`, `icons_generator/`, `phyphox_phyfob_experiments/`, the booklet in
`phyphox_mini_pixie/magazin/build/`). Run it after a new photo, a new icon or a new experiment, then commit
the changes in `docs/`:

```bash
python tools/build_assets.py
```

- Only experiments committed in the experiments repository appear, grouped by their category.
- The QR codes and links point to the branch set in `EXPERIMENTS_BRANCH` (currently `rework`). Change it there
  when the experiments repository merges into `main`, and run the script again.
- Descriptions that are too technical for teachers are replaced by `DESCRIPTIONS` in the script; the
  experiment files are not changed.
- The English labels of the board photo are drawn by the script (font Verdana, Windows).

## Publish

Once: on GitHub, **Settings → Pages → Build and deployment → Source: "GitHub Actions"**.
After that every push to `main` publishes the site within a few minutes.

Contact: tools@phyphox.org
