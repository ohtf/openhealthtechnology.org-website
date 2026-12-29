# Scripts

Repeated tasks for this site. Run them from anywhere in the repository; each one starts by changing to the repository root. Each script's header comment has the details and any one-time setup.

One-time setup for the build and the checks:

```sh
python3 -m venv .venv
./.venv/bin/pip install -r requirements.txt -r requirements-dev.txt
```

## Build and preview

| Script | What it does |
| --- | --- |
| `s/docs` | Serve the site locally with hot reload. |
| `s/build` | Build the site into `site/`, exactly as CI does, including the Markdown copies, `llms.txt` and `content.json`. `index-advisers.py` adds the public board cards to `search.json` after Zensical indexes the Markdown. To try that search locally, serve the build with `python3 -m http.server --bind 127.0.0.1 -d site`. Use `s/build --strict` before committing. |
| `s/content-inventory` | Write `site/content.json`, the machine-readable list of public pages (R18). `s/build` runs it; you rarely need to. `llmstxt-preprocess.py` is a helper for the build, not a command: it adds each page's address and licence, and the home and Advisory Board template content, to the Markdown copies (R17). |
| `s/preview-membership` | Serve the site with the membership page and its menu entry switched on, which the deployed site leaves out until launch (R12). `s/preview-membership build` builds it instead. |
| `s/preview-archive` | Serve the site with the health informatics archive page, its menu entry and its printable leaflet switched on, which the deployed site leaves out until launch. `s/preview-archive build` builds it instead. |

## Checks

`s/check-docs-nav`, `s/lint`, `s/check-markdown-extensions`, `s/build --strict` and `s/check-seo` run in CI on every pull request; run them before committing.

| Script | What it does |
| --- | --- |
| `s/check-docs-nav` | Fail when a page under `docs/` is missing from the nav in `mkdocs.yml`, or the nav points at a page that does not exist. |
| `s/lint` | Run the pinned linters: Markdown, REUSE licensing and zizmor workflow security. `s/lint markdown reuse` runs only those two. |
| `s/markdownlint` | Markdown lint only, configured in `.pymarkdown.json`. `s/lint` calls it. |
| `s/check-markdown-extensions` | Check that the Markdown extensions copied into `mkdocs.yml` still match the installed Zensical's defaults, apart from `anchor_linenums: false`. |
| `s/check-seo` | Check the public sitemap, titles, descriptions, canonical URLs, board search results, Markdown copies, `llms.txt` and `content.json`. Check JSON-LD against the legal footer and the Key facts for each Foundation Project implementation. Reject software records on other pages. |
| `s/check-pages` | Render key pages at phone, tablet and desktop widths in light and dark. Fail on page or table overflow, image or console errors and serious accessibility problems. `s/check-pages home` also follows a board search result. Needs `./.venv/bin/playwright install chromium` once; not in CI. |
| `s/check-pages --audit` | Check every public page at 320 and 390 px in both schemes. Save initial layout shifts, image loading, accessible link names and axe results to `.playwright-mcp/audit.json`. Add a page name such as `advisers` for a focused run. |
| `s/check-links` | Request every external link and report those that fail twice. Needs the network, so it runs nightly rather than in CI. |

## Assets

| Script | What it does |
| --- | --- |
| `s/headshot` | Turn a supplied photo into a square, black-and-white adviser headshot with its metadata stripped, plus the small copy the home page uses: `s/headshot <photo> <slug> [gravity]`. |
| `s/brand-images` | Regenerate the social preview card and the PNG icons from their sources. |
