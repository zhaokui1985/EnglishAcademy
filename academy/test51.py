from pathlib import Path
from playwright.sync_api import sync_playwright
import sys

root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge')
    p=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('dialog',lambda dialog:dialog.accept())
    p.set_default_timeout(4000)
    p.goto(sys.argv[1] if len(sys.argv)>1 else (root/'index.html').as_uri())
    assert not errors,errors
    assert 'V51' in p.title()
    p.get_by_text('查找题目 · 1,049 题',exact=True).click()
    p.fill('#query45','#12')
    assert p.locator('#results45 article').count()==1
    p.get_by_text('练这一题',exact=True).click()
    p.get_by_text('看考点',exact=True).click()
    p.get_by_text('看解题步骤',exact=True).click()
    assert '一群' in p.locator('.guide46').inner_text()
    p.evaluate("answer('friends')")
    assert p.evaluate('r.right')
    p.reload()
    assert p.evaluate('d.points>0&&d.run.done')
    p.get_by_text('🌱 选择题热身 · 最多3题',exact=True).click()
    assert p.evaluate('r.ids.length===3&&question().o.length>1')
    print(p.evaluate("""()=>{
     const old=[...retired51][0]
     const sample=JSON.parse(JSON.stringify(d))
     sample.log[old]={wrong:true};sample.run.ids.unshift(old)
     checkStudy(sample)
     if(!sample.log[old]||sample.run.ids.length!==3)throw Error('migration')
     for(const x of bank){
      const root=document.createElement('h3')
      root.innerHTML=en(x.q)
      mark46(root,x)
      const actual=Array.from(root.querySelectorAll('.redClue'),e=>e.textContent).join('')
      const expected=x.guide46[1].map(([a,b])=>x.q.slice(a,b)).join('')
      if(actual.replaceAll(' ','')!==expected.replaceAll(' ',''))throw Error(x.id)
     }
     home();review();shop();home()
     return bank.length
    }"""))
    assert not errors,errors
    b.close()
