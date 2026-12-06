# Agent instructions

## Scope
This repository is a personal website (kk / ru / en) for TSIS #01. Agents may edit files in `src/`, `docs/`, `tests/`, `ai/` and `submission/`. Agents must not publish anything that is not in `docs/02_content_privacy.md` as "public", must not invent personal facts, and must not submit the course form on the student's behalf.

## Commands
- Serve locally: `cd src && python3 -m http.server 8000` and open http://localhost:8000/
- Automated checks (needs Python, `pip install playwright`, Chrome): `python3 -I tests/e2e.py http://localhost:8000/` and `python3 -I tests/ac_tests.py http://localhost:8000/ tests/ac_results_local.json`
- Screenshots: `python3 -I tests/shots.py <url> docs/evidence/screenshots`
- The tests rewrite the form's `mailto:` navigation, so they never open a mail app; do not add tests that bypass `safe_submit`.
- Deploy: zip the contents of `src/` (so `index.html` is at the zip root) and use the InfinityFree File Manager "Upload & Unzip" in `htdocs`.

## Conventions
- Plain HTML, CSS and vanilla JavaScript; no framework, no build step, no third-party request, system fonts only.
- Content lives in `src/js/i18n/{kk,ru,en}.js` with identical keys; markup in `src/index.html` uses `data-i18n`. Set text with `textContent`, never `innerHTML`.
- Required markers: `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`, `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.
- Small commits with meaningful messages; every AI exchange is logged in `ai/`.
- Never commit passwords, tokens, hosting or FTP details, test logins, phone, address, grades, documents or private photos.

## Acceptance criteria
- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
- All 9 acceptance criteria in `docs/requirements.csv` pass (`docs/tests.csv`).
- No horizontal scroll at 375 px; html `lang` changes with the language; all images have alt text.
