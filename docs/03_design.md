# Design

## Sitemap and wireframes
- Sitemap: `docs/diagrams/sitemap.mmd` (one page, eight anchored sections, header and footer).
- Desktop wireframe (1280 px): `docs/diagrams/wireframe_desktop.puml`.
- Mobile wireframe (375 px, with the menu open): `docs/diagrams/wireframe_mobile.puml`.
- Real screenshots of the finished site (desktop and mobile, three languages): `docs/evidence/screenshots/`.

## UML diagrams
- Use-case diagram: `docs/diagrams/usecase.puml` (visitor and owner).
- Sequence diagram of language switching and the contact form: `docs/diagrams/sequence_language_switch.mmd`.
- Component diagram: `docs/diagrams/components.mmd`.
All diagram sources are editable text (Mermaid `.mmd`, PlantUML `.puml`).

## Architecture and page structure
Static files only: `index.html` (markup), `css/styles.css` (style), `js/app.js` (behaviour), `js/i18n/kk.js`, `ru.js`, `en.js` (all visible text). No build step, no framework, no third-party request. One `<h1>`, landmarks `header`, `nav`, `main`, `footer`, a skip link, and eight `<section data-section="...">` blocks in this order: intro, education, subjects, activities, projects, plans, contact, privacy.

## Navigation
Desktop: a header with eight anchor links. Below 768 px the links collapse behind a menu button (`data-testid="menu"`, `aria-expanded`, closes on link click and on Escape). Every section is reachable with one or two interactions (FR-10). The language buttons stay visible at every width.

## Language switching
Three buttons `data-testid="lang-kk" | "lang-ru" | "lang-en"` with `aria-pressed`. Every visible text node carries `data-i18n="key"`; `app.js` copies `window.I18N[lang][key]` with `textContent` (never `innerHTML`). It also sets `<html lang>`, `document.title` and the meta description, and keeps the scroll position. Start language: `?lang=` in the URL, else the saved choice, else the browser language if it is kk, ru or en, otherwise English. The three dictionaries have the same 65 keys (checked by test T-15).

## Storage
Only one value is stored in the visitor's browser: the chosen language in `localStorage` under `portfolio-lang`, wrapped in try/catch so the site still works if storage is blocked. No cookies, no server storage, no analytics. The contact form stores and sends nothing; it builds a `mailto:` link in the visitor's mail app.

## Design decisions and trade-offs
1. **Static site instead of a framework (React/Vite).** Bolt's default template is Vite. Plain files can be uploaded to a free host as they are, have no build step and no dependencies to update, and load in about 42 KB. Trade-off: more repetition in the markup and no component reuse.
2. **All texts in three JavaScript dictionaries, markup in one HTML file.** Keeps content and structure separate (NFR-07) and makes the language switch instant without reloading. Trade-off: the English text in the HTML is a fallback copy, and a search engine that does not run JavaScript sees only one language.
3. **Contact by mail app, not by server.** No backend, nothing stored, no spam target, and no personal address printed on the page. Trade-off: it needs a configured mail app on the visitor's device, and the recipient is a constant in `app.js`.
4. **Original editorial look made with CSS only** (paper background `#F6F1E7`, ink `#12343B`, copper `#B5532A`, teal `#2E6F73`, Georgia headings, a border pattern drawn with CSS gradients, fade-in with IntersectionObserver that is switched off for `prefers-reduced-motion`). No image files, so no alt-text, copyright or weight problems.

## Reused components
No third-party code, fonts, icons or images. The only external material is the generated first version from Bolt.new (see `LICENSES.md`) and the course template.
