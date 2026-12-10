# Roadmap

Engineering and content work on the openhealthtechnology.org website. The scheduled nightly agent works from this file as described in [spec/nightly.md](spec/nightly.md). OHTF's organisational roadmap lives in the planning material, not here.

Legend: [x] done, [~] in progress, [ ] not started. Item codes (`R12`, and `HS-1` for house-style audit findings) are stable: never renumber or reuse them. Completed items are removed once done; search the Git history for an item's code to find the work.

Codes already used: R1 to R13 and HS-1 to HS-3. The next new items are R14 and HS-4. Update this line whenever you add an item.

Last house-style audit: 2026-12-04

## Autonomous queue

Work the nightly agent may pick up, in priority order. Anyone may add items here; keep each one small enough to finish, validate and review in one pull request.

- [ ] **R13 - Fix the code-block line anchors that fail the accessibility check.** `s/check-pages` (R7) finds a serious axe `link-name` violation on every project page with a code block (for example `docs/projects/clincalc.md`): the highlighter renders empty `#__codelineno-N-M` anchor links. Fix by turning off `anchor_linenums` in the code highlighting configuration, if Zensical lets `mkdocs.yml` do so without dropping its default Markdown extensions; otherwise find another way. Checked 2026-12-10 against Zensical 0.1.5: its defaults set `anchor_linenums: true` in `zensical/config.py`, and setting `markdown_extensions` in `mkdocs.yml` replaces the whole default list rather than merging, so a config-only fix means copying and maintaining every default extension. Then `s/check-pages` should pass.

## Needs the maintainer

Items that need a decision, information from the planning material, or approval under the agent instructions. The nightly agent does not work on these.

- [ ] **R6 - Add the five listed advisers who have no profile.** On hold (2026-12-07). Tony Yates, Jon Hoeksma, Joel Parker Henderson, James Freed and William Lumb agreed informally to be listed, but none has yet confirmed by email or sent a photo. Add each one only after Marcus confirms both, following "Adding an adviser" in `agent-instructions.md`.
- [ ] **R8 - Name the Turva customer.** Target: January 2027. Waiting on the customer's consent. The Turva page and the Projects page describe OHTF's first Turva customer only as "an NHS GP federation" (decided 2026-12-07). When Marcus confirms the customer is happy to be named, name it on `docs/projects/turva.md`, and update the matching rule in `agent-instructions.md`.
- [ ] **R12 - Add the membership page and payment button behind a feature flag.** Target: working behind the flag by 28 February 2027, live by 31 March 2027. Build a membership page (who it is for, the benefits, prices, terms) and a payment button that starts Stripe Checkout, plus its menu entry. Everything stays out of the deployed site until a single documented switch is turned on: the default build and `s/docs` leave it out, and a flag (for example `s/docs --membership`) includes it for local testing. Find a mechanism Zensical supports, such as a second config that inherits `mkdocs.yml`, and check the default build contains no trace of the page. This repository is public, so the flag hides the page from visitors but not from GitHub: use placeholders for prices, terms and the payment link until the directors approve them, and check the payment flow end to end locally before launch.
- [ ] **R9 - Update the site for the Foundation CIC name.** Waiting on Companies House registering the change of name to Open Health Technology Foundation CIC. Then change the registered name in the `mkdocs.yml` footer, the Governance company table and the Incorporation page, remove the "change of name is in progress" notes (Governance, About, Incorporation), publish the change of name certificate on the Transparency pages, and update the registered-name rule in `agent-instructions.md`. Check the name against the Companies House record first.
- [ ] **R10 - Move the forum links to forum.openhealthtechnology.org.** Waiting on Open Health Hub moving to `forum.openhealthtechnology.org`. Then update every `openhealthhub.org` link: the mailing list on the home page, Contact and the footer, the OHTF category on Bring a project and Contact, and the `oct` category on the `oct` project page. Check each new address resolves before changing it.

## House-Style Audit

Audit date: 2026-12-04. No open findings.

Deliberate exceptions: linters are Python tools pinned in `requirements-dev.txt` and installed with pip (pymarkdown for Markdown linting instead of the npm markdownlint, and zizmor installed by pip instead of `taiki-e/install-action`), so the repository has one package ecosystem and the nightly agent never fetches unpinned tools (decided 2026-12-07); no `s/test` or `s/install` (a content site has no test suite or installable binary; `s/build --strict` and `s/check-docs-nav` are the checks); the CI badge and Quick start in the README already follow `repo-presentation.md`.
