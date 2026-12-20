# Roadmap

Engineering and content work on the openhealthtechnology.org website. The scheduled nightly agent works from this file as described in [spec/nightly.md](spec/nightly.md). OHTF's organisational roadmap lives in the planning material, not here.

Legend: [x] done, [~] in progress, [ ] not started. Item codes (`R12`, and `HS-1` for house-style audit findings) are stable: never renumber or reuse them. Completed items are removed once done; search the Git history for an item's code to find the work.

Codes already used: R1 to R19 and HS-1 to HS-4. The next new items are R20 and HS-5. Update this line whenever you add an item.

Last house-style audit: 2026-12-12

## Autonomous queue

Work the nightly agent may pick up, in priority order. Anyone may add items here; keep each one small enough to finish, validate and review in one pull request.

- [ ] **R15 - Search discovery.** Check canonical URLs, distinct titles and summaries on the built site. Advertise the sitemap in `robots.txt`. Check the sitemap contains only public canonical pages and omit modification dates without reliable evidence. Preserve existing crawler policy.
- [ ] **R16 - Structured data.** Add JSON-LD for the Foundation, website and breadcrumbs. Use one stable `Organization` identifier and the registered legal name from the footer. Describe software only from published project facts. Test that candidate and experimental projects never acquire Foundation Project status through markup.
- [ ] **R17 - Markdown for readers and agents.** Generate a short `llms.txt` guide and linked Markdown versions of public pages with canonical URLs, absolute links and licence information. Include the rendered home page and project safety tables. Check legal wording and redactions against the published HTML. Exclude private material and the membership preview while R12 is behind its flag.
- [ ] **R18 - Public content inventory.** Generate `content.json` from the same public pages as R17. Include title, summary, type, HTML and Markdown URLs and project status where published. Test coverage against the canonical sitemap and check for duplicate entries, broken links and excluded pages in CI.

## Needs the maintainer

Items that need a decision, information from the planning material, or approval under the agent instructions. The nightly agent does not work on these.

- [ ] **R19 - Search performance.** With the maintainer, verify `https://openhealthtechnology.org/` in Google Search Console and Bing Webmaster Tools, submit the sitemap and confirm acceptance. Record a private baseline for indexing, clicks and impressions. Compare equivalent 28-day periods. Keep credentials and search queries out of Git and get approval before any DNS change.

- [ ] **R6 - Add the five listed advisers who have no profile.** On hold (2026-12-07). Tony Yates, Jon Hoeksma, Joel Parker Henderson, James Freed and William Lumb agreed informally to be listed, but none has yet confirmed by email or sent a photo. Add each one only after Marcus confirms both, following "Adding an adviser" in `agent-instructions.md`.
- [ ] **R8 - Name the Turva customer.** Target: January 2027. Waiting on the customer's consent. The Turva page and the Projects page describe OHTF's first Turva customer only as "an NHS GP federation" (decided 2026-12-07). When Marcus confirms the customer is happy to be named, name it on `docs/projects/turva.md`, and update the matching rule in `agent-instructions.md`.
- [~] **R12 - Add the membership page and payment button behind a feature flag.** Target: content agreed and working behind the flag by 28 February 2027, live by 31 March 2027. Payment runs through the Discourse Subscriptions plugin (and through it Stripe) on the OHTF forum, the rebranded Open Health Hub at `forum.openhealthtechnology.org` (R10): paying adds the member's forum account to a group that opens the members-only categories, so the website needs no payment code, only a Join button linking to the forum's subscription page. Done (2026-12-12): `docs/membership.md` with its final structure and `[TBC]` placeholders for the package, prices and terms; the flag (`exclude_docs` and a commented-out menu entry in `mkdocs.yml`), and `s/preview-membership` to serve or build with it on. Remaining: replace every `[TBC]` with wording the directors have approved, point the Join button at the forum's subscription page once the forum has moved, add the terms page, test the join flow end to end with the forum, then launch by uncommenting the menu entry and deleting `exclude_docs` (and the `s/check-docs-nav` exception and `s/preview-membership`). This repository is public: commit prices and terms only once approved.
- [ ] **R14 - Add click-to-open adviser bios to the Advisory Board page.** Requested by Marcus on 2026-12-15. Waiting on bios: Marcus will ask each adviser, and drafts are kept in the planning folder (`team/adviser-bios/`, tracked there as COM-08). Add a bio only once that adviser has approved the exact wording. Each profile opens on click or tap from the adviser's card, works by keyboard and with a screen reader, and degrades to plain text without JavaScript. Check it at phone, tablet and desktop widths in light and dark schemes.
- [ ] **R9 - Update the site for the Foundation CIC name.** Waiting on Companies House registering the change of name to Open Health Technology Foundation CIC. Then change the registered name in the `mkdocs.yml` footer, the Governance company table and the Incorporation page, remove the "change of name is in progress" notes (Governance, About, Incorporation), publish the change of name certificate on the Transparency pages, and update the registered-name rule in `agent-instructions.md`. Check the name against the Companies House record first.
- [ ] **R10 - Move the forum links to forum.openhealthtechnology.org.** Keep the current links until the forum operator confirms that the new domain and legacy redirects are live and verified. This is a website-only handoff; the forum migration is tracked separately.
  - [ ] Verify the new public mailing-list topic (3094), OHTF category (64) and `oct` category (58) as a signed-out visitor. Confirm each old URL redirects to its matching page, not just the new home page.
  - [ ] Update direct forum links in the home page (including the hero), Contact, Bring a project, the `oct` project page, the footer in `mkdocs.yml`, and the hidden membership draft. Search `docs/`, `overrides/` and `mkdocs.yml` for any other old links. Leave membership and payment launch behind its feature flag (R12).
  - [ ] Run the website checks and verify the changed links on the deployed site before closing R10.

## House-Style Audit

Audit date: 2026-12-12. No open findings. One finding was fixed during review: HS-4, add `s/README.md` listing the scripts, which `scripts.md` asks for once a repository has more than three.

Deliberate exceptions: linters are Python tools pinned in `requirements-dev.txt` and installed with pip (pymarkdown for Markdown linting instead of the npm markdownlint, and zizmor installed by pip instead of `taiki-e/install-action`), so the repository has one package ecosystem and the nightly agent never fetches unpinned tools (decided 2026-12-07); no `s/test` or `s/install` (a content site has no test suite or installable binary; `s/build --strict` and `s/check-docs-nav` are the checks); the CI badge and Quick start in the README already follow `repo-presentation.md`.
