#!/usr/bin/env python3
"""Generate README.md from data/cv.json.

Run: python3 scripts/generate_readme.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CV_PATH = ROOT / "data" / "cv.json"
README_PATH = ROOT / "README.md"


def main() -> None:
    cv = json.loads(CV_PATH.read_text(encoding="utf-8"))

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
    for paragraph in cv["summary"]:
        add(paragraph)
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
        " from [`data/cv.json`](data/cv.json), the single source of truth for"
        " the CV content.*"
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
