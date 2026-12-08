# Roadmap

Engineering and content work on the openhealthtechnology.org website. The scheduled nightly agent works from this file as described in [spec/nightly.md](spec/nightly.md). OHTF's organisational roadmap lives in the planning material, not here.

Legend: [x] done, [~] in progress, [ ] not started. Item codes (`R12`, and `HS-1` for house-style audit findings) are stable: never renumber or reuse them. Completed items are removed once done; search the Git history for an item's code to find the work.

Codes already used: R1 to R6 and HS-1 to HS-3. The next new items are R7 and HS-4. Update this line whenever you add an item.

Last house-style audit: 2026-12-04

## Autonomous queue

Work the nightly agent may pick up, in priority order. Anyone may add items here; keep each one small enough to finish, validate and review in one pull request.

## Needs the maintainer

Items that need a decision, information from the planning material, or approval under the agent instructions. The nightly agent does not work on these.

- [ ] **R6 - Add the five listed advisers who have no profile.** On hold (2026-12-07). Tony Yates, Jon Hoeksma, Joel Parker Henderson, James Freed and William Lumb agreed informally to be listed, but none has yet confirmed by email or sent a photo. Add each one only after Marcus confirms both, following "Adding an adviser" in `agent-instructions.md`.

## House-Style Audit

Audit date: 2026-12-04. No open findings.

Deliberate exceptions: linters are Python tools pinned in `requirements-dev.txt` and installed with pip (pymarkdown for Markdown linting instead of the npm markdownlint, and zizmor installed by pip instead of `taiki-e/install-action`), so the repository has one package ecosystem and the nightly agent never fetches unpinned tools (decided 2026-12-07); no `s/test` or `s/install` (a content site has no test suite or installable binary; `s/build --strict` and `s/check-docs-nav` are the checks); the CI badge and Quick start in the README already follow `repo-presentation.md`.
