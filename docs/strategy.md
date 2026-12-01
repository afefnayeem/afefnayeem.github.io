# Research and design rationale — 9.0

Research date: 2026-11-30. This was a focused review of public web pages and official documentation, not a full usability study or an audited survey of every competitor. No competitor design was copied.

| Reference | Observed principle | howshift decision |
|---|---|---|
| [Apple](https://www.apple.com/) | Clear benefit-led messages and distinct product areas | Concise homepage statement and prominent start buttons |
| [Linear](https://linear.app/) | Product-focused messaging and concrete examples | Outcome-driven copy and practical workflow examples |
| [Stripe](https://stripe.com/) | Broad capabilities organized into clear groups | Everyday categories and separate tool discovery |
| [Elements of AI](https://www.elementsofai.com/) | Accessible introductory and building pathways | Sequential AI lessons and separate build destination |
| [Google AI learning](https://ai.google/learn-ai-skills/) | AI skills for varied audiences and needs | Begin with familiar tasks, then build skills |
| [Microsoft Learn AI basics](https://learn.microsoft.com/en-us/training/modules/explore-ai-basics/) | Beginner explanations of AI, ML and deep learning | Plain English, examples, exercises and cautions |
| [MDN motion accessibility](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/prefers-reduced-motion) | Honor reduced motion preferences | CSS media query and persistent pause control |
| [GitHub Pages workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) | Static build and artifact deployment | Python generator + GitHub Actions |
| [Google article structured data](https://developers.google.com/search/docs/appearance/structured-data/article) and [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) | Machine-readable article metadata and discovery | Canonicals, article JSON-LD, sitemap, RSS |
| [Cloudflare Web Analytics](https://developers.cloudflare.com/web-analytics/about/) | Free privacy-first option without DNS change | Optional manually configured beacon; private dashboard |
| [Cloudflare dimensions](https://developers.cloudflare.com/web-analytics/configuration-options/filters/) | Country and device filters | Private site-owner reporting |

## Positioning

Not news, not a catalogue of prompts, and not a programming course. Lead with practical problems and illustrate a different approach. Everyday AI has nine areas. Learn AI builds literacy progressively. AI Tools describes capabilities and official product examples; no ranking or unverified price claims. Interactive Tools is a browser-only workshop. Build with AI extends simple tasks into bounded automations. About is directly accessible, and site administration information is in the footer.

## Identity

Alternatives considered: monochrome black/white (clean but less warm), teal/green (associated with wellness and similar to previous version), and warm ivory/indigo (selected for calm, editorial warmth and a recognizable accent). Palette: #F8F7F2 ivory, #FFFEFA paper, #20243B midnight, #4B49B7 indigo, #E9E7FF lavender. Dark theme uses #171A25 background, #222635 surface, #F5F2E9 text, #B9B5FF accent. System sans fonts plus Georgia italic for the hero: no remote font loading. Original SVG logo, connected-life hero and original social PNG. Motion uses small transform/opacity and dashed-line animations instead of a heavy 3D dependency. Motion can pause and respects OS reduced motion. No stock photographs were included; article illustrations are limited to comparison panels and simplified conceptual flow diagrams.

## Architecture

Dependency-free Python static generator; one JSON document per article. Static HTML pages are accessible by direct links and offline preview, with client-side interactions. Search is a prebuilt article text index, not a remote search engine. Every build regenerates category indexes, homepage latest content, related cards, sitemap and RSS. Relative asset paths allow preview without a build; canonical URLs point to the production root. No external runtime JS libraries, API keys, cookies or analytics by default. All browser input stays in memory until the visitor explicitly copies/downloads it. Preferences are stored in localStorage when supported.

## Launch scope

81 generated pages, 27 practical guides, 34 concise lessons, 17 browser tools, 16 product examples. This release chooses concise lessons and guides rather than 60–100 extensive magazine-length articles. All are original editorial examples, not first-person tested reviews. Sources are mainly further reading; not all claims, vendor links, or current free tiers were individually audited. No live AI response or personal finance/medical recommendations are offered. More in-depth articles and bespoke diagrams can be added without changing the core architecture. The current build has simple step diagrams and one interactive LLM process; it does not implement sophisticated per-lesson simulations, a dedicated terminology explorer or an exhaustive life-category topic catalogue.
