# Al-Khwarizmi

Quarto website for the Substack publication **Al-Khwarizmi** ([https://alkhwarizm.substack.com](https://alkhwarizm.substack.com)).

This repository is the source for the GitHub Pages site at https://igor-kan.github.io/alkhwarizm/.
Each Substack post is mirrored as a Quarto article, with expanded material
(code, equations, tables, and worked examples) added where the newsletter
format was limiting.

## Structure

- `index.qmd` — landing page with the publication description and post listing
- `posts/` — one folder per article (`posts/<slug>/index.qmd`)
- `scripts/` — runnable companion demos referenced by the articles
- `styles.css` — shared site theme (matches the other Quarto sites)
- `_quarto.yml` — Quarto website configuration
- `.github/workflows/publish.yml` — renders and publishes to `gh-pages`

## Build locally

```bash
quarto render
quarto preview
```

## Deploy

Pushes to `main` trigger the Quarto Publish workflow, which renders the site
and updates the `gh-pages` branch served by GitHub Pages.
