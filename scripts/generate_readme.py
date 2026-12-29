#!/usr/bin/env python3
"""Generate README.md from data/cv.json and data/site.json.

Run: python3 scripts/generate_readme.py
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CV_PATH = ROOT / "data" / "cv.json"
SITE_DATA_PATH = ROOT / "data" / "site.json"
README_PATH = ROOT / "README.md"


def summary_paragraphs(cv: dict) -> list[str]:
    """Split the portable summary string into paragraphs for rendering."""
    return [part.strip() for part in re.split(r"\n\s*\n", cv["summary"]) if part.strip()]


def main() -> None:
    cv = json.loads(CV_PATH.read_text(encoding="utf-8"))
    site = json.loads(SITE_DATA_PATH.read_text(encoding="utf-8"))

    lines: list[str] = []
    add = lines.append

    add(f"# [kerecsen.xyz](https://kerecsen.xyz)")
    add("")
    add(
        "[![CI](https://github.com/kerecsenszabo/kerecsen.xyz/actions/workflows/ci.yml/"
        "badge.svg?branch=main)](https://github.com/kerecsenszabo/kerecsen.xyz/actions/"
        "workflows/ci.yml)"
    )
    add(
        "[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)]"
        "(LICENSE)"
    )
    add("")
    add(f"Personal site and CV of **{cv['name']}** — {cv['title']}.")
    add("")
    add(f"- 📧 {cv['email']}")
    add(f"- 📞 {cv['phone']}")
    add(f"- 📍 {cv['location']}")
    linkedin = next((l for l in cv["links"] if "linkedin.com" in l), None)
    github = next((l for l in cv["links"] if "github.com" in l), None)
    add(
        f"- 🔗 [{linkedin}](https://{linkedin}) · [{github}](https://{github})"
    )
    add("")

    add("## Summary")
    add("")
    for paragraph in summary_paragraphs(cv):
        add(paragraph)
        add("")

    projects = site.get("projects", [])
    if projects:
        add("## Products & projects")
        add("")
        for project in projects:
            add(f"### {project['name']} — {project['tagline']}")
            add("")
            add(project["description"])
            add("")
            links = " · ".join(
                f"[{link['label']}]({link['url']})" for link in project.get("links", [])
            )
            if links:
                add(f"- **Links:** {links}")
            if project.get("tags"):
                add(f"- **Tags:** {', '.join(project['tags'])}")
            add("")

    add("## Experience")
    add("")
    for job in cv["experience"]:
        add(f"### {job['role']} — {job['company']} ({job['dates']})")
        add("")
        for bullet in job["bullets"]:
            add(f"- {bullet}")
        add("")

    add("## Education")
    add("")
    for edu in cv["education"]:
        add(
            f"- **{edu['institution']}** — {edu['degree']} ({edu['dates']})"
        )
    add("")

    if cv.get("publications"):
        add("## Publications")
        add("")
        for pub in cv["publications"]:
            add(
                f"- **{pub['title']}** — {pub['publisher']}, {pub['date']}"
                f" ([DOI: {pub['doi']}](https://doi.org/{pub['doi']}))"
            )
        add("")

    if cv.get("certifications"):
        add("## Certifications")
        add("")
        for cert in cv["certifications"]:
            add(f"- {cert['name']} — {cert['issuer']}")
        add("")

    if cv.get("languages"):
        add("## Languages")
        add("")
        for lang in cv["languages"]:
            add(f"- {lang['name']} — {lang['proficiency']}")
        add("")

    add("---")
    add("")
    add(
        "*This README and [kerecsen.xyz](https://kerecsen.xyz/) are generated"
        " from [`data/cv.json`](data/cv.json) for career facts and"
        " [`data/site.json`](data/site.json) for website content."
        " `data/cv.json` is the canonical portable CV.*"
    )
    add("")
    add("## Governance and transparency")
    add("")
    add(
        "- [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · "
        "[Security](SECURITY.md)"
    )
    add(
        "- [Transparency](TRANSPARENCY.md): how the site is generated, who built what "
        "and what was verified"
    )
    add("")
    add("## License")
    add("")
    add("Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).")
    add("")

    README_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {README_PATH}")


if __name__ == "__main__":
    main()
