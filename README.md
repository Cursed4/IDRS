# IDRS

Source for **IDRS: Independent Research on World Economics**, the independent research of Ege Ozat on the world economy and the companies in it.

- `docs/` is the published site (served by GitHub Pages). It is generated; do not edit it by hand, except `docs/assets/config.js` (chat address) and the data files in `docs/data/`.
- `design/reference.html` is the approved page design. Its content is placeholder only.
- `content/` holds the pieces, `analysis/` the scripts that compute their figures, `templates/` the page parts and the source of the stylesheet and script.
- `build.py` builds the site with the Python standard library: `python build.py --check`. To preview drafts: `python build.py --drafts --out _preview --check`.
- `worker/` is an optional chat relay for the ask box; see `worker/SETUP.md`.
- `ops/` is the working memory of the scheduled research runs. Start with `ops/SETUP-FOR-EGE.md`.

Research produced with AI tools under the author's direction.
