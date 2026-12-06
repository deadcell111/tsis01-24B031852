# Testing, security and quality

## Automated checks
All scripts run Chrome through Playwright (Python). Results are saved in the repository.

| Script | What it checks | Result |
|---|---|---|
| `tests/e2e.py` | 52 checks at 1280 px and 375 px: charset, viewport, title, 8 `data-section` blocks, alt on images, no `http://` requests, only one host, no console errors, mobile menu, `lang-kk/ru/en` (html `lang`, `aria-pressed`, translated title, language of the content), form errors in all 3 languages, invalid and valid input, `?lang=`, saved language, browser-language default (ru-RU to ru, fr-FR to en), external links use HTTPS and `noopener` | 52/52 passed locally on the final files (`tests/e2e_last_run.txt`); the first hosted Playwright run (earlier draft) passed 51/51; the final hosted site was checked in the author's Chrome (see below) |
| `tests/ac_tests.py` | 16 tests T-01 to T-16 mapped to the acceptance criteria and NFRs (see `docs/tests.csv`) | 14/16 passed on a local http server; the two tests that require HTTPS (T-12, T-14) were judged from the hosted site and the certificate (see below) |
| `tests/shots.py` | Screenshots of the hosted site in 3 languages, desktop and mobile | `docs/evidence/screenshots/` |

Other checks: the three i18n files have identical keys (65 each); `grep` finds no `innerHTML`, `outerHTML`, `eval(` or `document.write`; `grep "http://" src` finds nothing; the TLS certificate of the hosted site is issued by ZeroSSL and valid until 2027-02-20 (`openssl s_client`).

## Manual user testing
- **Done by the author's Chrome with the AI agent on 2026-12-06:** the hosted site was opened in the author's own Chrome; the page loaded, and an in-page script checked sections, language switching, validation messages and HTTPS resources (`docs/evidence/hosted_inbrowser_check.md`). This is not an independent test by another person.
- **Testing with another person: NOT DONE YET at the time of writing.** The task requires at least one other person. Rows T-17 and T-18 in `docs/tests.csv` are marked `NOT RUN` and will be filled in with the person's role (not their name), date, device and findings only after the test really happens.

## Defects and corrections
| # | Defect | Found by | Fix |
|---|---|---|---|
| D-1 | Bolt added `og:image`, `twitter:card`, `twitter:image` pointing to https://bolt.new/static/og_default.png (third-party request) | code review | removed (commit 7f5fd53) |
| D-2 | `/favicon.ico` returned 404 and showed as a console error | e2e check "no console errors" | `<link rel="icon" href="data:,">` (commit 936d203) |
| D-3 | e2e test treated `http://localhost` as insecure | e2e run (test bug) | localhost exempted (commit 936d203) |
| D-4 | Hosted site answers automated clients without a browser (curl) with a JavaScript challenge page, and later even the test browser received "DNS Resolution Error - Domain Not Found" while the author's normal Chrome loaded the site | hosted test runs | not fixable on free hosting; documented as a limitation in docs/06_deployment.md |
| D-5 | Navigation did nothing: links pointed to `#education` etc., but Bolt's sections had no `id` (found by the author on a phone) | the author; my first test only checked that the menu closed | `id` on every section in the redesign; test T-21 clicks each link and measures the scroll |
| D-6 | Test runs submitted the form with valid data and opened the author's mail app (`mailto:`) | the author ("stop opening the mail") | the tests rewrite the mailto navigation into a variable and stop if that guard is inactive (`safe_submit`) |
| D-7 | After redeploy, the author's browser still showed the old dictionary text (cached `en.js`) | in-browser hosted check | `?v=2` on all asset links |

## HTTPS, input validation, secrets, authentication, failure handling, backup
- **HTTPS:** the site is served only over HTTPS (ZeroSSL certificate); all links and assets use HTTPS; no `http://` string in the source; no mixed content (test in e2e.py).
- **Input validation:** name 2-60, e-mail pattern, message 10-1000 characters, per-field messages in the current language with `role="alert"` and `aria-invalid`; input is read with `.value`, placed only in an encoded `mailto:` URL and never inserted as HTML (test T-09 submits `<script>` and `<img onerror>` and nothing runs).
- **Secrets:** none in the repository or its history (scanned for e-mail, tokens, keys, phone numbers); the hosting password and FTP details stay in the owner's InfinityFree account; commit author is the GitHub no-reply address.
- **Authentication:** none (`has_auth` is false), so there is no test login.
- **Failure handling:** blocked `localStorage` is caught; missing dictionary keeps the fallback English text; the page works without IntersectionObserver; reduced-motion users get no animation.
- **Backup:** the full site is in this public repository (`src/`) and the Bolt project; redeploying means uploading `src/` to `htdocs`.
