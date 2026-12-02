#!/usr/bin/env python3
"""Generate index.html from data/cv.json.

Run: python3 scripts/generate_site.py
"""

import json
from datetime import datetime
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
CV_PATH = ROOT / "data" / "cv.json"
INDEX_PATH = ROOT / "index.html"
SITE_URL = "https://kerecsen.xyz/"
TIMEZONE = ZoneInfo("Europe/Budapest")


def text(value: object) -> str:
    """Escape text for HTML content."""
    return escape(str(value), quote=False)


def attr(value: object) -> str:
    """Escape text for a quoted HTML attribute."""
    return escape(str(value), quote=True)


def render_chips(items: list[str]) -> list[str]:
    return [f'            <div class="chip">{text(item)}</div>' for item in items]


def render_bullets(items: list[str]) -> list[str]:
    return [f"                <li>{text(item)}</li>" for item in items]


def render_experience(jobs: list[dict]) -> list[str]:
    lines = [
        '        <section class="sidebar-card" id="experience">',
        "          <h2>Experience</h2>",
        '          <div class="timeline">',
    ]

    for job in jobs:
        highlights = job.get("highlights") or job["bullets"][:4]
        lines.extend(
            [
                '            <div class="timeline-item">',
                f'              <div class="timeline-title">{text(job["role"])}</div>',
                (
                    '              <div class="timeline-meta">'
                    f'{text(job["company"])} · {text(job["dates"])}'
                    "</div>"
                ),
                '              <ul class="muted">',
                *render_bullets(highlights),
                "              </ul>",
                "            </div>",
            ]
        )

    lines.extend(["          </div>", "        </section>"])
    return lines


def render_education(education: list[dict]) -> list[str]:
    lines = [
        '        <section class="sidebar-card" id="education">',
        "          <h2>Education</h2>",
        '          <div class="timeline">',
    ]

    for item in education:
        lines.extend(
            [
                '            <div class="timeline-item">',
                f'              <div class="timeline-title">{text(item["degree"])}</div>',
                (
                    '              <div class="timeline-meta">'
                    f'{text(item["institution"])} · {text(item["dates"])}'
                    "</div>"
                ),
                "            </div>",
            ]
        )

    lines.extend(["          </div>", "        </section>"])
    return lines


def render_certifications(certifications: list[dict]) -> list[str]:
    if not certifications:
        return []

    lines = [
        '        <section class="sidebar-card" id="certs">',
        "          <h2>Certification</h2>",
        '          <ul class="muted">',
    ]
    for cert in certifications:
        lines.append(
            "            <li><strong>"
            f"{text(cert['name'])}</strong> · {text(cert['issuer'])}</li>"
        )
    lines.extend(["          </ul>", "        </section>"])
    return lines


def render_contact(site: dict) -> list[str]:
    lines = [
        '        <section class="sidebar-card" id="contact">',
        "          <h2>Contact</h2>",
        f'          <p class="muted">\n            {text(site["contact_intro"])}\n          </p>',
        '          <div class="link-row">',
    ]

    for link in site["contact_links"]:
        external = not link["url"].startswith("mailto:")
        target = ' target="_blank" rel="noopener noreferrer"' if external else ""
        lines.extend(
            [
                f'            <a class="link-pill" href="{attr(link["url"])}"{target}>',
                f'              <span class="icon" aria-hidden="true">{text(link["icon"])}</span>',
                f'              <span>{text(link["label"])}</span>',
                "            </a>",
            ]
        )

    lines.extend(["          </div>", "        </section>"])
    return lines


def build_page(cv: dict, updated: datetime) -> str:
    site = cv["website"]
    summary = cv["summary"]
    hero_body = " ".join(summary[1:])
    page_title = f"{cv['name']} – {cv['title']}"
    updated_iso = updated.date().isoformat()
    updated_label = f"{updated.day} {updated.strftime('%B %Y')}"

    lines = [
        "<!DOCTYPE html>",
        '<html lang="en">',
        "<head>",
        '  <meta charset="UTF-8">',
        '  <meta name="viewport" content="width=device-width, initial-scale=1.0">',
        '  <meta name="referrer" content="no-referrer">',
        f'  <meta name="description" content="{attr(site["description"])}">',
        '  <meta name="theme-color" content="#020617">',
        f"  <title>{text(page_title)}</title>",
        f'  <link rel="canonical" href="{SITE_URL}">',
        f'  <meta property="og:title" content="{attr(page_title)}">',
        f'  <meta property="og:description" content="{attr(site["description"])}">',
        f'  <meta property="og:url" content="{SITE_URL}">',
        '  <meta property="og:type" content="website">',
        '  <link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '  <link rel="stylesheet" href="/assets/styles.css">',
        "</head>",
        "<body>",
        '  <a class="skip-link" href="#main-content">Skip to content</a>',
        '  <div class="wrapper">',
        "    <header>",
        '      <a class="brand" href="/">',
        '        <div class="avatar">',
        '          <div class="avatar-inner" aria-hidden="true">K</div>',
        "        </div>",
        "        <div>",
        f'          <div class="brand-title">{text(cv["name"])}</div>',
        (
            '          <div class="brand-sub">'
            f'{text(cv["title"])} · {text(cv["location"])}'
            "</div>"
        ),
        "        </div>",
        "      </a>",
        '      <nav aria-label="Primary navigation">',
        '        <a href="#about">About</a>',
        '        <a href="#experience">Experience</a>',
        '        <a href="#skills">Skills</a>',
        '        <a href="#education">Education</a>',
        '        <a href="#contact">Contact</a>',
        "      </nav>",
        "    </header>",
        "",
        '    <main id="main-content">',
        '      <div class="content-main">',
        '        <section class="hero" id="about">',
        '          <div class="pill">',
        '            <span class="pill-dot" aria-hidden="true"></span>',
        f"            {text(site['availability'])}",
        "          </div>",
        f"          <h1>{text(cv['title'])}</h1>",
        f'          <p class="hero-subtitle">\n            {text(summary[0])}\n          </p>',
        '          <div class="hero-meta">',
        f"            <span>{text(site['experience_label'])}</span>",
        f"            <span>{text(cv['location'])}</span>",
        "          </div>",
        f'          <p class="hero-body">\n            {text(hero_body)}\n          </p>',
        "        </section>",
        "",
        '        <section class="stack" id="skills">',
        '          <div class="section-title">Core skills &amp; tools</div>',
        '          <div class="chips">',
        *render_chips(site["skill_chips"]),
        "          </div>",
        "        </section>",
        "",
        '        <section class="stack" id="languages">',
        '          <div class="section-title">Languages</div>',
        '          <div class="chips">',
    ]

    for language in cv["languages"]:
        lines.append(
            '            <div class="chip">'
            f'{text(language["name"])} · {text(language["proficiency"])}'
            "</div>"
        )

    lines.extend(
        [
            "          </div>",
            "        </section>",
            "",
            '        <section class="sidebar-card" id="projects">',
            "          <h2>Selected work &amp; research</h2>",
            '          <ul class="muted">',
        ]
    )

    for project in site["selected_work"]:
        lines.append(
            "            <li><strong>"
            f"{text(project['title'])}:</strong> {text(project['description'])}</li>"
        )

    for publication in cv.get("publications", []):
        doi_url = f"https://doi.org/{publication['doi']}"
        lines.append(
            "            <li><strong>Publication:</strong> "
            f'<a href="{attr(doi_url)}" target="_blank" rel="noopener noreferrer">'
            f"“{text(publication['title'])}”</a> "
            f"({text(publication['publisher'])}, {text(publication['date'])}).</li>"
        )

    lines.extend(
        [
            "          </ul>",
            "        </section>",
            "",
            '        <section class="sidebar-card" id="ai-work">',
            "          <h2>AI-assisted engineering</h2>",
            '          <ul class="muted">',
            *render_bullets(site["ai_engineering"]),
            "          </ul>",
            "        </section>",
            "",
            *render_contact(site),
            "",
            '        <section class="sidebar-card" id="privacy">',
            "          <h2>Privacy &amp; Security</h2>",
            f'          <p class="muted">\n            {text(site["privacy"])}\n          </p>',
            "        </section>",
            "      </div>",
            "",
            '      <div class="content-secondary">',
            *render_experience(cv["experience"]),
            "",
            *render_education(cv["education"]),
            "",
            *render_certifications(cv.get("certifications", [])),
            "      </div>",
            "    </main>",
            "",
            "    <footer>",
            (
                f'      <p class="copyright">© {updated.year} {text(cv["name"])} · kerecsen.xyz'
                " · Crafted with care</p>"
            ),
            (
                '      <p class="updated-tag">Last updated '
                f'<time datetime="{updated_iso}">{updated_label}</time></p>'
            ),
            "    </footer>",
            "  </div>",
            "  <script>",
            '    document.querySelector(".copyright").textContent =',
            '      "© " + new Date().getFullYear() + " " +',
            f"      {json.dumps(cv['name'] + ' · kerecsen.xyz · Crafted with care')};",
            "  </script>",
            "</body>",
            "</html>",
            "",
        ]
    )

    return "\n".join(lines)


def main() -> None:
    cv = json.loads(CV_PATH.read_text(encoding="utf-8"))
    updated = datetime.now(TIMEZONE)
    INDEX_PATH.write_text(build_page(cv, updated), encoding="utf-8")
    print(f"Wrote {INDEX_PATH}")


if __name__ == "__main__":
    main()
