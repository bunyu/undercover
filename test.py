from playwright.sync_api import sync_playwright
from zipfile import ZipFile

with ZipFile('OddEcho.apk') as apk:
    html = apk.read('assets/index.html').decode().replace('src="words.js">', '>'+apk.read('assets/words.js').decode())
with sync_playwright() as pw:
    p=pw.chromium.launch(executable_path='/usr/bin/chromium').new_page(viewport=dict(width=360,height=740))
    errors=[]
    p.on('pageerror',lambda e: errors.append(e))
    p.set_content(html)
    p.set_default_timeout(2000)
    ev=p.evaluate
    assert ev('lang===0 && t.rules==="Règles" && labels.length===keys.length')
    assert ev('packs.length===6 && packs.every(a=>a.length===21 && a.slice(1).every(row=>row.length===3 && row.every(pair=>pair.split("/").length===2)))')
    def click(): ev("document.querySelector('.primary').click()")
    for language,count in enumerate([5,12,3]):
        ev(f'n={count};setup()')
        p.select_option('#language',index=language)
        p.click('#nav')
        click()
        p.click('summary')
        p.locator('input').first.fill('Élodie')
        p.locator('input').nth(1).fill('Tuấn')
        p.select_option('#pack',index=3)
        click()
        assert ev('packs[2].some(r=>r[lang].split("/").includes(words[0]))')
        click()
        ev('cover()')
        assert ev('!privateView && app.innerText.includes("Élodie")')
        for _ in range(count):
            click()
            assert ev('app.innerText.includes(words[+(i===odd)])')
            click()
        click()
        click()
        assert ev('round===2 && alive.length===n')
        click()
        ev('app.querySelector("button").click();app.lastElementChild.click()')
        assert ev('alive.length===n')
        while True:
            ev('app.querySelectorAll("button")[alive.indexOf(n===5 ? odd : alive.find(k=>k!==odd))].click()')
            click()
            if ev('alive.length===2||!alive.includes(odd)'):break
            click()
            click()
        assert ev('app.innerText.includes(n===5?t.groupWins:t.oddWins)')
        assert ev('document.body.scrollWidth<=360')
        ev('app.lastElementChild.click()')
        print(language,count,'passed')
    assert not errors,errors
