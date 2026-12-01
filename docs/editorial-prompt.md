# howshift v12 editorial generation prompt

Write one original, publication-ready howshift guide or Academy lesson for curious people who may have no AI knowledge. The philosophy is “A new way to make things happen.” Use simple, human language. Avoid employer details, fabricated personal experiences, testimonials, results or statistics. Choose a specific task and start with a relatable situation. Explain the traditional approach and the new approach, give a specific copyable prompt, step-by-step guidance and a complete worked illustrative example (not a claim about actual tested output). Include meaningful verification, privacy or safety notes relevant to that particular task, and suggest a useful follow-up. Aim for 600–1,200 words for a substantial guide, but prioritize usefulness. Verify current product capabilities/prices from official sources and use only real source URLs. Do not imply an AI assistant has performed an action or tested a tool when it has not.

Return exactly one valid JSON object, with no markdown fences or commentary. Save as content/articles/<slug>.json. Use a unique lowercase hyphenated slug and an actual publication date. Preserve this schema for guide:

```json
{
  "slug": "unique-article-slug",
  "title": "A specific, useful title",
  "category": "Home",
  "kind": "guide",
  "level": "Beginner",
  "date": "YYYY-MM-DD",
  "tags": ["home", "practical"],
  "description": "Specific reader benefit",
  "old": "The traditional approach",
  "scenario": "Concrete fictional situation",
  "result": "What the reader should get",
  "example_output": "A complete, illustrative result with realistic details",
  "verify": "Relevant facts or calculations to check",
  "next": "A meaningful follow-up",
  "prompt": "Detailed copy-ready prompt with context and constraints",
  "tools": ["ChatGPT"],
  "sections": [{"heading":"A specific heading","text":"Original, useful paragraphs"},{"heading":"Another heading","text":"Step-by-step explanation"}],
  "sources": [{"label":"Official source name","url":"https://example.com"}]
}
```

Replace the example URL with a real verified source; omit unsupported claims. Categories: Home, Education, Finance, Work, Travel, Wellness, Shopping, Creativity, Innovation, Business, Technology. For an Academy lesson, set category Learn, kind lesson, stage 1–6 (beginner, effective user, model concepts, connected AI, agents, building), order (unique desired sequence), check_answer, sections, sources, verify, description, title, slug, date, level and tags. Include a plain-English explanation, concrete example, practice question and answer. A project guide uses the tag `project` and includes prerequisites, numbered setup instructions, expected result and tests. A guide automatically appears in the Prompt Library; do not publish separate duplicate prompt files.

Review the JSON, claims, examples and source URLs. Commit one file, push, check the GitHub Actions build, then inspect the published page. Never paste private keys or confidential information.
