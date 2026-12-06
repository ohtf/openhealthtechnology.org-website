// SPDX-FileCopyrightText: 2026 Open Health Technology Foundation contributors
// SPDX-License-Identifier: CC-BY-SA-4.0
//
// Click-to-load YouTube embeds. A video is published as a self-hosted
// thumbnail linking to YouTube (see docs/projects/digital-pews.md), so a page
// makes no request to YouTube until the reader chooses to play. On click, the
// link is replaced by YouTube's privacy-enhanced (youtube-nocookie.com) player.
// Without JavaScript, or on a modified click, the link opens YouTube.

document$.subscribe(() => {
  for (const link of document.querySelectorAll("a.ohtf-video[data-youtube-id]")) {
    link.addEventListener("click", (event) => {
      if (event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) {
        return;
      }
      event.preventDefault();
      const player = document.createElement("iframe");
      player.className = "ohtf-video-player";
      player.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(link.dataset.youtubeId)}?autoplay=1`;
      player.title = link.dataset.title;
      player.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      player.allowFullscreen = true;
      player.referrerPolicy = "strict-origin-when-cross-origin";
      link.replaceWith(player);
      player.focus();
    });
  }
});
