# howshift — Version 8 clean installation

A new way to make things happen.

This is a complete source package, not an incremental update. It contains 24 curated articles (12 beginner/everyday guides and 12 advanced guides). The 13 legacy articles from earlier releases are excluded. The optional API-based editorial workflow is intentionally omitted to avoid extra costs.

## Install
1. In GitHub Desktop, select your existing howshift.github.io repository, commit/push any wanted changes, then fetch/pull main.
2. Open Repository > Show in Explorer/Finder. Back up the existing files outside the repository.
3. Show hidden files. Delete everything inside the repository EXCEPT the .git directory (or .git file). Never delete the repository itself.
4. Copy ALL contents of this extracted package, including .github and .gitignore, directly into the repository root. Do not copy the enclosing folder.
5. Review changes, commit to main, push origin.
6. On GitHub, Settings > Pages > Build and deployment > Source: GitHub Actions. Check Actions for Publish howshift.
7. Open https://howshift.github.io/ and hard refresh.

## Local build
Install Python 3.12, then run `pip install -r requirements.txt`, `python build.py`, and `python scripts/check_site.py`.

## Optional analytics
Set repository variable CF_ANALYTICS_TOKEN under Settings > Secrets and variables > Actions > Variables after setting up Cloudflare Web Analytics. Run Publish howshift again. The footer Site Insights page is public; actual analytics remain in the provider dashboard.

Continue publishing manually using ChatGPT-generated Markdown in content/posts. No API key is required.
