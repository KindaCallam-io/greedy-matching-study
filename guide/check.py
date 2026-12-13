"""Test the offline tour with Python Playwright and a local Chromium installation."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import unquote, urlsplit
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    b=p.chromium.launch(headless=True,executable_path=os.getenv('CHROMIUM'))
    for width in (375,1060):
        page=b.new_page(viewport={'width':width,'height':855},offline=True)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda req: errors.append(req.url) if not req.url.startswith('file:') else None)
        page.goto((root/'explore.html').as_uri())
        assert page.locator('#entries .row').count()==19
        for a in page.locator('a').all():
            u=urlsplit(a.evaluate('a=>a.href'))
            assert u.scheme=='file' and Path(unquote(u.path)).is_file(),u
            if u.fragment: assert page.locator('#'+u.fragment).count()
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        if os.getenv('TOUR_PREVIEW'):
            page.screenshot(path=os.getenv('TOUR_PREVIEW')+f'/{width}.png')
        for i in range(4):
            page.click('#undo')
            choices=page.locator('#moves button')
            choices.nth(i).click()
            after=[j for j in range(4) if choices.nth(j).evaluate("e=>!e.disabled")]
            assert after==[[],[],[3],[2]][i],(i,after,page.inner_text("#state"),page.inner_html("#moves"),errors)
            if after:
                choices.nth(after[0]).click()
                assert 'perfect' in page.inner_text('#state')
        for m in range(32):
            page.click('#clear')
            for j in range(5):
                if m>>j&1: page.locator('#pick button').nth(j).click()
            assert ('Only ab' in page.inner_text('#hint'))==(m==6)
        page.click('#solve')
        assert '1 of 32' in page.inner_text('#hint')
        for cat,n in [('coNP-complete',11),('NP-complete',5),('Θ₂ᴾ-complete',3)]:
            page.select_option('#kind',cat)
            assert page.locator('#entries .row').count()==n
        page.fill('#find','either')
        assert page.locator('#entries .row').count()==1
        assert not errors,errors
        print(width,'all four starts, 32 masks, filters and offline links passed')
        page.close()
    b.close()
