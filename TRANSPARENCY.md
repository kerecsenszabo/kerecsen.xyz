# Transparency: how kerecsen.xyz is built

kerecsen.xyz is a small static personal site and CV. This page records how it is
generated, who built what, and what is verified.

## At a glance

| | |
|---|---|
| **Release** | v2.0.2, 2026-12-29 |
| **Maintainer / human** | Kerecsen Szabó — content, design direction, decisions, accountability |
| **AI coding agent** | OpenCode — Plan agent for design discussion, Build agent for implementation |
| **Model** | DeepSeek V4.1 Flash 1214 (`deepseek-v4.1-flash:1214`), provider: Ollama Cloud |
| **Hosting** | Static GitHub Pages site at `kerecsen.xyz` |
| **Commit authorship** | Commits use the maintainer's git identity; the agent wrote code and commit messages |

## Single source of truth

Career facts live in `data/cv.json`, the canonical portable CV validated by
`data/cv.schema.json`. Website-only editorial copy lives in `data/site.json`, validated by
`data/site.schema.json`. `scripts/generate_site.py` writes `index.html` and
`scripts/generate_readme.py` writes `README.md` from both files plus `VERSION`. The GitHub
Actions workflow `Generate site and README from CV` validates the data, regenerates and
commits those outputs when the data, version, scripts or styles change. The footer shows
the release version and links to this repository.

The split keeps website marketing copy out of the career evidence consumed by
`ai-job-assistant` and Lifemem. The contact details in the CV are intentionally public —
they are the published contact information of the site owner, not leaked private data.

The site is plain HTML, CSS and a small inline theme script. It has no analytics,
cookies, tracking pixels, account system, backend or external JavaScript. Fonts and
assets are served from the same origin.

## Work done by the AI agent (under the maintainer's direction)

- Authored/updated the generator scripts and site design as directed by the maintainer.
- Added the repository baseline in v1.0.0: Apache-2.0 licence, NOTICE, CI, release
  workflow, security policy, contributing guide, changelog and this page.
- Added a secret scanner for CI and README governance links.
- Split portable career facts (`data/cv.json`) from website content (`data/site.json`) in
  v2.0.2, added JSON Schemas and CI validation, moved website display highlights into
  `data/site.json`, and added the version and source link to the site footer.

## What was verified — and what was not

**Verified**

- `scripts/generate_site.py` and `scripts/generate_readme.py` run successfully with
  Python 3.12+ and only the standard library.
- `scripts/validate_data.py` validates both data files against their JSON Schemas when
  `jsonschema` is installed, as it is in CI.
- Generated HTML and README are committed alongside the CV and site data sources.
- CI runs data validation, generation, Python syntax checks and the repository secret scan.
- The secret scan checks tracked files for credential shapes and absolute home paths;
  public CV contact fields are intentionally allowed.

**Not verified**

- Cross-browser visual regression and screen-reader testing on every page variant.
- No independent security audit or human line-by-line review. Code is AI-assisted and
  may contain subtle issues.
- Search-engine indexing and DNS/hosting configuration depend on GitHub Pages and the
  domain registrar, not this repository alone.

## Sources consulted

Implementation used the Python standard library and public GitHub Pages / GitHub
Actions documentation. No code was copied from third-party projects. Fonts, if any, are
system fonts; no third-party analytics or scripts are embedded.

## Reproduce the checks

```bash
git clone https://github.com/kerecsenszabo/kerecsen.xyz && cd kerecsen.xyz
git checkout v2.0.2
python3 -m pip install jsonschema
python3 scripts/validate_data.py
python3 scripts/generate_site.py
python3 scripts/generate_readme.py
python3 -m py_compile scripts/generate_site.py scripts/generate_readme.py scripts/validate_data.py scripts/secret_scan.py
python3 scripts/secret_scan.py
```
