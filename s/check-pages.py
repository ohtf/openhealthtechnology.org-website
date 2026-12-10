# SPDX-FileCopyrightText: 2026 Open Health Technology Foundation contributors
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Rendered-page and accessibility checks, run by s/check-pages."""

import functools
import http.server
import sys
import threading
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

PAGES = {
    "home": "/",
    "project": "/projects/clincalc/",
    "advisers": "/about/advisers/",
    "transparency": "/transparency/",
}
WIDTHS = {"phone": (390, 844), "tablet": (768, 1024), "desktop": (1440, 900)}
SCHEMES = ("light", "dark")
BLOCKING = {"serious", "critical"}
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]
OUT = Path(".playwright-mcp")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main(site: str) -> int:
    handler = functools.partial(Quiet, directory=site)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    OUT.mkdir(exist_ok=True)
    failures = []
    axe = Axe()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for scheme in SCHEMES:
            for size_name, (w, h) in WIDTHS.items():
                ctx = browser.new_context(
                    viewport={"width": w, "height": h}, color_scheme=scheme
                )
                for page_name, path in PAGES.items():
                    label = f"{page_name} {size_name} {scheme}"
                    page = ctx.new_page()
                    errors = []
                    page.on(
                        "console",
                        lambda m, e=errors: m.type == "error" and e.append(m.text),
                    )
                    page.on("pageerror", lambda x, e=errors: e.append(str(x)))
                    page.goto(base + path, wait_until="networkidle")
                    page.screenshot(
                        path=str(OUT / f"{page_name}-{size_name}-{scheme}.png"),
                        full_page=True,
                    )
                    over = page.evaluate(
                        "document.documentElement.scrollWidth"
                        " - document.documentElement.clientWidth"
                    )
                    if over > 0:
                        failures.append(f"{label}: horizontal overflow of {over}px")
                    failures += [f"{label}: console error: {e}" for e in errors]
                    result = axe.run(page, options={"runOnly": TAGS})
                    for v in result.response["violations"]:
                        if v["impact"] in BLOCKING:
                            targets = "; ".join(
                                str(n["target"]) for n in v["nodes"][:3]
                            )
                            failures.append(
                                f"{label}: axe {v['impact']} {v['id']}: "
                                f"{v['help']} ({targets})"
                            )
                    page.close()
                ctx.close()
        browser.close()
    server.shutdown()

    if failures:
        print("\n".join(sorted(set(failures))), file=sys.stderr)
        print(f"{len(set(failures))} problem(s)", file=sys.stderr)
        return 1
    print(f"checked {len(PAGES)} pages x {len(WIDTHS)} widths x {len(SCHEMES)} schemes: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
