# Deployment and launch

## Hosting platforms (all must use HTTPS)
- **Website:** InfinityFree free hosting (free plan, $0, no purchases), free subdomain `talgat-tsis01.infinityfreeapp.com`, free SSL certificate (issuer ZeroSSL, valid 2026-11-22 to 2027-02-20). Files were uploaded with the InfinityFree online File Manager ("Upload & Unzip", folder `htdocs`).
- **Source code:** GitHub public repository https://github.com/deadcell111/tsis01-24B031852 (HTTPS).
- **First version generated on:** Bolt.new (free plan), project owned by the author's Bolt account; the project link is not shareable and is not published.

## Public URL
https://talgat-tsis01.infinityfreeapp.com/

## Release tag
`v1.0` (annotated tag on the final commit of `main`). The full 40-character SHA is given in the submission form and in `submission/04_Demo.txt`.

## Launch date
2026-12-06 (hosting account created and files uploaded the same evening).

## Screenshots
`docs/evidence/screenshots/` contains `hosted_desktop_{kk,ru,en}_{top,full}.png`, `hosted_mobile_{kk,ru,en}_{top,full}.png` and `hosted_mobile_menu_open.png`, taken from the hosted HTTPS site on 2026-12-06.

## Checks on hosted site
- `tests/e2e.py` against the hosted URL: 51/51 passed at the first run after upload (desktop 1280 px and mobile 375 px, Kazakh, Russian, English).
- Certificate checked with `openssl s_client`: ZeroSSL, valid until 2027-02-20.
- Hosted page opened in the author's normal Chrome: Russian page, header, language buttons, education timeline all visible.
- After the final upload (refactored `app.js`, 6,867 bytes, same size as `src/js/app.js`) the checks were repeated inside the author's normal Chrome: HTTPS, 8 sections, three languages with correct `lang`, title and headings, Russian validation messages, same keys in all dictionaries, all resources HTTPS from one host (`docs/evidence/hosted_inbrowser_check.md`).
- The Playwright scripts could not be re-run against the host after that, because the host began to answer the automated test browser with an error page (see limitations).

## Hosting limitations
1. **Bot protection of the free host.** InfinityFree answers clients that do not run JavaScript (for example `curl`) with a short JavaScript challenge page (`aes.js`), and the page URL gets `?i=1` after the challenge in a normal browser. A normal browser passes it. After many automated requests from one computer, the host also answered the test browser with "DNS Resolution Error - Domain Not Found, Or Domain not added" while the author's normal Chrome still loaded the site. An automated grader may therefore see an error page; free hosting gives no setting to turn this off.
2. **Contact form recipient.** The form opens the visitor's mail app with the address in `CONTACT_EMAIL` in `src/js/app.js`. It is the placeholder `contact@example.com` until the author decides which public address to use, so messages sent through the form do not reach the author yet.
3. **Hosting ads and downtime.** The free plan may show ads in the control panel only (not on the site) and has no uptime guarantee.
4. **Default placeholder page** `htdocs/index2.html` from the host is left in the folder; it is not linked from the site.
