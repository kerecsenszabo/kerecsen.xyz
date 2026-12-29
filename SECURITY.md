# Security Policy

kerecsen.xyz is a static personal site, so the attack surface is intentionally small.

## Supported versions

| Version | Supported |
|---|---|
| 1.x | yes |

## Reporting a vulnerability

Please **do not open a public issue**. Use GitHub's private vulnerability reporting:
go to the [Security tab](https://github.com/kerecsenszabo/kerecsen.xyz/security) and
choose **Report a vulnerability**.

Include affected files or URLs, reproduction steps, impact and any suggested fix. Do not
include private credentials or third-party personal data.

You can expect an initial response within about a week. Coordinated disclosure is
appreciated; credit will be given unless you prefer otherwise.

## Scope

In scope:

- generated HTML/CSS and generator scripts in this repository
- GitHub Actions workflows (permissions, untrusted input, generated commits)
- accidental inclusion of secrets, private CV fields or tracking scripts
- XSS or unsafe link handling introduced by the site or generators

Out of scope:

- GitHub Pages, GitHub Actions or domain-registrar platform vulnerabilities
- the intentionally public contact details and CV content in `data/cv.json`, the
  generated README and the published site
- social engineering or denial of service against the static host

## Security model in one paragraph

The published site is static files served by GitHub Pages. It has no backend, database,
login, cookies, analytics or third-party scripts. `data/cv.json` is the only content
source; generators write `index.html` and `README.md`. CI runs with read-only
permissions; the existing generation workflow has `contents: write` only to commit the
regenerated files and uses the repository-scoped `GITHUB_TOKEN`. The secret scanner checks
tracked files for credential shapes and absolute home paths while allowing the owner's
intentionally public CV contact fields. Do not put private keys, tokens, private addresses
or non-public CV data in this repository or its issues.
