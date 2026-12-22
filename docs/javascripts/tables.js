// SPDX-FileCopyrightText: 2026 Open Health Technology Foundation contributors
// SPDX-License-Identifier: CC-BY-SA-4.0
//
// Tables inside .ohtf-stack become one block per row on phones
// (extra.css). Copy each column heading onto its cells as data-label, so
// the stacked layout can show what each value is. Without JavaScript the
// rows still stack, just without the labels.

document$.subscribe(() => {
  for (const table of document.querySelectorAll(".ohtf-stack table")) {
    const labels = [...table.querySelectorAll("thead th")].map((th) => th.textContent.trim());
    // A project name followed by a single description needs no repeated label.
    if (labels.length === 2) continue;
    for (const row of table.querySelectorAll("tbody tr")) {
      [...row.children].forEach((cell, i) => {
        if (labels[i]) {
          cell.dataset.label = labels[i];
        }
      });
    }
  }
});
