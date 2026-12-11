# openhealthtechnology.org

The website of the Open Health Technology Foundation (OHTF): a neutral, long-term home for open-source health technology.

[![CI](https://github.com/ohtf/openhealthtechnology.org-website/actions/workflows/ci.yml/badge.svg)](https://github.com/ohtf/openhealthtechnology.org-website/actions/workflows/ci.yml)
[![Licence: CC BY-SA 4.0](https://img.shields.io/badge/Licence-CC%20BY--SA%204.0-blue.svg)](LICENSE)

Live site: <https://openhealthtechnology.org>

## Quick start

Prerequisites: Python 3.10 or newer.

```sh
python3 -m venv .venv
./.venv/bin/pip install -r requirements.txt
s/docs
```

`s/docs` serves the site with live reload on the first free port between 8000 and 8030 and opens your browser.

To run the linters too, also install `requirements-dev.txt`, which pins them to exact versions: `./.venv/bin/pip install -r requirements-dev.txt`.

## What it is

A static site built with [Zensical](https://zensical.org/) and deployed to GitHub Pages. It has a custom landing page (after the Material for MkDocs `home.html` pattern), and everything else is ordinary Markdown documentation: about, projects, services, governance, community policies and contact.

It is not the planning or governance working repository for OHTF, and it holds no project code. Foundation Projects live in their own repositories under [github.com/ohtf](https://github.com/ohtf).

## Layout

| Path | Purpose |
| --- | --- |
| `mkdocs.yml` | Site configuration and navigation. Every page must be in `nav:`. |
| `docs/` | Page content in Markdown. |
| `docs/index.md` | Landing page. Hero copy lives in its `hero:` front matter. |
| `docs/stylesheets/fonts.css` | Self-hosted Atkinson Hyperlegible Next (text) and Mono (code). `theme.font` is `false`, so pages make no request to Google Fonts. |
| `docs/assets/fonts/` | The variable WOFF2 font files, each family with its `OFL.txt`. |
| `docs/javascripts/video.js` | Click-to-load video embeds; see "Embedding a video" in `agent-instructions.md`. |
| `docs/stylesheets/extra.css` | Brand colour tokens and landing-page styles. |
| `docs/assets/ohtf-avatar.svg` | OHTF forceps mark in a Surgical Green circle: the header logo, the favicon and the GitHub org profile image. |
| `docs/assets/ohtf-mark.svg` | The forceps mark alone in Surgical Green, for larger uses on light backgrounds. |
| `docs/assets/social-card.png` | 1200x630 social preview image, rendered from `design/social-card.html` by `s/brand-images`. |
| `docs/assets/apple-touch-icon.png`, `docs/assets/favicon-32.png` | PNG icons for phones and browsers that cannot use the SVG favicon, made by `s/brand-images`. |
| `docs/CNAME` | Custom domain for GitHub Pages. |
| `overrides/main.html` | Adds social preview tags and PNG icon links to every page. |
| `overrides/home.html` | Landing-page template. |
| `overrides/partials/source.html` | Header link to this repository, without the theme's GitHub star, fork and release counts (which call the GitHub API). |
| `docs/about/advisers.md` | Advisers page. Each adviser (name with any title, role, photo) is an entry in its `advisers:` front matter, rendered by `overrides/advisers.html`. |
| `docs/assets/advisers/` | Adviser headshots, made with `s/headshot`. |
| `roadmap.md` | Engineering and content work on the site, with stable `R` item codes. |
| `spec/nightly.md` | Runbook for the scheduled nightly agent. |
| `s/` | Repeated tasks: `s/docs` (serve), `s/build` (build), `s/check-docs-nav` (nav orphan check), `s/lint` (all linters: Markdown, REUSE licensing and workflow security), `s/markdownlint` (Markdown lint only, configured in `.pymarkdown.json`), `s/check-markdown-extensions` (Markdown extensions still match Zensical's defaults), `s/check-links` (external link check), `s/check-pages` (rendered-page and accessibility check at three widths in light and dark; name pages to check only those, and run `./.venv/bin/playwright install chromium` once), `s/headshot` (prepare an adviser photo), `s/brand-images` (regenerate the social preview image and PNG icons). |

## Checks

```sh
s/check-docs-nav
s/lint
s/check-markdown-extensions
s/build --strict
```

CI runs all four on every pull request. `s/check-markdown-extensions` checks that the Markdown extensions copied into `mkdocs.yml` still match the installed Zensical's defaults, apart from the deliberate `anchor_linenums: false`, so a Zensical upgrade that changes them fails instead of drifting. `s/lint` runs pymarkdown, `reuse lint` and zizmor, pinned in `requirements-dev.txt`; CI runs zizmor as a separate job. `s/check-links` requests every external link in `docs/`, `overrides/` and `mkdocs.yml` and exits non-zero for any that fail twice; 403, 429 and 999 responses are listed as "could not check". It needs the network, so it runs nightly rather than in CI. Pushes to `main` that touch the site deploy automatically via `.github/workflows/docs.yml`.

## Contributing

Corrections and improvements are welcome: use the edit link on any page, or open a pull request. Sign off your commits (`git commit -s`) under the [Developer Certificate of Origin](https://openhealthtechnology.org/community/dco/). See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

All content and code in this repository is licensed under [CC BY-SA 4.0](LICENSE), copyright Open Health Technology Foundation contributors, except the font files in `docs/assets/fonts/`, which are the Atkinson Hyperlegible Next and Mono Project Authors' work under the SIL Open Font License 1.1 (see the `OFL.txt` beside each). The adviser headshots in `docs/assets/advisers/` and the video thumbnails in `docs/assets/videos/` are used with permission and are not licensed for reuse. The certificate of incorporation, and the parts of the CIC36 form and the Articles of Association that come from Companies House and the CIC Regulator, are Crown copyright under the Open Government Licence v3.0. Licensing is declared in `REUSE.toml` and checked with `reuse lint`. Third-party marks and project names belong to their respective owners.
