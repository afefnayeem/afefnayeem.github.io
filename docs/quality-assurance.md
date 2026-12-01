# Version 12 release checks

Passed: static build (155 pages, 121 articles, 59 guides, 62 lessons), 8,262 local link and asset references, duplicate HTML IDs, RSS and sitemap XML parsing, JavaScript syntax checks. All 46 original Academy lessons rewritten; 16 additional lessons. All original Version 11 article slugs preserved.

Chromium rendered-page checks passed: suggestion selection, form action and method, five simulated URL queries (empty, meals, vacation, unmatched, RAG), result links, eight modules, 62 lessons, knowledge-check reveal, 390px and 768px no horizontal overflow, no uncaught JS errors in these checks. Query parameters were injected in the test harness only.

Not verified: actual browser navigation (administrator policy blocked navigation to the test origin), live GitHub deployment, cross-page persistence, clipboard, comprehensive accessibility, full factual audit. The 17 tools and ten Lab experiments are inherited unchanged, not comprehensively retested in this release.

Run `python3 scripts/build.py` and `python3 scripts/test.py`. Optional browser tests: `scripts/browser-v12-test.py` (requires navigation allowed) and `scripts/render-v12-test.py` (inlined rendering).
