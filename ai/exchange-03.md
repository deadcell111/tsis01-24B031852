---
id: 3
date: 2026-12-06
tool: Claude Code (CLI, local session)
model: Claude Sonnet 5.5 (claude-sonnet-5-5)
stage: testing
---
## Prompt summary

After the student approved the download of Bolt's output, the agent reviewed the generated code, checked that the three language files have the same keys, and wrote Playwright scripts that test the site like the automated grader will: required markers, language switching, no horizontal scroll at 375 px, mobile menu, form validation in all three languages, HTTPS and no external requests.

## Exact prompt

No separate test prompt was typed. The work followed from the student's standing instruction and approval: **User** (2026-12-06T08:39:28):

> yes, download

The task instruction was: **User** (2026-12-06T08:08:13):

> /Users/talgatkozahmetov/Downloads/TSIS\ \#01\ Submission\ Guide\ 1.pdf /Users/talgatkozahmetov/Downloads/Lesson\ 14\ -\ Software\ Engineering\ -\ TSIS\ 01.pdf /Users/talgatkozahmetov/Downloads/tsis01-template\ 1.zip, check the whole files ans start work

## Complete response

**Assistant (Claude Code)** (2026-12-06T08:40:17):

> The three language files have identical keys (65 each) and every key the page uses exists. Now I'm removing the external image tags and committing that as a documented correction.

**Assistant (Claude Code)** (2026-12-06T08:40:21):

> Next is the automated test run. I'm writing a Playwright script that checks the grader-style requirements on the local files at desktop and 375 px widths.

**Assistant (Claude Code)** (2026-12-06T08:41:52):

> The repo is live and public at https://github.com/deadcell111/tsis01-24B031852, with 9 commits so far.
> 
> **Done**
> - **Bolt site:** generated from your exact prompt in about 3 minutes. The saved response and a screenshot of the first output are in `docs/evidence/`, and the unmodified first version is committed as its own commit.
> - **Code review:** the three language files have identical keys (65 each), and there is no `innerHTML` or `eval` anywhere. Bolt did add two tags pointing at `https://bolt.new/static/og_default.png`, which broke my no-third-party rule, so I removed them. I also added an empty favicon to stop a 404.
> - **Automated tests:** 51 of 51 checks pass in `tests/e2e.py`, with the last run saved in `tests/e2e_last_run.txt`. They cover:
>   - all 8 sections;
>   - KK, RU and EN switching, including the `lang` attribute and the title;
>   - the 375 px width with no sideways scroll;
>   - the mobile menu;
>   - form validation in all three languages;
>   - the `?lang=` parameter;
>   - saved language choice and browser-language default;
>   - HTTPS and no external requests.
> - **Privacy fix:** my commits had your personal Gmail as the author, which a public repo would have exposed. I rewrote all of them to your GitHub no-reply address, and a scan of the history found no emails, tokens or phone numbers.
> - **Content doc:** `docs/02_content_privacy.md` is written.
> 
> **Next:**
> 1. Deploy to InfinityFree. I need you to create the account, because it needs email verification, and I'll walk you through it. Tell me when you're logged in.
> 2. Fill in the remaining docs, `tests.csv`, the AI exchange logs and the `submission/` files.
> 3. Tag `v1.0` last, once the hosted site is tested.
> 
> **I need from you**
> - **Email decision:** the form still sends to the placeholder `contact@example.com`. Do you want a real address there? It would be public in the code, so tell me which one, or say "none" and I'll drop the form's mailto.
> - **Kazakh and Russian text:** please read both, since I drafted them. Open `src/js/i18n/kk.js` and `ru.js`, or just the live site once it's up.
> - **Real tester:** the assignment needs one other person to test the site. Who will do it?
> - **Teacher checkpoints:** have any of the five happened yet? I only log real ones, so I'll record "not yet" if none have.

## Output used

tests/e2e.py (51 checks) and tests/ac_tests.py (16 tests mapped to the acceptance criteria) are the agent's scripts; their results are in tests/e2e_last_run.txt, tests/ac_results_local.json and docs/tests.csv.

## Problems found

The first run of e2e.py reported 3 failures out of 51. Two were a mistake in the test (it treated http://localhost as an insecure request). One was a real defect: the favicon request returned 404 and appeared as a console error.

## Changes made

Test corrected to ignore local hosts; favicon 404 fixed (see exchange 04); tests re-run: 51/51.

## Verification sources

Playwright with the Chrome channel; tests/e2e_last_run.txt; commit 936d203.
