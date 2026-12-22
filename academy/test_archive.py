from pathlib import Path
from playwright.sync_api import sync_playwright

url=(Path(__file__).resolve().parents[1]/'英语训练营/开始训练.html').as_uri()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    errors=[]
    def device():
        p=browser.new_page(viewport={'width':390,'height':844})
        p.set_default_timeout(4000)
        p.on('dialog',lambda dialog:dialog.accept())
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(url)
        return p
    a,b=device(),device()
    a.evaluate("""()=>{
      d.goal=5;day().earned=d.points=100;buy(0);d.wish=3
      start(current());answer('incorrect');lookup('bought');pop.close()
    }""")
    a.get_by_text('学习档案',exact=True).click()
    with a.expect_download() as dl:
        a.get_by_text('导出学习档案',exact=True).click()
    def load(button):
        b.get_by_text('学习档案',exact=True).click()
        b.locator('#studyFile').set_input_files(dl.value.path())
        b.locator(button).click()
    b.evaluate("lookup('went');pop.close()")
    load('#replaceStudy')
    b.reload()
    assert b.evaluate('JSON.stringify(d)')==a.evaluate('JSON.stringify(d)')
    b.get_by_text('继续上次训练').click()
    assert b.evaluate('r.n===1&&log(question()).errors===1')
    b.evaluate('archiveMenu()')
    b.locator('#undoStudy').click()
    b.locator('#replaceStudy').click()
    assert b.evaluate('d.v.went===1&&!d.v.bought')
    for _ in range(2):
        load('#mergeStudy')
        assert b.evaluate('d.v.went===1&&d.v.bought===1&&d.codes.length===1&&d.points===50')
    b.evaluate("""()=>{
      for(const x of bank){
        d.run={ids:[x.id],i:0,n:0,first:0,pts:0};quiz();checkStudy(d)
      }
      const bad=JSON.parse(JSON.stringify(d));bad.v['<img>']=1
      try{checkStudy(bad)}catch{return}
      throw Error('invalid file accepted')
    }""")
    assert not errors,errors
    print('Export, restore, resume, undo, repeated merge and validation OK')
