# Mobile performance and accessibility, 28 December 2026

All 35 public pages passed the automated checks at 320 and 390 px in light and dark mode after two fixes. The largest remaining opportunity is the size of the [Advisory Board portraits](https://openhealthtechnology.org/about/advisers/).

## Reproduce the checks

From the website checkout with both requirements files installed:

```sh
.venv/bin/playwright install chromium
s/check-pages --audit
s/check-pages
```

The audit reads `site/content.json` after a strict build. Chromium 161.0.8219.4 rendered 140 views at 320 × 568 and 390 × 844. The local report, `.playwright-mcp/audit.json`, records each path, width, colour scheme, initial layout shifts without recent input, image counts and encoded bytes, unnamed links, overflow and axe findings. It measures the initial view before requesting and decoding off-screen images.

The second command captures the home page, clincalc, Advisory Board and Transparency at 390 × 844, 768 × 1024 and 1440 × 900 in both colour schemes. All 24 views passed. Manual checks included the comparison tables at all four sizes, emulated taps on each home page tab at 320 and 390 px, and keyboard navigation with Home and End.

These are lab results. They do not establish WCAG conformance or measure real users' interactions. Physical devices and screen readers were outside this run.

## Findings

### Keyboard access to tables

At 320 px, axe reported `scrollable-region-focusable` in both schemes on [Do-ocracy](https://openhealthtechnology.org/governance/do-ocracy/) and [Project lifecycle](https://openhealthtechnology.org/governance/project-lifecycle/). The respective tables were 359 and 399 px wide inside a 305 px container. The [Digital PEWS facts](https://openhealthtechnology.org/projects/digital-pews/#key-facts) and [published documents](https://openhealthtechnology.org/transparency/#published-documents) also needed 110 and 121 px of sideways scrolling.

The mobile layout now stacks comparison rows with their column labels and puts each fact above its value. The check measures the table scroller separately from the page, allowing for Chromium's 15 px scrollbar gutter. A 306 px test element in 305 px of available space registered 1 px of overflow.

After the change, the maximum page and table overflow was 0 px. No link lacked an accessible name, no image failed to decode and axe reported no violations under the configured WCAG A and AA rules.

### Text movement during font loading

On [SAFETY.md](https://openhealthtechnology.org/projects/safety-md/), delay the request matching `**/*mono.woff2` by 200 ms in a fresh Chromium context at 320 × 568 in dark mode. The first paragraph rewrapped when Atkinson Hyperlegible Mono replaced Consolas. The initial layout shift score fell from 0.18581 to 0.00056 in each of three paired runs using the browser's monospace fallback. The loaded `README.md` text remained 91.08 px wide. The effect depends on the installed fonts.

In the final local run without added delay, three views had a recorded shift. The largest was 0.00518 in the [home page](https://openhealthtechnology.org/) showcase at 390 px in dark mode. The initial tab and font timing can vary.

### Portrait image sizes

The Advisory Board loaded 1,262,015 encoded image bytes at 320 px and 1,316,871 at 390 px. All 22 portraits have lazy loading enabled. Cards displayed at 127 and 162 CSS px respectively, while many source files were 800 px square.

The 22 JPEGs totalled 1,593,043 bytes. Resizing only the files wider than 400 px with ImageMagick (`-resize '400x400>' -strip -interlace Plane -quality 82`) reduced the trial set to 494,148 bytes. This compares complete file sets. Actual network savings depend on screen density and which portraits load.

## Assessment

| Area | Score | Evidence |
| --- | ---: | --- |
| Accessibility | 3/4 | Keyboard and automated tests passed. Assistive technology testing remains outstanding. |
| Performance | 3/4 | Small measured shifts after the fix. Portraits still account for over 1 MB on first load. |
| Theming | 4/4 | Shared colour tokens, local fonts and readable table labels in both schemes. |
| Responsive layout | 3/4 | No sideways scrolling. At 320 px the fourth showcase tab wraps onto a second line and remains operable. |
| Implementation consistency | 4/4 | The comparison and fact tables reuse the site's stacked layout. The design detector returned no findings on the changed files. |
| Total | 17/20 | |

## Recommended action

R24: offer smaller portraits for the board grid and retain high-resolution files for displays that need them. Compare the same views and check image quality before publishing.
