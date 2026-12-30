from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
    p=pw.chromium.launch(executable_path='/usr/bin/chromium').new_page(viewport=dict(width=360,height=740))
    p.on('pageerror',lambda e: print(e))
    p.set_content(Path('assets/index.html').read_text())
    p.set_default_timeout(2000)
    def click(): p.locator('.primary').click()
    for count in [3,5,12]:
        p.evaluate(f'n={count};setup()')
        click()
        click()
        p.evaluate('cover()')
        assert 'Pass to' in p.inner_text('main')
        for _ in range(count):
            click()
            click()
        click()
        for j in range(count):
            click()
            p.get_by_text('Player '+str((j+1)%count+1),exact=True).click()
        assert 'Tie!' in p.inner_text('main')
        click()
        click()
        odd=p.evaluate('odd')
        target=odd if count!=3 else (odd+1)%count
        for j in range(count):
            click()
            k=target if j!=target else (j+1)%count
            p.get_by_text('Player '+str(k+1),exact=True).click()
        assert ('Group wins' if count!=3 else 'Odd player wins') in p.inner_text('main')
        print(count,'passed')
