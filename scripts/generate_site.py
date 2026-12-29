#!/usr/bin/env python3
"""Generate index.html from data/cv.json and data/site.json using the Blueprint design.

Run: python3 scripts/generate_site.py
"""

import hashlib
import json
import re
from datetime import datetime
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
CV_PATH = ROOT / "data" / "cv.json"
SITE_DATA_PATH = ROOT / "data" / "site.json"
VERSION_PATH = ROOT / "VERSION"
INDEX_PATH = ROOT / "index.html"
STYLES_PATH = ROOT / "assets" / "styles.css"
FAVICON_PATH = ROOT / "favicon.svg"
SITE_URL = "https://kerecsen.xyz/"
SOURCE_URL = "https://github.com/kerecsenszabo/kerecsen.xyz"
TIMEZONE = ZoneInfo("Europe/Budapest")


def asset_version(path: Path) -> str:
    """Short content hash so browsers and CDNs fetch fresh assets after a deploy."""
    return hashlib.sha256(path.read_bytes()).hexdigest()[:10]


def read_version() -> str:
    """Read the release version used in the footer and release tag checks."""
    version = VERSION_PATH.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError(f"VERSION must be a semantic version without a leading 'v': {version!r}")
    return version


def summary_paragraphs(cv: dict) -> list[str]:
    """Split the portable summary string into paragraphs for rendering."""
    return [part.strip() for part in re.split(r"\n\s*\n", cv["summary"]) if part.strip()]


def experience_highlights(site: dict, job: dict) -> list[str]:
    """Use website-only excerpts when present; otherwise fall back to the first bullets."""
    for entry in site.get("experience_highlights", []):
        if entry["company"] == job["company"] and entry["role"] == job["role"]:
            return entry["highlights"]
    return job["bullets"][:4]

# Short editorial labels used by the Blueprint layout.
FOCUS_LINE = "Production ML · RAG · Agents"
PLATFORM_LINE = "Azure · Databricks · Kubernetes"
TICKER_ITEMS = (
    "Production ML",
    "RAG & agents",
    "Azure data & AI",
    "MLOps",
    "Cloud cost governance",
    "Python · PySpark · SQL",
)

ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "up-right": '<path d="M7 17 17 7M8 7h9v9"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
    "github": (
        '<path fill="currentColor" stroke="none" d="M12 .5C5.65.5.5 5.65.5 12a11.5 11.5 0 0 0 '
        '7.86 10.92c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.53-1.33-1.28-1.69-1.28-1.69'
        '-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55'
        '-2.55-.29-5.23-1.28-5.23-5.7 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.18 1.18'
        'a11 11 0 0 1 5.8 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.12 3.05.74.81 1.18 1.84 1.18 3.1 '
        '0 4.43-2.69 5.4-5.25 5.69.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 23.5 12'
        'C23.5 5.65 18.35.5 12 .5Z"/>'
    ),
    "linkedin": (
        '<path fill="currentColor" stroke="none" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9h4v12H3V9Zm7 0h3.8v1.7h.05'
        'c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.5c0-1.31-.03-3-1.83-3-1.83 0-2.11 '
        '1.43-2.11 2.9V21h-4V9Z"/>'
    ),
    "strava": '<path d="M13.5 2.5 4.5 15h5.8L9 22l9.5-13h-6l1-6.5Z"/>',
    "moon": '<path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5 8.5 8.5 0 1 0 20.5 14.2Z"/>',
    "sun": (
        '<circle cx="12" cy="12" r="4"/>'
        '<path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41'
        'M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>'
    ),
}


def text(value: object) -> str:
    """Escape text for HTML content."""
    return escape(str(value), quote=False)


def attr(value: object) -> str:
    """Escape text for a quoted HTML attribute."""
    return escape(str(value), quote=True)


def link_attrs(url: str) -> str:
    href = f'href="{attr(url)}"'
    if url.startswith(("mailto:", "tel:")):
        return href
    return f'{href} target="_blank" rel="noopener noreferrer"'


def icon(name: str, cls: str = "icon") -> str:
    return (
        f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


def contact_arrow(label: str) -> str:
    return "arrow" if label.lower() == "email" else "up-right"


def render_bullets(items: list[str], indent: str = "              ") -> list[str]:
    return [f"{indent}<li>{text(item)}</li>" for item in items]


def render_projects(projects: list[dict]) -> list[str]:
    lines: list[str] = []
    for i, project in enumerate(projects, start=1):
        lines.extend(
            [
                '          <article class="project-card">',
                '            <div class="project-top">',
                f'              <span class="project-label">{text(project.get("status", "Project"))}</span>',
                f'              <span class="project-num">{i:02d}</span>',
                "            </div>",
                f'            <h3>{text(project["name"])}</h3>',
                f'            <p class="project-tagline">{text(project["tagline"])}</p>',
                f'            <p class="project-desc">{text(project["description"])}</p>',
            ]
        )
        if project.get("tags"):
            lines.append('            <ul class="project-tags" aria-label="Technologies">')
            for tag in project["tags"]:
                lines.append(f"              <li>{text(tag)}</li>")
            lines.append("            </ul>")
        lines.append('            <div class="project-links">')
        for link in project.get("links", []):
            lines.append(
                f'              <a {link_attrs(link["url"])}>{text(link["label"])}{icon("up-right")}</a>'
            )
        lines.extend(
            [
                "            </div>",
                "          </article>",
            ]
        )
    return lines


def render_publications(publications: list[dict]) -> list[str]:
    lines: list[str] = []
    for publication in publications:
        doi_url = f"https://doi.org/{publication['doi']}"
        lines.extend(
            [
                '          <div class="pub">',
                '            <span class="pub-label">Publication</span>',
                f'            <a {link_attrs(doi_url)}>“{text(publication["title"])}”</a>',
                (
                    '            <span class="pub-meta">'
                    f'{text(publication["publisher"])} · {text(publication["date"])}'
                    "</span>"
                ),
                "          </div>",
            ]
        )
    return lines


def build_page(cv: dict, site: dict, version: str, updated: datetime) -> str:
    summary = summary_paragraphs(cv)
    page_title = f"{cv['name']} – {cv['title']}"
    updated_iso = updated.date().isoformat()
    updated_label = f"{updated.day} {updated.strftime('%B %Y')}"
    city = cv["location"].split(",")[0].strip()

    experience_label = site["experience_label"]
    years_match = re.match(r"^(\d+\+)\s*(.*)$", experience_label)
    years = years_match.group(1) if years_match else "8+"
    years_rest = years_match.group(2) if years_match else experience_label
    css_version = asset_version(STYLES_PATH)
    favicon_version = asset_version(FAVICON_PATH)

    lines = [
        "<!DOCTYPE html>",
        '<html lang="en">',
        "<head>",
        '  <meta charset="UTF-8">',
        '  <meta name="viewport" content="width=device-width, initial-scale=1.0">',
        '  <meta name="referrer" content="no-referrer">',
        f'  <meta name="description" content="{attr(site["description"])}">',
        '  <meta name="color-scheme" content="light dark">',
        '  <meta name="theme-color" content="#f4f6fa">',
        f"  <title>{text(page_title)}</title>",
        f'  <link rel="canonical" href="{SITE_URL}">',
        f'  <meta property="og:title" content="{attr(page_title)}">',
        f'  <meta property="og:description" content="{attr(site["description"])}">',
        f'  <meta property="og:url" content="{SITE_URL}">',
        '  <meta property="og:type" content="website">',
        f'  <link rel="icon" href="/favicon.svg?v={favicon_version}" type="image/svg+xml">',
        "  <script>",
        "    (function () {",
        '      var root = document.documentElement;',
        '      var theme = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";',
        "      try {",
        '        var saved = localStorage.getItem("theme");',
        '        if (saved === "light" || saved === "dark") theme = saved;',
        "      } catch (e) {}",
        '      root.setAttribute("data-theme", theme);',
        '      var meta = document.querySelector(\'meta[name="theme-color"]\');',
        '      if (meta) meta.setAttribute("content", theme === "dark" ? "#1c1d20" : "#f4f6fa");',
        "    })();",
        "  </script>",
        f'  <link rel="stylesheet" href="/assets/styles.css?v={css_version}">',
        "</head>",
        "<body>",
        '  <a class="skip-link" href="#main">Skip to content</a>',
        '  <div class="utility">',
        '    <div class="wrap utility-inner">',
        "      <span>Production ML · RAG · Azure</span>",
        '      <div class="utility-tools">',
        f'        <a href="#contact">Open to conversations {icon("arrow")}</a>',
        '        <button class="theme-toggle" id="theme-toggle" type="button" aria-label="Switch to dark mode" title="Switch to dark mode">',
        '          <span class="theme-toggle-label">Dark</span>',
        f'          {icon("moon", "icon icon-moon")}',
        f'          {icon("sun", "icon icon-sun")}',
        "        </button>",
        "      </div>",
        "    </div>",
        "  </div>",
        '  <header class="site-head" id="top">',
        '    <div class="wrap head-inner">',
        '      <a class="brand" href="#top" aria-label="Kerecsen Szabó — back to top">',
        '        <span class="brand-mark" aria-hidden="true">KS</span>',
        (
            '        <span class="brand-copy"><strong>'
            f'{text(cv["name"])}</strong><span>{text(cv["title"])} · {text(city)}</span></span>'
        ),
        "      </a>",
        '      <nav aria-label="Primary">',
        '        <a href="#projects"><span>01</span>Projects</a>',
        '        <a href="#work"><span>02</span>Work</a>',
        '        <a href="#experience"><span>03</span>Experience</a>',
        '        <a href="#skills"><span>04</span>Skills</a>',
        '        <a href="#contact"><span>07</span>Contact</a>',
        "      </nav>",
        "    </div>",
        "  </header>",
        "",
        '  <main id="main">',
        '    <div class="wrap">',
        '      <section class="hero" aria-labelledby="hero-title">',
        '        <div class="hero-copy">',
        '          <p class="tag">',
        f'            <span>{text(cv["title"])}</span><span>{text(cv["location"])}</span><span>{text(years)} yrs</span>',
        "          </p>",
        '          <h1 id="hero-title">Production AI,<br><span>engineered<br>end to end.</span></h1>',
        f'          <p class="lead">{text(summary[0])}</p>',
        '          <div class="hero-actions">',
        f'            <a class="btn btn-primary" href="mailto:{attr(cv["email"])}">Start a conversation {icon("arrow")}</a>',
        '            <a class="btn btn-ghost" href="#projects">Explore products &amp; work</a>',
        "          </div>",
        "        </div>",
        '        <aside class="spec" aria-label="At a glance">',
        '          <div class="spec-top"><span>Spec / 001</span><span class="spec-cross" aria-hidden="true">+</span></div>',
        (
            '          <div class="spec-big"><strong>'
            f'{text(years)}</strong><span>{text(years_rest)}</span></div>'
        ),
        '          <dl class="spec-list">',
        f'            <div><dt>Focus</dt><dd>{text(FOCUS_LINE)}</dd></div>',
        f'            <div><dt>Platform</dt><dd>{text(PLATFORM_LINE)}</dd></div>',
        (
            '            <div><dt>Status</dt><dd><span class="spec-dot" aria-hidden="true"></span>'
            f'{text(site["availability"])}</dd></div>'
        ),
        "          </dl>",
        "        </aside>",
        "      </section>",
        "    </div>",
        "",
        '    <div class="ticker" aria-hidden="true">',
        '      <div class="wrap ticker-inner">',
        "        " + "".join(f"<span>{text(item)}</span>" for item in TICKER_ITEMS),
        "      </div>",
        "    </div>",
        "",
        '    <div class="wrap">',
        '      <section class="block" id="projects" aria-labelledby="projects-title">',
        '        <header class="block-head">',
        '          <span class="index">01</span>',
        '          <h2 id="projects-title">Products &amp; projects</h2>',
        '          <span class="head-rule" aria-hidden="true"></span>',
        "        </header>",
        '        <div class="project-grid">',
        *render_projects(site.get("projects", [])),
        "        </div>",
        "      </section>",
        "",
        '      <section class="block" id="work" aria-labelledby="work-title">',
        '        <header class="block-head">',
        '          <span class="index">02</span>',
        '          <h2 id="work-title">Selected work</h2>',
        '          <span class="head-rule" aria-hidden="true"></span>',
        "        </header>",
        '        <div class="work-grid">',
    ]

    for i, project in enumerate(site["selected_work"], start=1):
        lines.extend(
            [
                '          <article class="work-card">',
                f'            <span class="work-num">{i:02d}</span>',
                f'            <h3>{text(project["title"])}</h3>',
                f'            <p>{text(project["description"])}</p>',
                "          </article>",
            ]
        )

    lines.extend(render_publications(cv.get("publications", [])))
    lines.extend(
        [
            "        </div>",
            "      </section>",
            "",
            '      <section class="block" id="experience" aria-labelledby="experience-title">',
            '        <header class="block-head">',
            '          <span class="index">03</span>',
            '          <h2 id="experience-title">Experience</h2>',
            '          <span class="head-rule" aria-hidden="true"></span>',
            "        </header>",
            '        <div class="jobs">',
        ]
    )

    for job in cv["experience"]:
        highlights = experience_highlights(site, job)
        lines.extend(
            [
                '          <article class="job">',
                '            <div class="job-aside">',
                f'              <span class="dates">{text(job["dates"])}</span>',
                f'              <h3>{text(job["role"])}</h3>',
                f'              <p class="company">{text(job["company"])}</p>',
                "            </div>",
                '            <ul class="bullets">',
                *render_bullets(highlights),
                "            </ul>",
                "          </article>",
            ]
        )

    lines.extend(
        [
            "        </div>",
            "      </section>",
            "",
            '      <section class="block" id="skills" aria-labelledby="skills-title">',
            '        <header class="block-head">',
            '          <span class="index">04</span>',
            '          <h2 id="skills-title">Capabilities</h2>',
            '          <span class="head-rule" aria-hidden="true"></span>',
            "        </header>",
            '        <ul class="skill-grid">',
        ]
    )
    for i, chip in enumerate(site["skill_chips"], start=1):
        lines.append(
            f'          <li><span class="skill-num">{i:02d}</span><span class="skill-name">{text(chip)}</span></li>'
        )
    lines.extend(
        [
            "        </ul>",
            '        <div class="lang-row">',
            '          <span class="lang-label">Languages</span>',
        ]
    )
    for language in cv["languages"]:
        lines.append(
            f'          <span class="lang">{text(language["name"])} · {text(language["proficiency"])}</span>'
        )
    lines.extend(
        [
            "        </div>",
            "      </section>",
            "",
            '      <div class="two-col">',
            '        <section class="block block-sub" id="ai-work" aria-labelledby="ai-work-title">',
            '          <header class="block-head">',
            '            <span class="index">05</span>',
            '            <h2 id="ai-work-title">AI-assisted engineering</h2>',
            '            <span class="head-rule" aria-hidden="true"></span>',
            "          </header>",
            '          <ol class="notes">',
        ]
    )
    for i, note in enumerate(site["ai_engineering"], start=1):
        lines.append(
            f'            <li><span class="note-num">{i:02d}</span><p>{text(note)}</p></li>'
        )
    lines.extend(
        [
            "          </ol>",
            "        </section>",
            "",
            '        <section class="block block-sub" id="credentials" aria-labelledby="credentials-title">',
            '          <header class="block-head">',
            '            <span class="index">06</span>',
            '            <h2 id="credentials-title">Education &amp; credentials</h2>',
            '            <span class="head-rule" aria-hidden="true"></span>',
            "          </header>",
            '          <div class="cred">',
        ]
    )
    for item in cv["education"]:
        lines.extend(
            [
                '            <div class="cred-item">',
                f'              <strong>{text(item["degree"])}</strong>',
                f'              <span>{text(item["institution"])} · {text(item["dates"])}</span>',
                "            </div>",
            ]
        )
    for cert in cv.get("certifications", []):
        lines.extend(
            [
                '            <div class="cred-item">',
                f'              <strong>{text(cert["name"])}</strong>',
                f'              <span>{text(cert["issuer"])}</span>',
                "            </div>",
            ]
        )
    lines.extend(
        [
            "          </div>",
            "        </section>",
            "      </div>",
            "",
            '      <section class="contact" id="contact" aria-labelledby="contact-title">',
            '        <div class="contact-copy">',
            '          <span class="contact-kicker">07 / Contact</span>',
            '          <h2 id="contact-title">Have a system to build?</h2>',
            f'          <p>{text(site["contact_intro"])}</p>',
            "        </div>",
            '        <div class="contact-links">',
        ]
    )
    for link in site["contact_links"]:
        lines.append(
            f'          <a {link_attrs(link["url"])}><span>{text(link["label"])}</span>{icon(contact_arrow(link["label"]))}</a>'
        )
    lines.extend(
        [
            "        </div>",
            "      </section>",
            "    </div>",
            "  </main>",
            "",
            '  <footer class="site-foot">',
            '    <div class="wrap foot-inner">',
            f'      <span id="copyright">© {updated.year} {text(cv["name"])} · kerecsen.xyz</span>',
            f'      <p>{text(site["privacy"])}</p>',
            '      <div class="foot-meta">',
            f'        <span>Updated <time datetime="{updated_iso}">{updated_label}</time></span>',
            '        <span class="foot-links">',
            f'          <span class="foot-version">v{text(version)}</span>',
            '          <span aria-hidden="true">·</span>',
            f'          <a href="{SOURCE_URL}" target="_blank" rel="noopener noreferrer">Source on GitHub</a>',
            "        </span>",
            "      </div>",
            "    </div>",
            "  </footer>",
            "  <script>",
            "    (function () {",
            "      var root = document.documentElement;",
            '      var toggle = document.getElementById("theme-toggle");',
            '      var label = toggle.querySelector(".theme-toggle-label");',
            '      var meta = document.querySelector(\'meta[name="theme-color"]\');',
            '      var media = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;',
            '      document.getElementById("copyright").textContent =',
            '        "© " + new Date().getFullYear() + " " +',
            f"        {json.dumps(cv['name'] + ' · kerecsen.xyz')};",
            "      function sync() {",
            '        var dark = root.getAttribute("data-theme") === "dark";',
            '        label.textContent = dark ? "Light" : "Dark";',
            '        var title = dark ? "Switch to light mode" : "Switch to dark mode";',
            '        toggle.setAttribute("aria-label", title);',
            '        toggle.setAttribute("title", title);',
            '        if (meta) meta.setAttribute("content", dark ? "#1c1d20" : "#f4f6fa");',
            "      }",
            '      toggle.addEventListener("click", function () {',
            '        var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";',
            '        root.setAttribute("data-theme", next);',
            '        try { localStorage.setItem("theme", next); } catch (e) {}',
            "        sync();",
            "      });",
            "      if (media) {",
            "        var onChange = function (event) {",
            "          try {",
            '            if (localStorage.getItem("theme")) return;',
            "          } catch (e) {}",
            '          root.setAttribute("data-theme", event.matches ? "dark" : "light");',
            "          sync();",
            "        };",
            '        if (media.addEventListener) media.addEventListener("change", onChange);',
            "        else if (media.addListener) media.addListener(onChange);",
            "      }",
            "      sync();",
            "    })();",
            "  </script>",
            "</body>",
            "</html>",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    cv = json.loads(CV_PATH.read_text(encoding="utf-8"))
    site = json.loads(SITE_DATA_PATH.read_text(encoding="utf-8"))
    version = read_version()
    updated = datetime.now(TIMEZONE)
    INDEX_PATH.write_text(build_page(cv, site, version, updated), encoding="utf-8")
    print(f"Wrote {INDEX_PATH}")


if __name__ == "__main__":
    main()
