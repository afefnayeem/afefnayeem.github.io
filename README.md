# howshift 11.0 — complete replacement

A new way to make things happen.

## What changed in 11.0

Version 11 includes the Version 10 cache-fingerprinting and Discover Ideas fixes, 59 practical guides, 46 Academy lessons in six levels, 11 life categories, 59 editable prompts, 10 browser Lab simulations, 10 starter project guides, 8 AI product starter guides and all 17 existing interactive tools. Existing 61 article URLs and JSON compatibility are preserved; worked examples and lesson checks are optional new fields. Back up and restore separately published JSON articles (and their referenced assets) or custom analytics configuration before pushing. No analytics token has been installed.

## Install on macOS (GitHub Desktop)

1. Keep a backup of the current repository. In GitHub Desktop choose the `howshift.github.io` repository; commit and push any existing work you want to preserve. Optionally create a backup branch (`Branch > New Branch`) and publish it, then switch back to `main` (or your existing default branch).
2. Download and extract `howshift-v11.0-complete.zip`. It contains the **source files**, including hidden `.github` and `.gitignore`. Do not use the preview ZIP for publishing source.
3. In GitHub Desktop choose `Repository > Show in Finder`. Confirm this is your local `howshift.github.io` folder, not its parent.
4. In Finder press **Command + Shift + .** (period) to reveal hidden files. Preserve the existing `.git` directory. Delete everything else inside that repository folder, including obsolete `.github`, old assets, content and old config. Do not delete the repository folder itself or `.git`. Ensure you have backed up anything you might want.
5. Open the extracted source folder. Show hidden files there too. Select all its contents and copy them into the now-clean repository folder. Do not copy a containing folder inside the repository. At the root you should see `assets/`, `content/`, `scripts/`, `docs/`, `.github/`, `.gitignore`, `README.md`.
6. Go to GitHub Desktop. Check the Changes tab for the deletions and additions. Commit to your default branch using a message such as `Replace website with howshift v11.0`. Click **Push origin**.
7. On github.com open the repository, then **Settings > Pages > Build and deployment > Source > GitHub Actions**. If it was already set to GitHub Actions, leave it. In the **Actions** tab select `Build and publish howshift`. If necessary, select Run workflow on the default branch after enabling Pages. Check that both `build` and `deploy` jobs succeed.
8. Open https://howshift.github.io/ only after deployment succeeds. Refresh with Command+Shift+R. Check the navigation, search, dark mode and a tool. Existing visitors may retain old theme preferences if the storage key matches; version 11 uses `hs-theme` and `hs-motion`.

### Terminal alternative for hidden files (optional)
Finder shortcut is safest. To copy all files including dotfiles without copying any parent folder: use `ditto "/path/to/extracted/howshift-v11.0-complete" "/path/to/local/howshift.github.io"` after clearing the destination except `.git`. Substitute your actual paths. Do not run `rm -rf` on a guessed path.

### Fresh local clone alternative
Rename your old local repository directory as a backup, remove its entry from GitHub Desktop if needed (do not delete remote), then clone the existing `howshift.github.io` repository into a new location. Follow steps 3–8. Creating another remote repository with a different name changes its URL and requires updating BASE in `scripts/build.py` and root-specific 404 handling; not recommended for preserving the brand URL.

## Offline preview
Extract `howshift-v11.0-preview.zip` and open `index.html` in a browser. No installation is required. Some browsers restrict clipboard and localStorage on file URLs; if needed, with Python installed run `python3 -m http.server 8000` from the extracted preview folder and visit `http://localhost:8000`. RSS/canonical/social links point to the intended public site, and AI provider links require internet.

## Build locally (optional)
Python 3.10+; no third-party packages required for the build or static checks.

```sh
python3 scripts/build.py
python3 scripts/test.py
python3 -m http.server 8000 --directory dist
```

GitHub Actions builds `dist/` on every push to main/master and deploys it to Pages. Never edit `dist/` directly; it is regenerated and ignored by git. No npm installation, paid API key, database or build service required. GitHub plan/usage rules apply. Use a public repo on GitHub Free for free Pages hosting; source and public site assets are visible to others.

## Add an article

1. Use `docs/editorial-prompt.md` in your ChatGPT subscription. Review the draft, calculations, and every source; do not publish sensitive or proprietary data.
2. Save its JSON as `content/articles/your-new-slug.json` using the exact slug as filename, with UTF-8 plain text. Copy the structure from any existing article, not the `.json` example in docs if you intend to use a different kind. On Mac TextEdit use Format > Make Plain Text and ensure the extension is `.json`, not `.json.txt`.
3. Use one of `Home`, `Education`, `Finance`, `Work`, `Travel`, `Wellness`, `Shopping`, `Creativity`, `Innovation`, `Business`, `Technology` for a `guide`, or `Learn` for a `lesson`. Set a genuine publication date (`YYYY-MM-DD`), title, description, sections, tags, safety checks and relevant source links. For a lesson, set `stage` (1–6) and `order` for placement in the learning path.
4. Commit and push the new file via GitHub Desktop. The build automatically updates its category, search index, related articles, latest homepage list (date/title order), Prompt Library (for guides), RSS (latest 50 entries), and sitemap. The homepage featured guide slots choose one guide per selected category; they are not a manually maintained index.
5. Check the Actions run and open the new page after successful deployment. Future content needs only one new JSON article unless adding new categories or images.

## Free visitor analytics (optional)

Cloudflare Web Analytics is not enabled out of the box. Sign in to your own free Cloudflare account, navigate to Web Analytics, choose Add a site and enter `howshift.github.io`. Use the manual JavaScript installation option for a non-proxied site. Copy the provided beacon snippet. In `scripts/build.py`, locate the final `content=head+...` expression within `page()` and insert the snippet before `</body>` using a string replacement before `dest.write_text(content)`, for example `content=content.replace('</body>', BEACON + '</body>')`, where `BEACON` is a Python string holding the official script. Do not paste private dashboard credentials or API tokens. The public beacon identifier is intended for the browser. Update `privacy.html` content in the builder to disclose analytics. Rebuild, push and check Cloudflare's authenticated dashboard for visits, page views, paths, referrers, countries and device breakdowns as available. Analytics data may be sampled or delayed. This public Site Insights page does not expose dashboard statistics. See https://developers.cloudflare.com/web-analytics/ for current instructions.

## Maintenance and troubleshooting

- No changes visible: check repository branch, Actions status and Pages source. Hard-refresh only after a successful deploy. Check that `.github/workflows/pages.yml` was copied and committed.
- Broken build: open the failed step log. Check JSON validity, unique slug and filename, date, category, required fields and source URLs. Run the local build/test commands if Python is installed.
- Site contains older pages: verify the source repository was fully replaced and the deployment points to the correct workflow. Check the Pages deployment timestamp. This version rebuilds `dist/` from scratch and uses content-hashed asset filenames. Older HTML may remain cached briefly; the two homepage URLs should converge after deployment.
- Wrong folder in GitHub Desktop: the root must contain README and the hidden workflow directory; no nested duplicate version folder.
- Theme or motion not remembered: check browser privacy settings; preferences use localStorage and reduced-motion OS settings override animations.
- Tools don't show: enable JavaScript; inspect browser console and verify asset files are deployed. For copy issues manually select the result.
- A new article isn't visible: check the filename and category, GitHub Actions run, and the date. Latest cards and RSS are sorted by date.
- If a publication needs removing, delete the JSON and push. External caches and search indexes may take time to refresh.
- Review sources and tool terms regularly; no live AI providers, price feeds or automated editorial publication are wired in.
- Optional browser preview test: install Playwright and Chromium separately if wanted, then run `python3 scripts/browser-v11-test.py` after build (requires a Chromium executable; set `CHROMIUM` path if needed). The test uses inlined generated assets rather than a deployed origin.

See `docs/strategy.md`, `docs/quality-assurance.md`, and `docs/editorial-prompt.md` for design decisions, test scope and editorial workflow.
