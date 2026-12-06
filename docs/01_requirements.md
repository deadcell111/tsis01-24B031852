# Requirements baseline

The full machine-readable list is in `docs/requirements.csv` (11 functional requirements, 7 non-functional requirements, 7 user stories, 9 acceptance criteria, 2 iterations). This file explains the reasoning.

## Target audience
- Course instructors who grade the site and the repository (automated browser checks first, then reading).
- Recruiters and peers who want to see the owner's education, subjects and projects.
- Visitors who read Kazakh, Russian or English.

## User goals
- Understand in a few seconds who the author is and what they study (US-03).
- Read everything in the visitor's own language (US-01, US-02).
- Reach any section from a phone (US-05) and open the real projects (US-04).
- Contact the author without private data being exposed (US-06, US-07).

## Scope
One-page personal website with eight sections (intro, education, subjects, activities, projects, plans, contact, privacy), three languages (kk, ru, en), a language switcher on every screen size, a mobile menu, and a contact form that only opens the visitor's mail app. Static HTML, CSS and vanilla JavaScript, hosted on InfinityFree over HTTPS.

## Constraints
- Individual, original work; first draft generated with a free vibe-coding platform (Bolt.new, free tokens, no purchases), delivered site redesigned and generated with Claude.
- Free hosting and a free subdomain; everything must use HTTPS.
- Public repository: no secrets, no private data, no hosting credentials, no test logins.
- Deadline: Sunday 2026-12-06, 23:59 (UTC+5). Wrong formatting is rejected, no resubmission.
- Only truthful information about the author; every fact comes from the author.

## Risks
| Risk | Effect | Control |
|---|---|---|
| Generated Kazakh/Russian text is unnatural or wrong | Misleading or embarrassing content | Author reviews all three languages; defects are fixed and logged |
| The generator adds third-party requests or assets | Breaks the "all HTTPS, no external assets" rule | Prompt forbids them; code review and tests check requests (found and fixed: R-04) |
| Oversharing personal data | Privacy harm | Content inventory and public/private/omitted table in docs/02_content_privacy.md |
| Free hosting blocks or slows automated clients | Automated checks cannot load the site | Documented in docs/06_deployment.md; tests run in a real browser |
| Short time (one working day) | Missing deliverables | Requirements first, then prompt, then tests and docs in parallel with deployment |

## Exclusions
No login, no database, no server-side code, no analytics, no cookies, no photographs, no blog, no payment. Phone number, home address, grades, documents and private photos are never published.

## Backlog and iterations
- **Iteration 1 (core):** FR-01 to FR-05, FR-08, FR-09, FR-10; NFR-01 to NFR-05, NFR-07; US-01 to US-03, US-05, US-06; AC-01 to AC-04, AC-06, AC-07.
- **Iteration 2 (extras and hardening):** FR-06, FR-07, FR-11; NFR-06; US-04, US-07; AC-05, AC-08, AC-09.
