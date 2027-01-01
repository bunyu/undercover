from playwright.sync_api import sync_playwright
from zipfile import ZipFile

with ZipFile('OddEcho.apk') as apk:
    html = apk.read('assets/index.html').decode().replace('src="words.js">', '>'+apk.read('assets/words.js').decode())
with sync_playwright() as pw:
    p=pw.chromium.launch(executable_path='/usr/bin/chromium').new_page(viewport=dict(width=360,height=740))
    errors=[]
    p.on('pageerror',lambda e: errors.append(e))
    p.route('https://game.test/**',lambda route:route.fulfill(content_type='text/html',body=html))
    p.goto('https://game.test/')
    p.set_default_timeout(2000)
    ev=p.evaluate
    assert ev('lang===0 && t.rules==="Règles" && labels.length===keys.length')
    assert ev('''[0,1,2].every(l=>deck(0,l).length===[196,664,1673][l] &&
        packs.every((_,j)=>
        deck(j+1,l).every(row=>row.length===3 && row.every((pair,k)=>{
          const a=pair.split('/')
          return a.length===2 && a.every(x=>x.trim() && !x.includes("undefined") && matches(x,x,k)) && !matches(a[0],a[1],k) && !matches(a[1],a[0],k)
        }))))''')
    assert ev('packs.length===39')
    for guess, target, lang in [
        ('dessiner des chevaux','Dessiner un cheval',0),('draw horses','Draw a horse',2),
        (' CHEVAUX ','Cheval',0),('JEUX DECONSTRUCTION','Jeu de construction',0),
        ('ECOLES','École',0),('panneaux solaires','Panneau solaire',0),
        ('ca chep','Cá chép',1),('những con mèo','Con mèo',1),
        ('computer mice','Computer mouse',2),('BERRY','Berry',2),
        ('boots','Boots',2),('boot','Boots',2),('CHERRIES','Cherry',2)]:
        assert ev('a=>matches(...a)',[guess,target,lang]),guess
    assert ev('!matches("catfish","cat",2) && !matches("car","Carsick",2)')
    ev("n=5;recommend();under=1;setup()")
    p.select_option("#white","2")
    assert p.locator(".primary").is_disabled()
    p.select_option("#white","1")
    assert ev('white===1 && under===1')
    assert ev('''Array.from({length:10},(_,i)=>i+3).every(size=>{
      n=size;recommend();start()
      return count(2)===white && count(1)+count(2)===under && count(0)>n/2
    })''')
    def click(): ev("document.querySelector('.primary').click()")
    def vote(role):
        click()
        ev('role=>app.querySelectorAll("button")[alive.findIndex(k=>roles[k]===role)].click()',role)
        click()
    for language in range(3):
        ev('n=12;recommend()')
        p.select_option('#language',index=language)
        p.select_option('#difficulty',index=language)
        p.select_option('#pack',index=3)
        p.click('#nav')
        click()
        assert ev('document.body.scrollWidth<=360')
        click()
        assert ev('deck(3,lang).some(r=>r[lang].split("/").includes(words[0]))')
        click()
        ev('cover()')
        assert ev('!privateView')
        for _ in range(12):
            click()
            assert ev('roles[i]===2 ? !document.querySelector(".card h1") : document.querySelector(".card h1").textContent===words[roles[i]]')
            click()
        assert ev('roles[speaker]!==2')
        click()
        click()
        assert ev('round===2 && alive.length===12')
        vote(2)
        click()
        assert ev('app.lastElementChild.disabled')
        p.fill('#answer','xyz')
        click()
        assert ev('count(2)===1 && app.innerText.includes(t.wrong)')
        click()
        vote(2)
        click()
        ev('cover()')
        assert ev('!document.querySelector("#answer")')
        click()
        p.fill('#answer',ev('forms(words[0],lang).pop().toUpperCase().split("").join(" ")'))
        click()
        assert ev('app.innerText.includes(t.correct)')
        for target in [0,1]:
            ev('n=7;recommend();start();nextRound()')
            for j in range(3 if target else 4):
                vote(2 if j==0 else target)
                if j==0:
                    click()
                    p.fill('#answer','xyz')
                    click()
                if j<(2 if target else 3):click()
            assert ev('app.innerText.includes('+('t.groupWins' if target else 't.oddWins')+')')
        print(language,'passed')
    assert not errors,errors
    for language in range(3):
        assert ev('k=>new Set([0,1,2].flatMap(l=>deck(0,l).flatMap(r=>r[k].toLowerCase().split("/")))).size',language)==5066
        for width,height in [(320,568),(360,740),(740,360)]:
            p.set_viewport_size(dict(width=width,height=height))
            ev('k=>{lang=k;category=18;level=2;bag=[];n=12;recommend()}',language)
            for page in ['setup','results']:
                if page=='results':
                    ev('start();finish(t.groupWins,t.out)')
                ev('window.scrollTo(0,document.documentElement.scrollHeight)')
                assert ev('''()=>{
                    const b=app.lastElementChild,r=b.getBoundingClientRect()
                    return r.bottom<=innerHeight-72 && r.top>=0 && r.left>=0 && r.right<=innerWidth &&
                    document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)===b
                }'''),(language,width,page)
    assert not errors,errors
    print('Library and bottom controls passed')
    for language in range(3):
        ev('k=>{lang=k;setup()}',language)
        assert ev('handleBack()') is False
        assert ev('rules();handleBack() && !handleBack()')
        assert ev('start();reveal();handleBack() && !privateView && !!document.querySelector("dialog[open]")')
        assert ev('handleBack() && live && !document.querySelector("dialog[open]")')
        ev('handleBack();document.querySelector("dialog[open]").lastElementChild.click()')
        assert ev('!live && !handleBack()')
        assert ev('start();finish(t.groupWins,t.out);handleBack() && !handleBack()')
    assert not errors,errors
    print('Back navigation passed')
    assert ev('''()=>{
      for(n=3;n<=12;n++){
        under=white=-1
        const options=combinations()
        if(options.length!==Math.floor((n-1)/2)*(Math.floor((n-1)/2)+3)/2)return false
        for(const [u,w] of options){
          under=u;white=w;start()
          if(count(0)*2<=n||count(1)!==u-w||count(2)!==w||u+w===0)return false
        }
      }
      return true
    }''')
    for language in range(3):
        ev('k=>{lang=k;n=7;names=[];recommend()}',language)
        p.select_option('#under','2')
        p.select_option('#white','3')
        assert p.locator('.primary').is_disabled()
        p.select_option('#white','0')
        p.select_option("#under","3")
        click()
        assert ev('count(1)===3 && count(2)===0')
        ev('nextRound();resolveVote(roles.indexOf(1))')
        assert ev('live')
        ev('resolveVote(roles.indexOf(0))')
        assert ev("live");ev("resolveVote(alive.find(k=>roles[k]===0));resolveVote(alive.find(k=>roles[k]===0))")
        assert ev('!live && app.innerText.includes(t.oddWins)')
        ev('setup()')
        p.select_option('#under','-1')
        p.select_option("#white","-1")
        click()
        p.fill('#turnName','Élodie')
        click()
        click()
        p.fill('#turnName','ÉLODIE')
        click()
        assert ev('!privateView && document.querySelector("#nameError").textContent===t.duplicate')
        p.fill('#turnName','Tuấn')
        click()
        assert ev('teams[playOrder[1]]==="Tuấn" && teams[playOrder[0]]==="Élodie"')
        ev('nextRound();selection()')
        assert ev('app.innerText.includes("Tuấn")')
        ev('finish(t.groupWins,t.out)')
        click()
        assert ev('under===-1 && white===-1 && count(0)>0 && count(0)<n && teams.includes("Tuấn")')
        assert ev('''()=>{
          for(const [u,w] of [[-1,2],[2,-1],[-1,-1]]){
            under=u;white=w
            for(let j=0;j<20;j++){
              start()
              if(!count(0)||count(0)===n||(u>=0&&count(1)+count(2)!==u)||(w>=0&&count(2)!==w))return false
            }
          }
          return true
        }''')
    assert not errors,errors
    print('Custom roles, random draws and turn names passed')
    for language in range(3):
        ev('k=>{lang=k;n=5;under=2;white=1;scores=[];names=["Minh","Ana","Zoé","Lin","Sam"];setup()}',language)
        click()
        assert ev('count(0)===3 && count(1)===1 && count(2)===1')
        ev('roles=[0,1,2,0,0];nextRound();resolveVote(0)')
        assert ev("live && count(0)===2")
        ev("nextRound();resolveVote(3)")
        assert ev('JSON.stringify(scores)==="[0,1,3,0,0]" && document.querySelector(".standing").textContent.includes("Zoé")')
        click()
        ev('roles=[0,1,2,0,0];nextRound();resolveVote(2);guessScreen()')
        p.fill('#answer',ev('words[0]'))
        click()
        assert ev('JSON.stringify(scores)==="[0,1,6,0,0]"')
        click()
        ev('roles=[0,1,2,0,0];nextRound();resolveVote(2);guessScreen()')
        p.fill('#answer','xyz')
        click()
        assert ev('live && scores[2]===6')
        ev('nextRound();resolveVote(1)')
        assert ev('JSON.stringify(scores)==="[1,1,6,1,1]"')
        ev('setup()')
        p.click('#standings summary')
        p.once('dialog',lambda d:d.dismiss())
        p.click('#resetScores')
        assert ev('scores[2]===6')
        p.once('dialog',lambda d:d.accept())
        p.click('#resetScores')
        assert ev('scores.length===0 && names[2]==="Zoé"')
    assert not errors,errors
    print('Team wins, ranking, replay, cancel and reset passed')
    ev('start();roles=[0,1,2,0,0];nextRound();resolveVote(0);nextRound();resolveVote(3)')
    p.reload()
    assert ev('scores[2]===3 && names[2]==="Zoé"')
    print('Local persistence passed')
    assert ev('''()=>{
      for(let size=3;size<=12;size++){
        n=size;under=white=-1
        for(let game=0;game<40;game++){
          const previous=playOrder.join()
          start()
          if(previous===playOrder.join()||new Set(playOrder).size!==n||count(0)*2<=n)return false
          for(const k of playOrder){
            if(i!==k||document.querySelector('#turnName').value!==(names[k]||''))return false
            reveal();app.lastElementChild.click()
          }
          if(roles[speaker]===2||alive.join()!==playOrder.join())return false
          if([...app.querySelectorAll('li')].some((li,j)=>li.textContent!==teams[playOrder[j]]))return false
        }
      }
      return true
    }''')
    ev('n=9;under=4;white=0;start();nextRound();for(let j=0;j<3;j++)resolveVote(alive.find(k=>roles[k]===0))')
    assert ev('live && count(0)===2 && count(1)===4')
    ev('nextRound();resolveVote(alive.find(k=>roles[k]===0))')
    assert ev('!live && count(0)===1 && app.innerText.includes(t.oddWins)')
    assert not errors,errors
    print('Shuffled order and last civilian passed')
    for language in range(3):
        ev('k=>{lang=k;n=8;under=white=-1;category=0;level=0;bag=[];setup()}',language)
        assert ev('document.querySelector("#under").lastElementChild.value==="3"')
        assert ev('document.querySelector("#pack").options.length===19')
        assert ev('deck(0,0).every(pair=>!library.slice(18).some(rows=>rows.some(r=>r.pair===pair)))')
        ev('start();finish(t.groupWins,t.out)')
        pair=ev('currentPair[lang]')
        p.select_option('#rate','2')
        assert ev('!deck(0,0).includes(currentPair) && deck(0,2).includes(currentPair)')
        p.reload()
        assert ev('([k,name])=>deck(0,2,k).some(row=>row[k]===name)',[language,pair])
        ev('ratings={}; localStorage.removeItem("pairLevels")')
    assert not errors,errors
    print('Civilian majority and custom difficulty passed')
