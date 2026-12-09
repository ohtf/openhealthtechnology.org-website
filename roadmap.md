# Roadmap

Engineering and content work on the openhealthtechnology.org website. The scheduled nightly agent works from this file as described in [spec/nightly.md](spec/nightly.md). OHTF's organisational roadmap lives in the planning material, not here.

Legend: [x] done, [~] in progress, [ ] not started. Item codes (`R12`, and `HS-1` for house-style audit findings) are stable: never renumber or reuse them. Completed items are removed once done; search the Git history for an item's code to find the work.

Codes already used: R1 to R11 and HS-1 to HS-3. The next new items are R12 and HS-4. Update this line whenever you add an item.

Last house-style audit: 2026-12-04

## Autonomous queue

Work the nightly agent may pick up, in priority order. Anyone may add items here; keep each one small enough to finish, validate and review in one pull request.

- [ ] **R7 - Automate rendered-page and accessibility checks.** Agents check visual changes by hand at phone (390x844), tablet (768x1024) and desktop (1440x900) widths. Add `s/check-pages`, which builds the site, serves `site/` locally, and for each key page (home, a project page, Advisers, Transparency) and each width saves a full-page screenshot to the gitignored `.playwright-mcp/`, fails on horizontal overflow or console errors, and runs an axe-core accessibility scan that fails on serious or critical WCAG 2.2 AA violations. Use `playwright` and `axe-playwright-python` (which bundles axe-core) pinned in `requirements-dev.txt`, with the Chromium that `playwright install chromium` fetches for that pinned version; no npm. Fix or record what the first run finds. Document it in the README and the `s/` list, and use it from [spec/nightly.md](spec/nightly.md) for visual changes. Not in CI yet: decide that once it has proved stable.
- [ ] **R11 - Fix the broken Green Book documentation link.** `s/check-links` (2026-12-09) found `https://pacharanero.github.io/greenbook/` returns 404. It is linked as "Documentation" in the Green Book entry on `docs/projects/candidates.md`. Check where the Greenbook documentation now lives (the repository README at `github.com/pacharanero/greenbook` should say), then update the link or remove it. Do not guess at an address.

## Needs the maintainer

Items that need a decision, information from the planning material, or approval under the agent instructions. The nightly agent does not work on these.

- [ ] **R6 - Add the five listed advisers who have no profile.** On hold (2026-12-07). Tony Yates, Jon Hoeksma, Joel Parker Henderson, James Freed and William Lumb agreed informally to be listed, but none has yet confirmed by email or sent a photo. Add each one only after Marcus confirms both, following "Adding an adviser" in `agent-instructions.md`.
- [ ] **R8 - Name the Turva customer.** Waiting on the customer's consent. The Turva page and the Projects page describe OHTF's first Turva customer only as "an NHS GP federation" (decided 2026-12-07). When Marcus confirms the customer is happy to be named, name it on `docs/projects/turva.md`, and update the matching rule in `agent-instructions.md`.
- [ ] **R9 - Update the site for the Foundation CIC name.** Waiting on Companies House registering the change of name to Open Health Technology Foundation CIC. Then change the registered name in the `mkdocs.yml` footer, the Governance company table and the Incorporation page, remove the "change of name is in progress" notes (Governance, About, Incorporation), publish the change of name certificate on the Transparency pages, and update the registered-name rule in `agent-instructions.md`. Check the name against the Companies House record first.
- [ ] **R10 - Move the forum links to forum.openhealthtechnology.org.** Waiting on Open Health Hub moving to `forum.openhealthtechnology.org`. Then update every `openhealthhub.org` link: the mailing list on the home page, Contact and the footer, the OHTF category on Bring a project and Contact, and the `oct` category on the `oct` project page. Check each new address resolves before changing it.

## House-Style Audit

Audit date: 2026-12-04. No open findings.

Deliberate exceptions: linters are Python tools pinned in `requirements-dev.txt` and installed with pip (pymarkdown for Markdown linting instead of the npm markdownlint, and zizmor installed by pip instead of `taiki-e/install-action`), so the repository has one package ecosystem and the nightly agent never fetches unpinned tools (decided 2026-12-07); no `s/test` or `s/install` (a content site has no test suite or installable binary; `s/build --strict` and `s/check-docs-nav` are the checks); the CI badge and Quick start in the README already follow `repo-presentation.md`.
