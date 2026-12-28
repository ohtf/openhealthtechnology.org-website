# SPDX-FileCopyrightText: 2026 Open Health Technology Foundation contributors
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Add one search result per public profile after Zensical indexes Markdown.

Read only visible fields in the rendered cards. Front matter can contain
other information and is deliberately not an input to the search index.
"""

import json
from html import escape
from html.parser import HTMLParser
from pathlib import Path

BOARD = "about/advisers/"
FIELDS = {"ohtf-adviser__name", "ohtf-adviser__affiliation",
          "ohtf-adviser__role", "ohtf-adviser__team"}


class Profiles(HTMLParser):
    def __init__(self):
        super().__init__()
        self.profiles = {}
        self.anchor = self.field = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        if tag == "li" and "ohtf-adviser" in classes:
            self.anchor = attrs["id"]
            if not self.anchor or self.anchor in self.profiles:
                raise ValueError(f"Missing or duplicate profile ID: {self.anchor}")
            self.profiles[self.anchor] = {}
        if self.anchor and tag in ("h3", "p"):
            self.field = next((c for c in classes if c in FIELDS), None)

    def handle_data(self, text):
        if self.field:
            fields = self.profiles[self.anchor]
            fields[self.field] = fields.get(self.field, "") + text

    def handle_endtag(self, tag):
        if tag in ("h3", "p"):
            self.field = None
        elif tag == "li":
            self.anchor = None


def main():
    site = Path("site")
    parser = Profiles()
    parser.feed((site / BOARD / "index.html").read_text())
    if not parser.profiles:
        raise ValueError("No public Advisory Board profiles found")

    path = site / "search.json"
    index = json.loads(path.read_text())
    items = index["items"]
    board = next(item for item in items if item["location"] == BOARD)
    results = []
    for anchor, fields in parser.profiles.items():
        name = fields.pop("ohtf-adviser__name").strip()
        text = "".join(f"<p>{escape(value.strip())}</p>" for value in fields.values())
        results.append({**board, "location": BOARD + "#" + anchor, "level": 2,
                        "title": escape(name), "text": text})
    # Zensical groups contiguous section hits with their parent page.
    pos = items.index(board) + 1
    items[pos:pos] = results
    path.write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
