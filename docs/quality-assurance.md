# Version 10.0 release checks

- Build: 82 HTML pages, 61 articles (27 guides, 34 lessons).
- Static checks: 3,677 local link/asset references, duplicate HTML IDs, valid RSS and sitemap XML.
- Node syntax check for app.js and tools.js.
- Chromium inlined generated pages: light default, theme toggle, motion pause, hover and mobile navigation, discovery chips and typed topic matching, search, instructions and sample output for all 17 tools, expected budget (900), weekly time (2 hours), quiz (3/3), saved reading empty state and learning progress UI; viewport widths 1440, 768 and 390; no uncaught JS errors.
- Real URL navigation (including intercepted test URLs) was blocked by environment policy. Browser tests inlined CSS, JS and category images. Real storage persistence, clipboard, cross-page navigation, live deployment, analytics, and exhaustive accessibility or performance testing are not verified.
- No new paid APIs or services. Analytics remains off unless manually configured.
- Original 61 articles retained without a new factual review. Back up any separately added content before replacing.
