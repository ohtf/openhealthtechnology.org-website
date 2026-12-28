// SPDX-FileCopyrightText: 2026 Open Health Technology Foundation contributors
// SPDX-License-Identifier: CC-BY-SA-4.0
//
// Stack wide comparisons and two-column fact tables on small screens.
// Apply the layout only after we can copy the column headings. Without
// JavaScript the comparison keeps its headings in the original table.

document$.subscribe(() => {
  for (const table of document.querySelectorAll("article table")) {
    const labels = [...table.querySelectorAll("thead th")].map((th) => th.textContent.trim());
    const facts = labels.length === 2 && labels.every((label) => !label);
    if (!facts && labels.length < 3) continue;

    table.closest(".md-typeset__table")?.classList.add("ohtf-stack");
    // The first cell of a fact row already labels the second.
    if (facts) continue;
    for (const row of table.querySelectorAll("tbody tr")) {
      [...row.children].forEach((cell, i) => {
        if (labels[i]) {
          cell.dataset.label = labels[i];
        }
      });
    }
  }
});
