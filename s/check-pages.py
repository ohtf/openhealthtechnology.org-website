# SPDX-FileCopyrightText: 2026 Open Health Technology Foundation contributors
# SPDX-License-Identifier: CC-BY-SA-4.0
"""Rendered-page and accessibility checks, run by s/check-pages.

The default run saves representative screenshots. --audit checks all public
pages at two narrow widths and records measurements in .playwright-mcp/.
"""

import argparse
import functools
import http.server
import json
import sys
import threading
from collections import defaultdict
from contextlib import contextmanager
from pathlib import Path
from urllib.parse import urlsplit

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
AUDIT_WIDTHS = {"narrow": (320, 568), "phone": WIDTHS["phone"]}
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
        server.server_close()


def horizontal_overflow(page: Page) -> int:
    """A stable scrollbar gutter can make clientWidth wider than the page."""
    return page.evaluate("""() => {
        const root = document.documentElement;
        const available = Math.min(root.clientWidth, root.getBoundingClientRect().width);
        return Math.max(0, root.scrollWidth - Math.round(available));
    }""")


def measure_load(page: Page) -> dict:
    """Measure the initial view before requesting off-screen lazy images."""
    metrics = page.evaluate("""async () => {
        await document.fonts.ready;
        const observer = new PerformanceObserver(() => {});
        observer.observe({type: "layout-shift", buffered: true});
        const shifts = observer.takeRecords().filter(e => !e.hadRecentInput).map(e => ({
            time: e.startTime, score: e.value,
            elements: e.sources.map(s => s.node?.className || s.node?.nodeName)
        }));
        observer.disconnect();
        const images = [...document.images];
        const loaded = images.filter(i => i.complete && i.naturalWidth);
        return {
            shifts,
            images: images.length,
            loaded: loaded.length,
            lazy: images.filter(i => i.loading === "lazy").length,
            imageBytes: performance.getEntriesByType("resource")
                .filter(e => e.initiatorType === "img")
                .reduce((bytes, e) => bytes + e.encodedBodySize, 0),
        };
    }""")
    metrics["initialOverflow"] = horizontal_overflow(page)
    metrics["unnamedLinks"] = page.get_by_role("link", name="", exact=True).count()
    return metrics


def load_images(page: Page) -> list[str]:
    """Decode even off-screen images so full-page screenshots show actual content."""
    return page.evaluate("""async () => {
        const failed = [];
        await Promise.all([...document.images].map(async image => {
            image.loading = "eager";
            try { await image.decode(); }
            catch { failed.push(image.src); }
        }));
        return failed;
    }""")


def check_page(page: Page, url: str, screenshot: Path | None, axe: Axe, metrics: dict) -> list[str]:
    """Load url in page and return the problems found."""
    errors: list[str] = []
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    response = page.goto(url, wait_until="networkidle")
    if not response.ok:
        return [f"HTTP {response.status}"]
    if screenshot is None:
        metrics.update(measure_load(page))
    failed = load_images(page)
    if screenshot:
        page.screenshot(path=str(screenshot), full_page=True)

    problems = [f"console error: {error}" for error in errors]
    problems.extend(f"image failed to decode: {src}" for src in failed)
    if metrics.get("unnamedLinks"):
        problems.append(f"{metrics['unnamedLinks']} links without accessible names")
    overflow = horizontal_overflow(page)
    metrics["overflow"] = overflow
    worst = max(overflow, metrics.get("initialOverflow", 0))
    if worst > 0:
        problems.append(f"horizontal overflow of {worst}px")
    table_overflow = page.locator(".md-typeset__scrollwrap").evaluate_all(
        "wraps => Math.max(0, ...wraps.map(w => w.scrollWidth - w.clientWidth))"
    )
    metrics["tableOverflow"] = table_overflow
    if table_overflow:
        problems.append(f"table requires {table_overflow}px of horizontal scrolling")
    violations = axe.run(page, options={"runOnly": AXE_TAGS}).response["violations"]
    metrics["axe"] = [v["id"] for v in violations]
    for violation in violations:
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
    parser.add_argument("--audit", action="store_true",
                        help="measure all public pages at 320 and 390 px instead of taking screenshots")
    parser.add_argument("pages", nargs="*", metavar="PAGE",
                        help=f"pages to check: {', '.join(PAGES)} (default: all)")
    args = parser.parse_intermixed_args()
    unknown = [name for name in args.pages if name not in PAGES]
    if unknown:
        parser.error(f"unknown page {', '.join(unknown)}; choose from {', '.join(PAGES)}")
    pages = {name: PAGES[name] for name in args.pages or PAGES}
    if args.audit and not args.pages:
        inventory = json.loads((Path(args.site) / "content.json").read_text())
        paths = [urlsplit(entry["url"]).path for entry in inventory["pages"]]
        pages = {path: path for path in paths}
    widths = AUDIT_WIDTHS if args.audit else WIDTHS
    views = len(widths) * len(SCHEMES)
    results = []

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
            for width_name, (width, height) in widths.items():
                context = browser.new_context(
                    viewport={"width": width, "height": height}, color_scheme=scheme
                )
                for page_name, path in pages.items():
                    page = context.new_page()
                    screenshot = None if args.audit else SCREENSHOTS / f"{page_name}-{width_name}-{scheme}.png"
                    metrics = {"path": path, "width": width, "scheme": scheme}
                    problems = check_page(page, base + path, screenshot, axe, metrics)
                    results.append(dict(metrics, problems=problems))
                    for problem in problems:
                        found[(page_name, problem)].append(f"{width_name} {scheme}")
                    if (page_name, width_name, scheme) == ("home", "desktop", "light"):
                        check_search(page)
                    page.close()
                context.close()
        if args.audit:
            report = SCREENSHOTS / "audit.json"
            report.write_text(json.dumps({"chromium": browser.version, "views": results}, indent=2) + "\n")
            print(f"Measurements: {report}")
        browser.close()

    noun = "page" if len(pages) == 1 else "pages"
    summary = f"{len(pages)} {noun} x {len(widths)} widths x {len(SCHEMES)} schemes"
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
