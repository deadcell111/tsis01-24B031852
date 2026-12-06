"""Acceptance tests mapped to requirements (docs/requirements.csv). Usage: python3 -I tests/ac_tests.py <url> <out.json>
Each test prints PASS/FAIL and the measured value; results are saved as JSON for docs/tests.csv."""
import sys, re, json, datetime
from playwright.sync_api import sync_playwright
base, out = sys.argv[1], sys.argv[2]
R = {}
def rec(tid, ok, actual): R[tid] = {"ok": bool(ok), "actual": str(actual)[:300]}; print("PASS" if ok else "FAIL", tid, str(actual)[:120])
SEC = ["intro","education","subjects","activities","projects","plans","contact","privacy"]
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
    ctx = b.new_context(viewport={"width":1280,"height":800}, locale="en-US"); pg = ctx.new_page(); block_mailto(pg); pg.goto(base); pg.wait_for_load_state("networkidle")
    # T-01 / AC-01
    pg.click('[data-testid=lang-ru]'); t = pg.inner_text('[data-section=intro]')
    rec("T-01", pg.evaluate("document.documentElement.lang")=="ru" and re.search("[а-я]{5,}", t) and "Software Engineering student" not in t, f"lang=ru; intro starts: {t[:50]!r}")
    # T-02 / AC-02
    ok=True; info=[]
    for l in ["kk","en"]:
        pg.click(f'[data-testid=lang-{l}]'); h=pg.inner_text('[data-section=education] h2'); info.append(f"{l}:{pg.evaluate('document.documentElement.lang')}:{h}")
        ok &= pg.evaluate("document.documentElement.lang")==l
    rec("T-02", ok and info[0].endswith("Білім") and info[1].endswith("Education"), info)
    # T-03 / AC-03
    pg.click('[data-testid=lang-kk]'); pg.reload(); pg.wait_for_load_state("networkidle")
    a=pg.evaluate("document.documentElement.lang"); pg.goto(base.rstrip('/')+'/?lang=ru'); c=pg.evaluate("document.documentElement.lang")
    rec("T-03", a=="kk" and c=="ru", f"after reload={a}; ?lang=ru -> {c}")
    # T-04 / AC-04
    ok=True; info=[]
    for l,exp in [("kk",["ҚБТУ","Бағдарламалық инженерия","13"]),("ru",["КБТУ","Программная инженерия","13"]),("en",["KBTU","Software Engineering","13"])]:
        pg.click(f'[data-testid=lang-{l}]'); t=pg.inner_text('[data-section=education]'); good=all(x in t for x in exp); ok&=good; info.append(f"{l}:{good}")
    rec("T-04", ok, info)
    # T-05 / AC-05
    pg.click('[data-testid=lang-en]'); links=pg.evaluate("[...document.querySelectorAll('[data-section=projects] a')].map(a=>[a.href,a.rel,a.target])")
    rec("T-05", len(links)==2 and all(h.startswith("https://github.com/deadcell111/") and "noopener" in r and t=="_blank" for h,r,t in links), links)
    # T-07 / AC-07 and T-13 privacy scan in all languages
    leaks=[]; 
    for l in ["kk","ru","en"]:
        pg.click(f'[data-testid=lang-{l}]'); t=pg.evaluate("document.body.innerText")
        for pat,name in [(r"\+?\d[\d\s().-]{8,}\d","phone-like"),(r"@[a-z0-9.-]+\.[a-z]{2,}","email address"),(r"(?i)\b(GPA|ул\.|улица|көше|street|ave\.?)\b","address/grade word")]:
            if re.search(pat,t): leaks.append(f"{l}:{name}")
    methods=pg.evaluate("[...document.querySelectorAll('[data-section=contact] a')].map(a=>a.href)")
    rec("T-07", not leaks and methods==["https://github.com/deadcell111","https://www.linkedin.com/in/talgat-kozhakhmetov-712a81364/"] and pg.locator('[data-section=contact] form').count()==1, f"leaks={leaks}; links={methods}")
    rec("T-13", not leaks, f"leaks={leaks} (kk, ru, en page text scanned for phone/email/address/grade words)")
    # T-08 / AC-08
    ok=True; info=[]
    for l in ["kk","ru","en"]:
        pg.click(f'[data-testid=lang-{l}]'); u0=pg.url; pg.fill('#f-name',''); pg.fill('#f-email','not-an-email'); pg.fill('#f-message','x'); safe_submit(pg)
        msgs=[pg.inner_text(f'#{i}-error') for i in ("name","email","message")]; exp=[pg.evaluate("window.I18N['%s']['contact.err.%s']"%(l,k)) for k in ("name","email","message")]
        good = msgs==exp and pg.url==u0 and not pg.locator('#form-success').is_visible(); ok&=good; info.append(f"{l}:{good}")
    rec("T-08", ok, info)
    # T-09 / AC-09
    pg.click('[data-testid=lang-en]'); pg.fill('#f-name','<b>Mallory</b>'); pg.fill('#f-email','a@b.co'); pg.fill('#f-message','<script>window.__pwn=1</script><img src=x onerror="window.__pwn=2">')
    safe_submit(pg); pg.wait_for_timeout(500)
    pwn=pg.evaluate("window.__pwn"); inj=pg.evaluate("document.querySelectorAll('main img, main script, main b').length")
    rec("T-09", pwn is None and inj==0, f"window.__pwn={pwn}; injected elements={inj}")
    # T-11 accessibility
    pg.goto(base); a11y=pg.evaluate("""({landmarks:['header','nav','main','footer'].every(t=>document.querySelector(t)), skip:!!document.querySelector('a.skip[href="#main"]'), h1:document.querySelectorAll('h1').length,
      labels:[...document.querySelectorAll('#contact-form input,#contact-form textarea')].every(i=>document.querySelector('label[for='+i.id+']')), imgs:[...document.images].every(i=>i.alt!==null && i.hasAttribute('alt')), lang:document.documentElement.lang.length==2})""")
    rec("T-11", all(v is True or v==1 for v in a11y.values()), a11y)
    # T-10 no h-scroll at several widths, T-14 weight, T-16 scroll kept
    ws={}; 
    for w in (320,375,768,1440):
        c2=b.new_context(viewport={"width":w,"height":800}); q = c2.new_page(); block_mailto(q); q.goto(base); q.wait_for_load_state("networkidle"); ws[w]=q.evaluate("document.documentElement.scrollWidth<=window.innerWidth"); c2.close()
    rec("T-10", all(ws.values()), ws)
    sizes=[]; c3=b.new_context(); q = c3.new_page(); block_mailto(q); q.on("response", lambda r: sizes.append((r.url, len(r.body()) if r.ok else 0))); q.goto(base); q.wait_for_load_state("networkidle")
    tot=sum(s for _,s in sizes); rec("T-14", tot<1_000_000 and all(u.startswith("https://") for u,_ in sizes), f"{tot} bytes in {len(sizes)} responses (all https)"); c3.close()
    pg.set_viewport_size({"width":1280,"height":800}); pg.evaluate("window.scrollTo(0, document.querySelector('[data-section=plans]').offsetTop)"); y0=pg.evaluate("Math.round(scrollY)"); pg.click('[data-testid=lang-ru]'); y1=pg.evaluate("Math.round(scrollY)")
    rec("T-16", abs(y1-y0)<=2 and y0>500, f"scrollY before={y0} after={y1}")
    # T-15 keys parity
    par=pg.evaluate("(()=>{const k=l=>Object.keys(I18N[l]).sort().join();return [k('kk')==k('en'),k('ru')==k('en'),Object.keys(I18N.en).length]})()")
    rec("T-15", par[0] and par[1], f"kk=en keys:{par[0]}, ru=en keys:{par[1]}, count={par[2]}")
    # T-06 mobile menu
    c4=b.new_context(viewport={"width":375,"height":700}); m = c4.new_page(); block_mailto(m); m.goto(base); m.wait_for_load_state("networkidle")
    hid=not m.locator('#nav').is_visible(); m.click('[data-testid=menu]'); vis=m.locator('#nav a').count(); allv=all(m.locator(f'#nav a[href="#{s}"]').is_visible() for s in SEC)
    m.click('#nav a[href="#privacy"]'); closed=not m.locator('#nav').is_visible()
    rec("T-06", hid and allv and vis==8 and closed and m.evaluate("document.documentElement.scrollWidth<=innerWidth"), f"nav hidden first={hid}; 8 links visible after open={allv}; closes after click={closed}"); c4.close()
    # T-12 security: https only + no dangerous sinks in served JS
    src=pg.evaluate("fetch('js/app.js').then(r=>r.text())"); sinks=re.findall(r"innerHTML|outerHTML|eval\(|document\.write",src)
    rec("T-12", base.startswith("https://") and not sinks, f"https={base.startswith('https://')}; dangerous sinks in app.js={sinks}")
    b.close()
json.dump({"date":datetime.date.today().isoformat(),"url":base,"results":R}, open(out,"w"), indent=1)
print(f"\n{sum(v['ok'] for v in R.values())}/{len(R)} passed"); sys.exit(0 if all(v['ok'] for v in R.values()) else 1)
