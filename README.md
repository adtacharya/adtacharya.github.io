# Aditi Acharya — personal website

A small static website for GitHub Pages. No framework, package installation, external fonts, tracking, or build step. `index.html` contains the homepage and publications, `research.html` expands on each research area, `updates.html` contains the chronological archive, and `styles.css` controls the design. The decorative trajectory graphic is original SVG artwork, not a plotted research result.

## Run locally

With Python 3 installed, run from this folder:

```sh
python3 -m http.server 3000
```

Open http://localhost:3000. You can also open `index.html` directly. `npm run dev` is an optional shortcut if Node is installed; there are no npm dependencies.

## Edit

- **Introduction:** edit the `.hero-copy` content in `index.html`.
- **About:** replace the placeholder in `about.html` and remove its `lang="la"` and temporary `noindex` metadata when the biography is ready.
- **Research:** keep the short summaries in `index.html` linked to the corresponding section IDs in `research.html`.
- **Updates** — In `updates.html`, copy the newest `details.milestone` into the appropriate `details.archive-year` in reverse chronological order. Give it a unique permanent ID, set the bookmark link to the same fragment and update the date, heading, text and sources. Keep the newest year and newest entry open by default. Add links to approved slides, posters or photographs when available.
- **Recent** — Keep the three newest entries in `index.html` under `.updates`. Link each entire row to its matching update, e.g. `updates.html#cdc-2026`. Preserve older entries and IDs in the archive.
- **Publications** — Keep the paper IDs (`cdc`, `sii`) stable so links from Research and Updates still work.
- **Paper and code links:** add permanent links inside the relevant paper entry once their public destinations are verified. Add a separate Recent entry for a code release; do not announce planned releases as completed.
- **Contact:** edit the email and GitHub links in the contact section.

Put downloadable PDFs in a `files/` folder and link them with a relative path such as `files/cdc-paper.pdf`. The deployment workflow includes `files/` and `assets/` when present. An external preprint can use its full public URL.

## Export a preview and source archive

Edit the source files in this folder, then regenerate the page previews and source archive with:

```sh
python3 scripts/package_site.py
```

The exports appear in `../website-export/`. You can choose another destination with `--output-dir`. Do not edit the exported preview as your source; regenerating it replaces it from `index.html` and `styles.css`.

All four linked page previews embed the current stylesheet and favicon. If you add local PDFs or images later, use the local server to preview those relative links.

## Publications

The homepage lists selected papers with their acceptance or submission status. The CDC preprint is available at https://arxiv.org/abs/2608.14925. Add further preprints, slides, and code links to the relevant paper entries as they become available, and announce substantive releases in Recent.

## Publish with GitHub Pages

1. Create or use your public repository `adtacharya/adtacharya.github.io`.
2. Commit these source files at its root. Include `.nojekyll` and `.github/workflows/pages.yml`.
3. In the repository's **Settings → Pages**, choose **GitHub Actions** as the source.
4. Push to `main`, or manually run the included **Deploy website** workflow.
5. After the deployment succeeds, open https://adtacharya.github.io on desktop and phone and check the links before printing the address on the card.

The workflow uploads only the site files and optional public assets, not this README, packaging scripts, or local preview configuration. A successful local preview does not establish that the public address is live.

GitHub's setup documentation: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site

If a custom domain is chosen, configure it in GitHub Pages and DNS, then add the corresponding canonical URL and social preview URL on each page.
