"""Automated checks for the website. Usage: python3 -I tests/e2e.py <base_url_or_file_url>
Prints one line per check: PASS/FAIL. Needs: pip install playwright (Chrome channel)."""
import sys, re
from playwright.sync_api import sync_playwright
base = sys.argv[1]
SECTIONS = ["intro","education","subjects","activities","projects","plans","contact","privacy"]
res = []
def chk(name, ok, info=""):
    res.append(ok); print(("PASS" if ok else "FAIL"), name, info)
HITS=[0]
def safe_submit(page):
    """Click submit only if the mailto rewrite is active, so the mail app can never be launched."""
    assert HITS[0] > 0, 'mailto guard inactive - refusing to submit the form'
    page.click('#contact-form button[type=submit]')

def block_mailto(page):
    """Tests must never launch the user's mail app: rewrite the mailto navigation into a variable."""
    def fix(route):
        r = route.fetch(); HITS[0] += 1; body = r.text().replace("window.location.href =", "window.__mailto =")
        route.fulfill(response=r, body=body)
    page.route("**/js/app.js*", fix)

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    for w,h,label in [(1280,800,"desktop"),(375,700,"mobile375")]:
        ctx = b.new_context(viewport={"width":w,"height":h}, locale="en-US"); pg = ctx.new_page(); block_mailto(pg)
        reqs=[]; pg.on("request", lambda r: reqs.append(r.url)); errs=[]; pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
        pg.goto(base); pg.wait_for_load_state("networkidle")
        chk(f"{label} no horizontal scroll", pg.evaluate("document.documentElement.scrollWidth<=window.innerWidth"), pg.evaluate("document.documentElement.scrollWidth"))
        chk(f"{label} charset/viewport/title", pg.evaluate("!!document.querySelector('meta[charset]')&&!!document.querySelector('meta[name=viewport]')&&document.title.length>10"))
        chk(f"{label} sections present", all(pg.locator(f'[data-section="{s}"]').count()==1 for s in SECTIONS))
        chk(f"{label} all images have alt", pg.evaluate("[...document.images].every(i=>i.hasAttribute('alt'))"))
        chk(f"{label} no http:// requests", not any(u.startswith("http://") and "localhost" not in u and "127.0.0.1" not in u for u in reqs))
        hosts={re.sub(r'^https?://([^/]+).*',r'\1',u) for u in reqs if u.startswith("http")}
        chk(f"{label} only same-host requests", len(hosts)==1, str(hosts))
        chk(f"{label} no console errors", not errs, str(errs))
        if label=="mobile375":
            chk("menu button visible on mobile", pg.locator('[data-testid=menu]').is_visible())
            pg.click('[data-testid=menu]'); chk("menu opens (aria-expanded)", pg.get_attribute('[data-testid=menu]',"aria-expanded")=="true")
            chk("nav visible after open", pg.locator('#nav').is_visible())
        for lang in ["kk","ru","en"]:
            pg.click(f'[data-testid=lang-{lang}]')
            chk(f"{label} lang-{lang}: html lang", pg.evaluate("document.documentElement.lang")==lang)
            chk(f"{label} lang-{lang}: pressed", pg.get_attribute(f'[data-testid=lang-{lang}]',"aria-pressed")=="true")
            t = pg.evaluate("document.body.innerText")
            if lang!="en": chk(f"{label} lang-{lang}: Cyrillic content", len(re.findall(r'[а-яәғқңөұүһіё]',t,re.I))>1500)
            else: chk(f"{label} lang-en: English content", "Education" in pg.inner_text('[data-section=education] h2'))
            chk(f"{label} lang-{lang}: title translated", pg.title()==pg.evaluate("window.I18N['%s']['meta.title']"%lang))
        ctx.close()
    # navigation links really scroll to their section (regression: anchors without id did nothing)
    ctx=b.new_context(viewport={"width":1280,"height":800}); pg = ctx.new_page(); block_mailto(pg); pg.goto(base); pg.wait_for_load_state("networkidle")
    okn=True; bad=[]
    for sec in SECTIONS[1:]:
        pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(150); pg.click(f'#nav a[href="#{sec}"]'); pg.wait_for_timeout(1400)
        top=pg.evaluate("document.querySelector('[data-section=%s]').getBoundingClientRect().top"%sec)
        atend=pg.evaluate('scrollY+innerHeight>=document.documentElement.scrollHeight-2')
        if not ((-5<=top<=200) or (atend and 0<top<800)): okn=False; bad.append((sec,round(top)))
    chk("desktop: every nav link scrolls its section into view", okn, str(bad))
    ctx.close()
    # form validation (desktop), all 3 languages
    ctx=b.new_context(viewport={"width":1280,"height":800}); pg = ctx.new_page(); block_mailto(pg); pg.goto(base)
    for lang in ["kk","ru","en"]:
        pg.click(f'[data-testid=lang-{lang}]'); safe_submit(pg)
        shown=[pg.locator(f'#{i}-error').is_visible() for i in ("name","email","message")]
        txt=pg.inner_text('#name-error'); exp=pg.evaluate("window.I18N['%s']['contact.err.name']"%lang)
        chk(f"form {lang}: 3 errors shown, translated", all(shown) and txt==exp, txt)
    pg.fill('#f-name','A'); pg.fill('#f-email','bad'); pg.fill('#f-message','short'); safe_submit(pg)
    chk("form: invalid values rejected", all(pg.locator(f'#{i}-error').is_visible() for i in ("name","email","message")) and pg.get_attribute('#f-email','aria-invalid')=="true")
    pg.fill('#f-name','Test Person'); pg.fill('#f-email','a@b.co'); pg.fill('#f-message','This is a valid test message.')
    pg.evaluate("window.__nav=null"); safe_submit(pg)
    chk("form: valid input shows success, no errors", pg.locator('#form-success').is_visible() and not pg.locator('#name-error').is_visible())
    # ?lang param and persistence
    pg.goto(base.rstrip('/')+"/?lang=kk"); chk("?lang=kk sets html lang", pg.evaluate("document.documentElement.lang")=="kk")
    pg.goto(base); chk("language persisted in localStorage", pg.evaluate("document.documentElement.lang")=="kk")
    # links
    ctx2=b.new_context(locale="ru-RU"); p2 = ctx2.new_page(); block_mailto(p2); p2.goto(base); chk("browser ru-RU default -> ru", p2.evaluate("document.documentElement.lang")=="ru")
    ctx3=b.new_context(locale="fr-FR"); p3 = ctx3.new_page(); block_mailto(p3); p3.goto(base); chk("browser fr-FR default -> en", p3.evaluate("document.documentElement.lang")=="en")
    hrefs=pg.evaluate("[...document.querySelectorAll('a[href^=http]')].map(a=>a.href)")
    chk("external links all https + noopener", all(h.startswith("https://") for h in hrefs) and pg.evaluate("[...document.querySelectorAll('a[target=_blank]')].every(a=>/noopener/.test(a.rel))"), str(len(hrefs)))
    b.close()
print(f"\n{sum(res)}/{len(res)} passed"); sys.exit(0 if all(res) else 1)
