# Roadmap

Engineering and content work on the openhealthtechnology.org website. The scheduled nightly agent works from this file as described in [spec/nightly.md](spec/nightly.md). OHTF's organisational roadmap lives in the planning material, not here.

Legend: [x] done, [~] in progress, [ ] not started. Item codes (`R12`, and `HS-1` for house-style audit findings) are stable: never renumber or reuse them.

Last house-style audit: 2026-12-04

## Autonomous queue

Work the nightly agent may pick up, in priority order. Anyone may add items here; keep each one small enough to finish, validate and review in one pull request.

- [x] **R1 - Add an external link check script.** Add `s/check-links`, which extracts every `http(s)` URL from `docs/` and `overrides/` and reports those that fail twice, treating 403 and 429 as "could not check". Prefer a small bash or standard-library Python script over a new dependency; if a tool such as lychee is clearly better, follow house-style `dependencies.md`. Document it in the README and `s/` list, and use it from [spec/nightly.md](spec/nightly.md). Done 2026-12-05.
- [x] **R2 - Add pull request and issue templates.** Add `.github/pull_request_template.md` and bug report and feature request issue templates, adapted from house-style `examples/new-repo-template/` to a content website. Done 2026-12-06.
- [x] **R3 - Lint Markdown in CI.** Use pymarkdown (`pymarkdownlnt`, pinned in `requirements-dev.txt`), a Python implementation of the markdownlint rules, rather than the npm `markdownlint-cli2`, so the repository stays Python-only and the nightly agent never fetches unpinned tools. Port the settings of house-style `examples/new-repo-template/markdownlint.json` into a checked-in pymarkdown configuration, with no line-length rule (MD013) since Markdown is not hard-wrapped, and allow the raw HTML and front matter the site uses. Add `s/markdownlint`, fix the existing violations, and run it in `ci.yml` after installing `requirements-dev.txt`. Done 2026-12-07: `.pymarkdown.json`, `s/markdownlint` and a CI step; the only house-style setting not carried over is md046 (code block style), off because Zensical admonition bodies are indented. The home page's H1 carries a documented md025 exception.
- [x] **R4 - Make the repository REUSE compliant.** Follow house-style `licensing.md`: add `LICENSES/`, a `REUSE.toml` covering content, scripts, fonts (OFL) and images, and a `reuse lint` step in CI using the `reuse` pinned in `requirements-dev.txt`, so CI and local runs use the same version. Done 2026-12-08: `LICENSES/`, `REUSE.toml` and a `reuse lint` CI step. Adviser headshots and video thumbnails carry `LicenseRef-OHTF-Used-With-Permission` (not reusable), and the Crown copyright incorporation documents carry OGL-UK-3.0.

## Needs the maintainer

Items that need a decision, information from the planning material, or approval under the agent instructions. The nightly agent does not work on these.

- [ ] **R6 - Add the five listed advisers who have no profile.** On hold (2026-12-07). Tony Yates, Jon Hoeksma, Joel Parker Henderson, James Freed and William Lumb agreed informally to be listed, but none has yet confirmed by email or sent a photo. Add each one only after Marcus confirms both, following "Adding an adviser" in `agent-instructions.md`.

## House-Style Audit

Audit date: 2026-12-04

Standards reviewed: `AGENTS.md`, `new-repos.md`, `agents.md`, `security.md`, `licensing.md`, `scripts.md`, `repo-presentation.md`, `docs.md`, `specs.md`, `ci.md`. Not applicable: Rust, Tauri, presentation, skill and clinical-safety standards (the site holds no project code).

Strongest compliant patterns: SHA-pinned actions with `# vX.Y.Z` comments and least-privilege `permissions` in `.github/workflows/`, Dependabot with cooldowns and grouping for `pip` and `github-actions`, a pinned `zensical` in `requirements.txt` with no MkDocs or Material leftovers, an artifact-based Pages deploy, an `s/` script set with `s/docs` and `s/build`, and agent instructions with a nightly runbook. Licence, lint and templates gaps are already tracked as R1 to R4 above.

### P1 - Safety, Supply Chain, Release, And CI

- [x] **HS-1 - Run zizmor on the workflows in CI.** `.github/workflows/ci.yml` runs only the nav check and the build; `ci.md` requires every repository with GitHub Actions to run Zizmor as a separate blocking job. Install it from `requirements-dev.txt` (pinned, updated by Dependabot) rather than `taiki-e/install-action`, so CI and local runs share one version, then run `zizmor --strict-collection .`. Done when `ci.yml` has a zizmor job that passes on `main`. Done 2026-12-08: a separate `workflow-security` job in `ci.yml` runs `s/lint zizmor` with the workflow token for online audits. Run against the whole repository, zizmor 1.33.1 flagged Dependabot cooldowns under 7 days (house-style's baseline allows 1), so the cooldowns are now 7 days, or 14 for major updates.

### P3 - Polish, Consistency, Or Future Enforcement

- [x] **HS-2 - Add `s/lint` as the canonical lint entry point.** `s/` has no `s/lint`, which `scripts.md` names for running the project's linters. Add it once R4 and HS-1 land, running `s/markdownlint`, `reuse lint` and `zizmor` from `.venv/bin/`, so CI and local runs share one command. Done when `s/lint` runs all three and is used by `ci.yml`. Done 2026-12-08: `s/lint` runs all three, or the ones named; CI runs `s/lint markdown reuse` in the check job and `s/lint zizmor` in its own job.
- [x] **HS-3 - Complete the GitHub repository metadata.** `repo-presentation.md` expects a one-line description matching the README, 3 to 8 topics and a custom social preview image. Checked 2026-12-04: the description already matches the README one-liner, but the repository has no topics and no custom social preview. These are repository settings, so they need the maintainer. Done when 3 to 8 topics (for example `healthcare`, `open-source`, `nhs`, `zensical`) are set and `docs/assets/social-card.png` is uploaded as the social preview. Done 2026-12-08: topics `clinical-safety`, `health-informatics`, `healthcare`, `nhs`, `open-source` and `zensical`; social preview uploaded by Marcus. The description still matches the README one-liner.

Deliberate exceptions: linters are Python tools pinned in `requirements-dev.txt` and installed with pip (pymarkdown for Markdown linting instead of the npm markdownlint, and zizmor installed by pip instead of `taiki-e/install-action`), so the repository has one package ecosystem and the nightly agent never fetches unpinned tools (decided 2026-12-07); no `s/test` or `s/install` (a content site has no test suite or installable binary; `s/build --strict` and `s/check-docs-nav` are the checks); the CI badge and Quick start in the README already follow `repo-presentation.md`.

## Done

- [x] **R5 - Fix TLS on the Matrix homeserver.** Closed 2026-12-06 without a fix: the Matrix server was a testbed that OHTF is not pursuing for now, so the `/.well-known/matrix/` discovery files and their copy step in `s/build` were removed instead.
