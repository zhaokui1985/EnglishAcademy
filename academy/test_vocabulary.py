from pathlib import Path
from playwright.sync_api import sync_playwright

page_path = Path(__file__).resolve().parents[1] / '英语训练营' / '开始训练.html'
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto(page_path.as_uri())
    assert page.evaluate("""() => {
      const items=bank.filter(x=>x.t==='词汇运用')
      for(const x of items){
        d.run={ids:[x.id],i:0,n:0,first:0,pts:0}
        quiz()
        const options=()=>document.querySelectorAll('#question .option')
        if(options().length!==3||document.documentElement.scrollWidth>390)throw Error(x.q)
        if(x.context&&!document.body.innerText.includes(x.context))throw Error(x.q)
        const hint=[...document.querySelectorAll('button')].find(b=>b.textContent==='提示')
        hint.click()
        if(!document.body.innerText.includes(x.h))throw Error(x.id)
        options()[r.opts.findIndex(v=>v!==x.a)].click()
        if(r.right)throw Error(x.q)
        options()[r.opts.indexOf(x.a)].click()
        if(!r.right||!r.done||r.first)throw Error(x.q)
      }
      return items.length
    }""") == 64
    browser.close()
    print('PASS 64 vocabulary questions')
