# Agent Instructions

This repository is the public website of the Open Health Technology Foundation (OHTF), built with Zensical and deployed to GitHub Pages at openhealthtechnology.org. It is not OHTF's planning repository and holds no project code.

This file is the entry point for AI coding agents. Read it before changing anything.

## Read First

- [README.md](README.md) - layout, setup and checks.
- [CONTRIBUTING.md](CONTRIBUTING.md) - writing style.
- [pacharanero/house-style](https://github.com/pacharanero/house-style) - cross-repo standards, especially `docs.md` (Zensical, Pages deploy), `ui.md` (interface design) and `ci.md` (action pinning, Dependabot).
- OHTF planning material (governance, legal, roadmap) is the upstream source of truth for what this site says. It lives outside this repository; ask the maintainer where if you need it.

## Core Invariants

- The registered company is **Open Health Technology CIC**, company number 17544421, incorporated 27 October 2026. "Open Health Technology Foundation CIC" is the intended later name, pending sensitive-word approval; never present it as the registered name until the rename is filed. Keep the footer's legal disclosures (registered name, number, place of registration, registered office) accurate and matching the Companies House record. The registered office is the accountant's office: 5 Brooklands Road, Sale, M33 3SD.
- Published legal documents under `docs/transparency/` are reproduced verbatim from what was filed. Never edit their wording; redact personal data only, and say so.
- Write about OHTF as a business-as-usual operation. Do not track the organisation's own progress on the site: no "intend to", "will be confirmed", "draft", "in preparation", "being set up", "so far" or founding-timeline status updates. State what OHTF is and does in the present tense. The only permitted in-progress statement is the one-line note that a change of name to Open Health Technology Foundation CIC is in progress.
- Foundation Projects are those whose repositories live under github.com/ohtf; `oct` (Open Clinical Terminology) was the first, then the `nhs-number` Python package (`ohtf/nhs-number-py`), `clincalc` and Digital PEWS (`ohtf/digital-pews`). The Foundation Projects table in the org profile (`ohtf/.github`, `profile/README.md`) must stay in step with the projects page. Never present a candidate project as owned or maintained by OHTF; label candidates as candidates. Experimental projects (currently opengrowth, `ohtf/opengrowth`, and Panic Button, `ohtf/panic-button`, formerly called Muster) are early work started within OHTF, not yet proposed as Foundation Projects; label them Experimental, say plainly they are not ready for use, and keep them out of the Foundation Projects lists and the org profile. The Projects nav groups pages as Foundation Projects, Candidate projects (`docs/projects/candidates.md`) and Experimental.
- Every Foundation Project has its own page at `docs/projects/<slug>.md`, listed in the Projects nav, with: an intro, a section explaining the problem the project solves under a heading specific to that project (for example "One checked version of each clinical score"; never a generic heading such as "Why it matters"), "In action" (a screenshot, recording or genuine captured output, never mocked up, and never real patient data), and a "Key facts" table covering at least lifecycle status, licence, maintainer, Clinical Safety Officer, medical device position and clinical safety documentation. Take every key fact from the project's own repository (README, `SAFETY.md`, regulatory documents); where the project records nothing, say so plainly rather than inferring. End the table with the link to `transparency/why-we-publish.md`. Each project page also has a "Core team" section listing its core team members, linked to the Advisory Board page; anyone on a core team who is a founder or adviser carries the same project in their `core_teams` list on the Advisory Board page, which renders as a "... core team" line under their role. A project without a page on this site (such as Turva) is listed by `name` only and shows as plain text; add its `page` once it has one. Keep the two in step.
- Do not publish confidential planning material: partner negotiations, named director or non-executive candidates, customer information, procurement documents.
- Do not name a customer until Marcus confirms the customer is happy to be named. The Turva customer is described only as "an NHS GP federation" (decided 7 December 2026).
- The Transparency page names Baw Medical Ltd as the source of OHTF's founding grant but does not state the amount (decided 7 December 2026). Do not promise to publish board decisions, minutes or decision summaries: most decisions show in what OHTF does, and a log would be work nobody yet reads.
- Every page under `docs/` appears in `nav:` in `mkdocs.yml`.
- Advisers are listed only with their agreement to be named and pictured, and the Advisory Board page (`docs/about/advisers.md`, kept at `/about/advisers/`) is never published with an empty list. Follow [Adding an adviser](#adding-an-adviser) for every one.
- Brand colours are defined once, as tokens at the top of `docs/stylesheets/extra.css`: Surgical Green (`#0D4A3B`) and its white-mixed tint scale (80, 60, 40, 20, 10), from OHTF's branding reference in the planning material. No accent or complementary colours have been chosen; do not introduce any, or any other near-matching greens. For depth, use black or white at low opacity over a brand colour. Keep text and interactive states at WCAG AA contrast or better.
- Brand typefaces are Atkinson Hyperlegible Next for text and Atkinson Hyperlegible Mono for code, both under the SIL Open Font License (chosen 30 November 2026). They are self-hosted: `docs/stylesheets/fonts.css` declares them from the variable WOFF2 files in `docs/assets/fonts/` (each family with its `OFL.txt`), and `theme.font` is `false` in `mkdocs.yml`, so pages make no request to Google Fonts. Never re-enable `theme.font` or link a font CDN. Do not reintroduce Inter or JetBrains Mono, and avoid other default-template fonts such as Geist, DM Sans, Manrope, Poppins and Ubuntu. Other OHTF docs sites copy `fonts.css` and `docs/assets/fonts/` from here unchanged, so change typography here first and then update them; Digital PEWS picks it up through `s/sync-ohtf-theme`. The social card in `design/social-card.html` uses the same local font file; rerun `s/brand-images` after changing it.
- Landing-page hero copy, the hero's project showcase and the trust band under it live in `docs/index.md` front matter, not in `overrides/home.html`. Showcase items are copied from each project page's "In action" section: genuine output, never mocked up and never real patient data. The trust band's faces and count come from the Advisory Board page's front matter automatically.
- British English, no em dashes, no hard-wrapped Markdown.

## Voice

OHTF should read as principled and distinctive, not as a generic health tech consultancy. It also bids for work with conservative public-sector organisations such as NHS England, so the site must be safe for that audience.

- **Outspoken on principle.** State positions on ethics, governance and power plainly. Do not water them down into corporate neutrality.
- **Never punch down.** Criticise ideas, structures and the powerful, never individuals or the less powerful.
- **No reputational liabilities.** Nothing a cautious public-sector reader would see as a risk, such as references to hacktivist groups or illegal activity.
- **Respectful of peer organisations.** Comparisons with other bodies stay factual about what each is for, not dismissive.

## Workflow

- `s/docs` - serve locally with live reload.
- `s/build` - build into `site/`.
- `s/headshot <photo> <slug> [gravity]` - turn a supplied photo into an adviser headshot in `docs/assets/advisers/`.
- `s/check-docs-nav` - fail on orphaned or missing nav pages.
- `s/lint` - run every linter pinned in `requirements-dev.txt`: Markdown (`s/markdownlint`), REUSE licensing (`reuse lint`) and workflow security (`zizmor`); name some to run only those, for example `s/lint markdown`.
- `s/markdownlint` - lint every tracked Markdown file with pymarkdown (from `requirements-dev.txt`), configured in `.pymarkdown.json`. Italics use underscores (`_text_`) and bold uses asterisks.

## Adding an adviser

Use this procedure for every adviser, in this order. Start only when Marcus confirms the adviser has agreed formally by email and has sent their photo; informal agreement is not enough.

1. **Record them in the planning material.** In `team/advisors.md` in the OHTF planning folder (ask the maintainer where it is), add them under `## Confirmed`, as a `### <display name>` heading with their details below: display name (including any title), role, photo source, and the date added. Check they are already in that file's "Listed Advisers" consent list; if not, stop and ask. Never record private contact details there.
2. **Make the headshot.** Download the supplied photo into its own new, empty temporary directory, then run `s/headshot <photo> <slug>`. If the photo is a screenshot or a wide scene (app buttons, other people, the subject small in frame), first crop it to head and shoulders with `magick <photo> -crop WxH+X+Y +repage <cropped>` into the same temporary directory, and run `s/headshot` on the cropped copy (slug is their name in lowercase hyphen-case, for example `michael-barton`). Every photo goes through `s/headshot`, never by hand (it also writes the small copy in `docs/assets/advisers/thumbs/` that the home page uses; commit both), so all headshots share the same monochrome treatment, evened-out tonality, square crop and stripped metadata. Open the result and check the face is not cut off; if it is, rerun with `north` or another gravity.
3. **Add them to the site.** Add an entry to the `advisers:` front matter of `docs/about/advisers.md` in alphabetical order of surname (ignoring titles such as Dr and Prof), with `ohtf_role` (their role with OHTF, such as "Technical adviser"; may be left out if none is given and they have a `core_teams` entry instead) and an optional `affiliation` (with an optional `affiliation_link` of `text` and `url` to link one word or phrase in it, such as the organisation or project name) (their main job or post elsewhere, shown first) (or `founders:` for OHTF's founders, who are listed first; their founder and adviser role is distinct from their role as directors), with `name`, `role` and `photo: assets/advisers/<slug>.jpg`. Use the name and role exactly as recorded in step 1.
4. **Check and commit.** Run the checks below, inspect the Advisory Board page at phone, tablet and desktop widths in light and dark schemes, and commit with a message like `feat(about): add <name> as an adviser`.

## Adding a press mention

`docs/about/press.md` lists coverage of OHTF, newest first, under a heading for each year. Each entry is one paragraph: the publication date and outlet in bold, the headline linked to the original article, the author, and one neutral sentence saying what the piece covers and who is quoted. Use advisers' names as they appear on the Advisory Board page. Do not quote or restate the article's claims, plans or figures as OHTF's own; the link is the record. Check the link resolves before adding it, and add a dated line to the planning folder's `changelog.md`.

## Before Every Commit

```sh
s/check-docs-nav
s/lint
s/build --strict
s/check-seo
```

For visual changes, inspect the rendered site at phone (390x844), tablet (768x1024) and desktop (1440x900) widths, in light and dark schemes.

## Scheduled runs

A scheduled cloud agent runs nightly at 06:30 Europe/London. It follows [spec/nightly.md](spec/nightly.md) and takes its work from [roadmap.md](roadmap.md). Change its priorities or permissions by committing to those files; the next run picks the change up from `main`. Unlike interactive agents, it never pushes to `main` itself: it opens at most one pull request at a time for review.

## Git Workflow

- Commit each validated, coherent change with a conventional commit message, signed off (`git commit -s`).
- Push each validated commit to `main` without waiting to be asked. Changes are atomic, conventional commits that are easy to roll back, and every push redeploys the site, so check the deploy succeeds and the live page shows the change (standing permission from Marcus Baw, 2026-11-14).

## Embedding a video

Decided 6 December 2026: where an OHTF project is discussed on Marcus Baw's YouTube channel, [@EverythingDigitalHealth](https://www.youtube.com/@EverythingDigitalHealth), the video may be embedded on that project's page, but only once Marcus has approved that specific video. Never embed a video without his approval, or videos from any other channel. Name the video and record the approval in the commit message.

Embed it so the page makes no request to YouTube until the reader chooses to play, as the Digital PEWS page does (`docs/projects/digital-pews.md`):

1. Save the video's thumbnail to `docs/assets/videos/<video-id>.jpg` at 1280 x 720 with metadata stripped (`magick <thumbnail> -resize 1280x720 -strip -quality 80 <output>`).
2. In a `<figure class="ohtf-video-figure" markdown>`, link that thumbnail to the video's YouTube address with the attributes `{ .ohtf-video data-youtube-id="<video-id>" data-title="<video title>" }`. Start the image's alt text with "Play video:", and say in the caption that the video loads from YouTube only when played.
3. `docs/javascripts/video.js` swaps the link for the `youtube-nocookie.com` player when clicked. Without JavaScript the link opens YouTube. Never use a plain YouTube `<iframe>` in page content.

## Approval Required

Ask before force-pushing, changing GitHub Pages or DNS settings, editing workflow permissions, or publishing anything that describes OHTF's legal status, governance or partners differently from the planning material.
