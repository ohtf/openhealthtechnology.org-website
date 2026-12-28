# SPDX-FileCopyrightText: 2026 Open Health Technology Foundation contributors
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Rendered-page and accessibility checks, run by s/check-pages.

Serves the built site on a free local port and, for each page, width and
colour scheme, saves a full-page screenshot and records any horizontal
overflow, console error, or serious or critical axe-core violation.
Identical problems found in several views are reported once.
"""

import argparse
import functools
import http.server
import sys
import threading
from collections import defaultdict
from contextlib import contextmanager
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import Page, sync_playwright

PAGES = {
    "home": "/",
    "project": "/projects/clincalc/",
    "advisers": "/about/advisers/",
    "transparency": "/transparency/",
}
WIDTHS = {"phone": (390, 844), "tablet": (768, 1024), "desktop": (1440, 900)}
SCHEMES = ("light", "dark")
BLOCKING_IMPACTS = {"serious", "critical"}
AXE_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]
SCREENSHOTS = Path(".playwright-mcp")


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextmanager
def serve(directory: str):
    """Serve directory on a free local port, yielding its base URL."""
    handler = functools.partial(QuietHandler, directory=directory)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()


def check_page(page: Page, url: str, screenshot: Path, axe: Axe) -> list[str]:
    """Load url in page and return the problems found."""
    errors: list[str] = []
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(url, wait_until="networkidle")
    page.screenshot(path=str(screenshot), full_page=True)

    problems = [f"console error: {error}" for error in errors]
    overflow = page.evaluate(
        "document.documentElement.scrollWidth - document.documentElement.clientWidth"
    )
    if overflow > 0:
        problems.append(f"horizontal overflow of {overflow}px")
    for violation in axe.run(page, options={"runOnly": AXE_TAGS}).response["violations"]:
        if violation["impact"] in BLOCKING_IMPACTS:
            targets = "; ".join(str(node["target"]) for node in violation["nodes"][:3])
            problems.append(
                f"axe {violation['impact']} {violation['id']}: {violation['help']} ({targets})"
            )
    return problems


def check_search(page: Page) -> None:
    """Exercise the search worker and follow a result, not just the index."""
    page.keyboard.press("Control+k")
    page.get_by_role("combobox", name="Search").fill("Joe McDonald")
    page.locator('a[href*="about/advisers/"][href$="#joe-mcdonald"]').click()
    page.wait_for_url("**/about/advisers/*#joe-mcdonald")
    page.locator(":target .ohtf-adviser__name", has_text="Joe McDonald").wait_for()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("site", help="built site directory")
    parser.add_argument("pages", nargs="*", metavar="PAGE",
                        help=f"pages to check: {', '.join(PAGES)} (default: all)")
    args = parser.parse_args()
    unknown = [name for name in args.pages if name not in PAGES]
    if unknown:
        parser.error(f"unknown page {', '.join(unknown)}; choose from {', '.join(PAGES)}")
    pages = {name: PAGES[name] for name in args.pages or PAGES}
    views = len(WIDTHS) * len(SCHEMES)

    # problem -> views (for example "phone dark") in which it was seen, per page
    found: dict[tuple[str, str], list[str]] = defaultdict(list)
    SCREENSHOTS.mkdir(exist_ok=True)
    axe = Axe()

    with serve(args.site) as base, sync_playwright() as playwright:
        try:
            browser = playwright.chromium.launch()
        except PlaywrightError as error:
            if "Executable doesn't exist" not in str(error):
                raise
            print("Chromium for Playwright is not installed. Run once:\n\n"
                  "  ./.venv/bin/playwright install chromium", file=sys.stderr)
            return 1
        for scheme in SCHEMES:
            for width_name, (width, height) in WIDTHS.items():
                context = browser.new_context(
                    viewport={"width": width, "height": height}, color_scheme=scheme
                )
                for page_name, path in pages.items():
                    page = context.new_page()
                    screenshot = SCREENSHOTS / f"{page_name}-{width_name}-{scheme}.png"
                    for problem in check_page(page, base + path, screenshot, axe):
                        found[(page_name, problem)].append(f"{width_name} {scheme}")
                    if (page_name, width_name, scheme) == ("home", "desktop", "light"):
                        check_search(page)
                    page.close()
                context.close()
        browser.close()

    noun = "page" if len(pages) == 1 else "pages"
    summary = f"{len(pages)} {noun} x {len(WIDTHS)} widths x {len(SCHEMES)} schemes"
    if not found:
        print(f"checked {summary}: OK")
        return 0
    for (page_name, problem), seen_in in sorted(found.items()):
        where = "all views" if len(seen_in) == views else ", ".join(seen_in)
        print(f"{page_name} ({where}): {problem}", file=sys.stderr)
    print(f"checked {summary}: {len(found)} problem(s)", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
