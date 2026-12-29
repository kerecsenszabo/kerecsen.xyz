# Changelog

All notable changes to kerecsen.xyz are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [2.0.2] - 2026-12-29

### Added
- Products & projects section on the site and in the generated README.
- Versioned portable CV contract (`data/cv.schema.json`) and website-content schema
  (`data/site.schema.json`), with `scripts/validate_data.py` in CI and release checks.
- Footer release version from `VERSION` and a **Source on GitHub** link.
- Optional local git hooks (`.githooks/`) and installer that sync the committed
  public `data/cv.json` into a local Lifemem knowledge base as `normal` sensitivity
  after commit, merge/pull, rebase/amend or branch checkout. Best-effort and never
  fails git.

### Changed
- Split website-only editorial content into `data/site.json`; `data/cv.json` now contains
  only portable career facts with a versioned schema, a string summary and `bullets`.
- Website display highlights moved to `site.json` as `experience_highlights`; website
  copy is no longer treated as career evidence.
- Bumped the release version to `v2.0.2`.

## [1.0.0] - 2026-12-29

### Added
- Repository baseline: Apache-2.0 licence, NOTICE, CI, tagged release workflow,
  security policy, contributing guide and transparency record.
- Website secret scanner and CI validation of generated site/README.

### Changed
- README now includes CI/licence badges and governance links, generated from the same
  `data/cv.json` source as the site.
