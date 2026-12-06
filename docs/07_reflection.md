# Reflection (400-600 words)

## From first prompt to launch
I read the guide, the lesson slides and the template first, and wrote the requirements before any code: 11 functional and 7 non-functional requirements, 7 user stories and 9 acceptance criteria. My first tool was Bolt.new. I gave it one long prompt with the file map, the exact test markers, the colours, the accessibility rules and all texts in Kazakh, Russian and English, and it produced a working static site in about three minutes. I kept the exact prompt, Bolt's answer and a screenshot, and committed the downloaded files unchanged before touching them. Then I created the free InfinityFree account, uploaded the site and tested it over HTTPS.

The draft did not survive real use. On my phone the navigation bar did nothing. The reason was simple: Bolt's links pointed to `#education` and similar, but its sections had no `id`. My own first test only checked that the menu closed, so it missed this. I also found the design too plain. I asked Claude Code to redesign the site, using a reference site with a very large name and a floating pill menu, but without copying anything and without my photo. Claude wrote new markup, styles and scripts, drew a dombra illustration as SVG, kept the texts, and added a test that clicks every link and measures the scroll.

## What I verified
I did not trust either tool. I reviewed the code, removed third-party image tags that Bolt had added, and fixed a favicon 404. Two Playwright scripts now run 52 checks and 16 acceptance tests: language switching, no horizontal scroll at 375 px, the menu, validation messages in all three languages, HTTPS, and a script-injection attempt in the form. My tests once opened my mail app by accident, so I added a guard. After uploading I checked the live site in my own browser: every link scrolls, the three languages work, and all files load over HTTPS from one host. I left out private details on purpose.

## Remaining limitations
Some work is not finished, and I say so plainly. The Kazakh and Russian texts were drafted by an AI assistant and no independent speaker has checked them. I have not tested the site with another person on a real phone, and I have not recorded any teacher checkpoint. The free host shows a short check page to programs without JavaScript and even blocked my test browser, although my normal browser works. The contact form still points to a placeholder address until I decide which address may be public.

## Next improvement
First, ask a Kazakh speaker and a Russian speaker to read every text. Second, run the manual test with a classmate on a real phone and record the result. Third, put a real contact address into the code or replace the form with a plain link. If the host keeps blocking automated clients, I would move to another free static host. My main lesson: a generator gives a fast draft, but the value is in the prompt, the review, and tests that check what a user really does, such as clicking a link.
