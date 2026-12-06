# Roadmap

Engineering and content work on the openhealthtechnology.org website. The scheduled nightly agent works from this file as described in [spec/nightly.md](spec/nightly.md). OHTF's organisational roadmap lives in the planning material, not here.

Legend: [x] done, [~] in progress, [ ] not started. Item codes (`R12`, and `HS-1` for house-style audit findings) are stable: never renumber or reuse them.

Last house-style audit: 2026-12-04

## Autonomous queue

Work the nightly agent may pick up, in priority order. Anyone may add items here; keep each one small enough to finish, validate and review in one pull request.

- [x] **R1 - Add an external link check script.** Add `s/check-links`, which extracts every `http(s)` URL from `docs/` and `overrides/` and reports those that fail twice, treating 403 and 429 as "could not check". Prefer a small bash or standard-library Python script over a new dependency; if a tool such as lychee is clearly better, follow house-style `dependencies.md`. Document it in the README and `s/` list, and use it from [spec/nightly.md](spec/nightly.md). Done 2026-12-05.
- [x] **R2 - Add pull request and issue templates.** Add `.github/pull_request_template.md` and bug report and feature request issue templates, adapted from house-style `examples/new-repo-template/` to a content website. Done 2026-12-06.
- [ ] **R3 - Lint Markdown in CI.** Add a markdownlint configuration based on house-style `examples/new-repo-template/markdownlint.json` (no line-length rule, since Markdown is not hard-wrapped), fix existing violations, and run it in `ci.yml` with SHA-pinned actions.
- [ ] **R4 - Make the repository REUSE compliant.** Follow house-style `licensing.md`: add `LICENSES/`, a `REUSE.toml` covering content, scripts, fonts (OFL) and images, and a REUSE lint step in CI.

## Needs the maintainer

Items that need a decision, information from the planning material, or approval under the agent instructions. The nightly agent does not work on these.

- [ ] **R5 - Fix TLS on the Matrix homeserver.** The site publishes `/.well-known/matrix/client` and `/.well-known/matrix/server`, which point clients and federation at `matrix.openhealthtechnology.org`, but a TLS handshake to that host fails (`tlsv1 alert internal error`, checked 2026-12-04 from outside the nightly sandbox). Until it is fixed, Matrix clients and other homeservers cannot reach OHTF. Done when `curl https://matrix.openhealthtechnology.org/_matrix/client/versions` succeeds, or the discovery files are removed if Matrix is not being run.

## House-Style Audit

Audit date: 2026-12-04

Standards reviewed: `AGENTS.md`, `new-repos.md`, `agents.md`, `security.md`, `licensing.md`, `scripts.md`, `repo-presentation.md`, `docs.md`, `specs.md`, `ci.md`. Not applicable: Rust, Tauri, presentation, skill and clinical-safety standards (the site holds no project code).

Strongest compliant patterns: SHA-pinned actions with `# vX.Y.Z` comments and least-privilege `permissions` in `.github/workflows/`, Dependabot with cooldowns and grouping for `pip` and `github-actions`, a pinned `zensical` in `requirements.txt` with no MkDocs or Material leftovers, an artifact-based Pages deploy, an `s/` script set with `s/docs` and `s/build`, and agent instructions with a nightly runbook. Licence, lint and templates gaps are already tracked as R1 to R4 above.

### P1 - Safety, Supply Chain, Release, And CI

- [ ] **HS-1 - Run zizmor on the workflows in CI.** `.github/workflows/ci.yml` runs only the nav check and the build; `ci.md` requires every repository with GitHub Actions to run Zizmor as a separate blocking job (pinned release via a SHA-pinned `taiki-e/install-action` with `fallback: none`, then `zizmor --strict-collection .`). Done when `ci.yml` has a zizmor job that passes on `main`.

### P3 - Polish, Consistency, Or Future Enforcement

- [ ] **HS-2 - Add `s/lint` as the canonical lint entry point.** `s/` has no `s/lint`, which `scripts.md` names for running the project's linters. Add it once R3 lands, so CI and local runs share one command. Done when `s/lint` runs markdownlint and is used by `ci.yml`.
- [ ] **HS-3 - Complete the GitHub repository metadata.** `repo-presentation.md` expects a one-line description matching the README, 3 to 8 topics and a custom social preview image. Checked 2026-12-04: the description already matches the README one-liner, but the repository has no topics and no custom social preview. These are repository settings, so they need the maintainer. Done when 3 to 8 topics (for example `healthcare`, `open-source`, `nhs`, `zensical`) are set and `docs/assets/social-card.png` is uploaded as the social preview.

Deliberate exceptions: no `s/test` or `s/install` (a content site has no test suite or installable binary; `s/build --strict` and `s/check-docs-nav` are the checks); the CI badge and Quick start in the README already follow `repo-presentation.md`.

## Done
