# TSIS #01 personal website

## Student
Talgat Kozhakhmetov, student ID 24B031852, KBTU, School of Information Technology and Engineering (SITE), Information Systems, group `Tue, 13 - 16`.

## Links
- Website (HTTPS): https://talgat-tsis01.infinityfreeapp.com/
- Repository: https://github.com/deadcell111/tsis01-24B031852
- Release: tag `v1.0`
- Vibe-coding platform: Claude (Claude Code, Claude Sonnet 5.5) generated and designed the delivered site. An earlier first draft made with Bolt.new was replaced because of a navigation bug and a weak design; it is kept in the history (commit c68ee8f) and documented in `ai/exchange-02.md`. No shareable project link exists (the work was done in a local session).

## Scope
A one-page personal website in Kazakh, Russian and English with eight sections (intro, education, subjects, activities, projects, plans, contact, privacy), language switcher on every screen size, mobile menu, and a contact form that only opens the visitor's mail app. Plain HTML, CSS and JavaScript; no framework, no cookies, no analytics, no third-party requests.

## How to run
```
cd src
python3 -m http.server 8000
# open http://localhost:8000/   (add ?lang=kk, ?lang=ru or ?lang=en)
```
Tests: `pip install playwright`, then `python3 -I tests/e2e.py http://localhost:8000/` (51 checks) and `python3 -I tests/ac_tests.py http://localhost:8000/ out.json` (16 acceptance tests).

## Repository map
- `src/` website files (`index.html`, `css/`, `js/`, `js/i18n/`) - the exact content of the hosted `htdocs`
- `docs/` requirements, content and privacy, design, testing, AI review, deployment, reflection, checkpoints; `requirements.csv`, `tests.csv`
- `docs/diagrams/` Mermaid and PlantUML sources (sitemap, use-case, sequence, components, wireframes)
- `docs/evidence/` exact first Bolt prompt, Bolt's first output, live-site screenshot, screenshots
- `ai/` seven real AI exchanges (planning, implementation with Bolt, testing, debugging, refactoring, review, implementation with Claude)
- `tests/` Playwright scripts and saved results
- `submission/` report, source link, AI evidence, demo notes, presentation
- `AGENTS.md`, `LICENSES.md`, `submission.json`

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.

> In submission.json, `group` must be exactly one of: `Tue, 13 - 16`, `Tue, 16 - 19`, `Thu, 14 - 17`.
