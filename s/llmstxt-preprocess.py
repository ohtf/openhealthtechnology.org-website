# SPDX-FileCopyrightText: 2026 Open Health Technology Foundation contributors
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Prepare each page's HTML before Zensical's llmstxt plugin turns it into
Markdown (roadmap R17). Configured as `preprocess` under `llmstxt` in
mkdocs.yml; not a command.

Zensical converts the page's own Markdown content, not the template around
it, so this adds:

- under every page's heading, its canonical HTML address, publisher and
  licence;
- on the home page, the hero and the trust band (from docs/index.md front
  matter), which overrides/home.html renders;
- on the Advisory Board page, the people (from docs/about/advisers.md front
  matter), which overrides/advisers.html renders.
"""

from html import escape
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SITE_URL = re.search(
    r"^site_url:\s*(\S+)", (ROOT / "mkdocs.yml").read_text(), re.M
).group(1)
PUBLISHER = "Open Health Technology Foundation (Open Health Technology CIC)"
DEFAULT_LICENCE = "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)"
LICENCES = {
    # Reproduced from the filing: Crown copyright under the Open Government
    # Licence, with OHTF's own additions under CC BY-SA (see REUSE.toml).
    "transparency/articles-of-association/index.md": (
        "Open Government Licence v3.0 for the filed text "
        "(https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), "
        "and " + DEFAULT_LICENCE + " for the rest"
    ),
}


def front_matter(output):
    """Front matter of the source page that produced `output`."""
    stem = output.removesuffix("index.md").rstrip("/")
    for candidate in (DOCS / f"{stem}.md", DOCS / stem / "index.md"):
        if stem and candidate.is_file() or candidate == DOCS / "index.md":
            text = candidate.read_text()
            if text.startswith("---\n"):
                return yaml.safe_load(text.split("---\n", 2)[1]) or {}
            return {}
    return {}


def link(href, text):
    return f'<a href="{escape(href)}">{escape(text)}</a>'


def home(meta):
    hero, trust = meta.get("hero", {}), meta.get("trust", {})
    parts = [f"<p><strong>{escape(hero.get('title', ''))}.</strong> {escape(hero.get('lead', ''))}</p>"]
    if trust:
        board = (DOCS / "about" / "advisers.md").read_text().split("---\n", 2)[1]
        board = yaml.safe_load(board)
        count = sum(len(board.get(k) or []) for k in ("founders", "chair", "advisers"))
        items = [
            f"<li>{link(trust['board_link'], trust['board'].replace('{count}', str(count)))}</li>"
        ]
        for fact in trust.get("facts", []):
            items.append(
                f"<li><strong>{escape(fact['title'])}.</strong> {escape(fact['text'])} "
                f"{link(fact['link'], fact['link_text'])}</li>"
            )
        parts.append("<h2>Who stands behind OHTF</h2><ul>" + "".join(items) + "</ul>")
    return "".join(parts)


def person(entry):
    bits = [f"<strong>{escape(entry['name'])}</strong>"]
    if entry.get("affiliation"):
        bits.append(escape(entry["affiliation"]))
    if entry.get("ohtf_role"):
        bits.append(escape(entry["ohtf_role"]))
    teams = [team["name"] for team in entry.get("core_teams") or []]
    if teams:
        bits.append("Core team: " + escape(", ".join(teams)))
    return "<li>" + ". ".join(bits) + ".</li>"


def advisers(meta):
    parts = []
    for key, heading in (("founders", "Founders"), ("chair", "Chair"), ("advisers", "Members")):
        if meta.get(key):
            parts.append(f"<h2>{heading}</h2><ul>" + "".join(person(p) for p in meta[key]) + "</ul>")
    return "".join(parts)


def preprocess(html, output):
    page_path = output.removesuffix("index.md")
    canonical = SITE_URL + page_path
    licence = LICENCES.get(output, DEFAULT_LICENCE)
    about = (
        f"<p><em>Web page: {escape(canonical)}. Published by {escape(PUBLISHER)}. "
        f"Licence: {escape(licence)}.</em></p>"
    )
    meta = front_matter(output)
    extra = ""
    if output == "index.md":
        extra = home(meta)
    if output == "about/advisers/index.md":
        html += advisers(meta)

    heading_end = html.find("</h1>")
    if heading_end == -1:
        return about + extra + html
    heading_end += len("</h1>")
    return html[:heading_end] + about + extra + html[heading_end:]
