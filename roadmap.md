# Roadmap

Engineering and content work on the openhealthtechnology.org website. The scheduled nightly agent works from this file as described in [spec/nightly.md](spec/nightly.md). OHTF's organisational roadmap lives in the planning material, not here.

Legend: [x] done, [~] in progress, [ ] not started. Item codes (`R12`) are stable: never renumber or reuse them.

Last house-style audit: never

## Autonomous queue

Work the nightly agent may pick up, in priority order. Anyone may add items here; keep each one small enough to finish, validate and review in one pull request.

- [ ] **R1 - Add an external link check script.** Add `s/check-links`, which extracts every `http(s)` URL from `docs/` and `overrides/` and reports those that fail twice, treating 403 and 429 as "could not check". Prefer a small bash or standard-library Python script over a new dependency; if a tool such as lychee is clearly better, follow house-style `dependencies.md`. Document it in the README and `s/` list, and use it from [spec/nightly.md](spec/nightly.md).
- [ ] **R2 - Add pull request and issue templates.** Add `.github/pull_request_template.md` and bug report and feature request issue templates, adapted from house-style `examples/new-repo-template/` to a content website.
- [ ] **R3 - Lint Markdown in CI.** Add a markdownlint configuration based on house-style `examples/new-repo-template/markdownlint.json` (no line-length rule, since Markdown is not hard-wrapped), fix existing violations, and run it in `ci.yml` with SHA-pinned actions.
- [ ] **R4 - Make the repository REUSE compliant.** Follow house-style `licensing.md`: add `LICENSES/`, a `REUSE.toml` covering content, scripts, fonts (OFL) and images, and a REUSE lint step in CI.

## Needs the maintainer

Items that need a decision, information from the planning material, or approval under the agent instructions. The nightly agent does not work on these.

## Done
