# Quality assurance — 9.0

## Actually performed
- Python build: 81 HTML pages, 61 article/lesson JSON files (27 guides and 34 lessons).
- Static validator: 3,421 local file link/asset references checked; duplicate ID and same-page fragment checks; RSS and sitemap parsed as XML. No reported errors.
- JavaScript syntax: `node --check assets/app.js` and `node --check assets/tools.js`.
- Chromium rendering with local CSS/JS inlined: desktop 1440px, tablet 768px, mobile 390px; screenshots of homepage, dark hero, learning index, example article, LLM lesson and budget tool. Visual review of desktop and mobile hero.
- Browser interaction checks: initial light mode, theme toggle, motion pause and CSS animation name, hover navigation, mobile menu/category expansion, search and category filters, budget result for a known input, sample submission for all 17 tools, interactive lesson stage highlight. No uncaught page errors on tested routes. See `browser-results.txt`.

## Limitations and release checks for owner
- Localhost and file navigation were blocked by this environment's browser policy. Chromium checks used in-memory rendered HTML with inlined local assets rather than navigated pages. Actual browser navigation, cross-page persistence, clipboard permissions, offline file URL operation and download/print behavior still need confirmation in your browser. Static file structure and local link targets were validated.
- No actual GitHub deployment was performed; workflow must be tested on user's repository. Unknown-route HTTP 404 behavior needs live testing.
- Not an exhaustive accessibility audit; keyboard tab order, screen reader experience, reduced motion preference, colour contrast on every element and browser-specific behavior need additional manual testing. No Lighthouse or Core Web Vitals results are claimed.
- Tool smoke tests are not exhaustive edge-case tests; finance and time calculations should be independently checked. Token demo is an approximation, not a model tokenizer.
- External links were not exhaustively link-checked, provider pricing/free tiers not verified individually, and article-level editorial fact-checking is recommended before public publication. Illustrative article examples are not tested outputs.
- Analytics is deliberately off; real analytics cannot be verified without owner's account setup. No secrets included.
- No old source files were used. The package includes its own workflow and hidden config. Existing legacy URLs may return 404 after replacement; there is no legacy URL migration because no prior repository inventory was available.
