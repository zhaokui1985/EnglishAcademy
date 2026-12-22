from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'英语训练营'
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    page=browser.new_page(viewport={'width':390,'height':844})
    page.set_default_timeout(3000)
    page.on('pageerror',lambda e:print('ERROR',e))
    page.goto((root/'开始训练.html').as_uri())
    print(page.locator('main').inner_text()[:150])
    page.locator('.tile').first.click()
    page.evaluate('lookup("kitchen");pop.close()')
    for n in range(3):page.evaluate('answer("xxx")')
    assert page.locator('#previous').count()
    page.reload()
    page.evaluate('quiz();next()')
    page.evaluate('for(let x of bank){d.run={ids:[x.id],i:0,n:0,first:0,pts:0};quiz();answer(x.a.split(" / ")[0]);if(!r.right)throw Error(x.id)}')
    page.on('dialog',lambda x:x.accept())
    page.evaluate('shop();buy(0)')
    token=page.evaluate('d.codes[0].code')
    game=browser.new_page()
    game.on('pageerror',lambda e:print('ERROR',e))
    game.goto((root/'冒险联动版.html').as_uri())
    game.evaluate('t=>{window.prompt=()=>t;window.confirm=()=>true;window.alert=s=>window.note=s}',token)
    print(game.evaluate('typeof academyRedeem'))
    for n in range(2):
        game.evaluate('academyRedeem()')
        print(game.evaluate('[window.note,JSON.parse(localStorage.groveV5).gold]'))
    browser.close()
