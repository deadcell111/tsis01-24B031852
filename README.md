# TSIS #01 personal website

> **Hosting note.** The main site is on GitHub Pages (the `gh-pages` branch holds an exact copy of `src/` from the tag `v1.0`), which opens immediately. It was moved there from InfinityFree because that free host showed a JavaScript check page on the first visit and some visitors got a DNS error. The InfinityFree copy stays as a backup.
>
> **Known issue of the backup copy - the site may show a DNS error for some visitors.** The site is on free InfinityFree hosting. Its correct address is `185.27.134.103`, but InfinityFree also has a placeholder address (`185.27.134.24`) that shows the page "DNS Resolution Error - Domain Not Found, Or Domain not added to hosting account" for names it does not know yet. A visitor's provider or Wi-Fi can keep this old answer in its DNS cache for up to 24 hours, so the site may not open for them although it works for others (this happened to the first person who tested it).
> **Fix for the visitor:** open the site on mobile data instead of Wi-Fi, or switch the DNS to `8.8.8.8` / `1.1.1.1` (Android: Settings > Network > Private DNS > `dns.google`), or use a VPN or another network. Nothing is wrong with the files; they were verified in a normal browser.
> Also: the free host may show a short JavaScript check page first (the address then gets `?i=1`) and may block automated clients that do not run JavaScript.

## Student
Talgat Kozhakhmetov, student ID 24B031852, KBTU, School of Information Technology and Engineering (SITE), Information Systems, group `Tue, 13 - 16`.

## Links
- Website (HTTPS, GitHub Pages, main address): https://deadcell111.github.io/tsis01-24B031852/
- Backup copy (InfinityFree): https://talgat-tsis01.infinityfreeapp.com/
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
