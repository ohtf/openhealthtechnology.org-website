// SPDX-FileCopyrightText: 2026 Open Health Technology Foundation contributors
// SPDX-License-Identifier: CC-BY-SA-4.0
//
// The home page's project showcase (overrides/home.html) as accessible tabs,
// following the WAI-ARIA tabs pattern: arrow keys, Home and End move between
// tabs. A random tab opens on a visit's first view of the page; the tab the
// reader chooses is remembered for the session, so Back returns to it.
// Nothing changes on its own.
// Without JavaScript the tabs stay hidden and only the first item shows.

document$.subscribe(() => {
  for (const showcase of document.querySelectorAll("[data-ohtf-showcase]")) {
    const tabs = [...showcase.querySelectorAll('[role="tab"]')];
    const panels = tabs.map((tab) => document.getElementById(tab.getAttribute("aria-controls")));
    if (tabs.length < 2 || panels.includes(null)) {
      continue;
    }

    const select = (index, focus) => {
      tabs.forEach((tab, i) => {
        const selected = i === index;
        tab.setAttribute("aria-selected", String(selected));
        tab.tabIndex = selected ? 0 : -1;
        panels[i].toggleAttribute("data-inactive", !selected);
        panels[i].inert = !selected;
      });
      if (focus) {
        tabs[index].focus();
      }
    };

    const remember = (index) => {
      try {
        sessionStorage.setItem("ohtf-showcase", String(index));
      } catch {
        // Storage can be unavailable (private modes); the tab is then random.
      }
    };

    tabs.forEach((tab, i) => {
      tab.addEventListener("click", () => {
        select(i, false);
        remember(i);
      });
      tab.addEventListener("keydown", (event) => {
        const last = tabs.length - 1;
        const next = {
          ArrowRight: i === last ? 0 : i + 1,
          ArrowLeft: i === 0 ? last : i - 1,
          Home: 0,
          End: last,
        }[event.key];
        if (next !== undefined) {
          event.preventDefault();
          select(next, true);
          remember(next);
        }
      });
    });

    let stored = null;
    try {
      stored = sessionStorage.getItem("ohtf-showcase");
    } catch {
      // As above.
    }
    const index = Number.parseInt(stored ?? "", 10);
    select(index >= 0 && index < tabs.length ? index : Math.floor(Math.random() * tabs.length), false);
    showcase.classList.add("is-ready");
  }
});
