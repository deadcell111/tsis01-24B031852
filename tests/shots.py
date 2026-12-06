import sys
from playwright.sync_api import sync_playwright
base=sys.argv[1]; out=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome")
    for w,h,lab in [(1280,800,"desktop"),(375,700,"mobile")]:
        ctx=b.new_context(viewport={"width":w,"height":h},locale="en-US"); pg=ctx.new_page(); pg.goto(base); pg.wait_for_load_state("networkidle")
        for lang in ["kk","ru","en"]:
            pg.click(f'[data-testid=lang-{lang}]'); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(400)
            pg.screenshot(path=f"{out}/site_{lab}_{lang}_top.png")
            pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible'))")
            pg.wait_for_timeout(1000); pg.screenshot(path=f"{out}/site_{lab}_{lang}_full.png", full_page=True)
        if lab=="mobile":
            pg.evaluate("window.scrollTo(0,0)"); pg.click('[data-testid=menu]'); pg.wait_for_timeout(300); pg.screenshot(path=f"{out}/site_mobile_menu_open.png")
        ctx.close()
    b.close()
