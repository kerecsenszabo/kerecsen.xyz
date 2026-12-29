# Changelog

All notable changes to kerecsen.xyz are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Optional local git hooks (`.githooks/`) and installer that sync the committed
  `data/cv.json` into a local Lifemem knowledge base after commit, merge/pull,
  rebase/amend or branch checkout. Best-effort and never fails git.

## [1.0.0] - 2026-12-29

### Added
- Repository baseline: Apache-2.0 licence, NOTICE, CI, tagged release workflow,
  security policy, contributing guide and transparency record.
- Website secret scanner and CI validation of generated site/README.

### Changed
- README now includes CI/licence badges and governance links, generated from the same
  `data/cv.json` source as the site.
