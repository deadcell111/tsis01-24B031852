# AI workflow and agentic review

## Context given to the agent
Two AI tools were used, with different roles:
- **Bolt.new (free plan)** generated the first draft of the website from one prompt (`docs/evidence/initial_prompt.md`, 14,989 characters). The prompt fixed the file map, the exact `data-testid` and `data-section` markers, the i18n mechanism, the colours, the accessibility rules, and all texts in three languages. The e-mail address was a placeholder.
- **Claude Code (Claude Sonnet 5.5, local session)** read the course files, drafted the requirements, reviewed Bolt's code, wrote the test scripts, **redesigned and generated the delivered site** (after the author reported that the navigation did not work and asked for a new design), deployed the site together with the author, and wrote these documents. It was told: the repository is public, never invent personal facts, never commit secrets, everything must use HTTPS. The project instruction file is `AGENTS.md`.
The six recorded exchanges are in `ai/exchange-01.md` to `ai/exchange-06.md`. Times in the logs are UTC; the author's time zone is UTC+5.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Bolt built the site as plain HTML, CSS and vanilla JS with one dictionary file per language, as the prompt asked | Accepted | Matches the prompt and the requirement NFR-07; hosts as-is on free hosting | commit c68ee8f; src/index.html, src/js/i18n/*.js; test T-15 |
| R-02 | Bolt's `app.js` writes translations with `textContent` and keeps `localStorage` in try/catch | Accepted | No HTML injection path; site works if storage is blocked | `grep innerHTML src` returns nothing; test T-12 |
| R-03 | Bolt's contact form validates name, e-mail and message, shows per-field `role="alert"` errors and opens an encoded `mailto:` link | Accepted | Meets FR-11 without a server and stores nothing | tests T-08, T-09 (script/img payload does not run) |
| R-04 | Bolt added `og:image`, `twitter:card` and `twitter:image` meta tags that point to https://bolt.new/static/og_default.png | Corrected | The prompt forbids third-party requests and the privacy page promises none; the tags were removed and the rest of the head kept | commit 7f5fd53; test T-20 |
| R-05 | Claude's first fix for the favicon 404 was an inline SVG data URI | Corrected | The SVG namespace contains the text `http://`, which a simple scan of the source for non-HTTPS strings would flag; replaced by an empty data icon that also removes the request | commits 936d203; exchange 04 |
| R-06 | Bolt suggested publishing the project on its own hosting ("Publish your project") and showed a "Made in Bolt" badge | Rejected | The task requires InfinityFree hosting and a clean site; Bolt hosting would add a third-party domain and badge | docs/06_deployment.md; site is on talgat-tsis01.infinityfreeapp.com |
| R-07 | The Bolt project came with a Vite template (`package.json`, `package-lock.json`, `.bolt/`, `vite` dev dependency) although the prompt asked for a static site | Rejected | Not needed to run the site; leaving it would suggest a build step and add 31 KB of unrelated lock data | only src/index.html, css/, js/ were committed (c68ee8f) |
| R-09 | Bolt's navigation links point to `#education`, `#contact` and so on, but its sections only carry `data-section`, never an `id`, so no link scrolled anywhere (found by the author on a phone: "this navbar does not work") | Corrected | Anchor links need ids. In the redesign every section has `id` and `data-section`, and a new test clicks each link and measures the scroll | tests/e2e.py ("every nav link scrolls its section into view"), `docs/tests.csv` T-21; hosted check in docs/evidence/hosted_inbrowser_check.md |
| R-10 | Claude's own test runs submitted the contact form with valid data, which made the browser open the author's mail app (`mailto:`) several times | Corrected | The author told the agent to stop. Tests now rewrite the `mailto` navigation into a variable and refuse to submit if that guard is not active | tests/e2e.py, tests/ac_tests.py (`safe_submit`) |
| R-08 | Claude refactored the language-switch loop from an IIFE inside `for` to `LANGS.forEach` | Accepted | Same behaviour, simpler code; verified by the full test suite | commit 925dc2d; tests/e2e.py 51/51 before and after |

Counts: accepted 4, corrected 4, rejected 2. (R-01 to R-03 describe the Bolt draft; the delivered code is Claude's redesign, which keeps the same i18n, textContent-only and mailto approach.)

## Limits of the AI review
The review was done by the same agent that wrote the tests, so it can share blind spots. The Kazakh and Russian texts were drafted by an AI assistant and are not reviewed by an independent speaker yet (test T-18 is `NOT RUN`).
