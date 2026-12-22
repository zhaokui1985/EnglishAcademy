from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    errors = []
    def open_page(name):
        page = browser.new_page(viewport={'width': 844, 'height': 390})
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.add_init_script('window.requestAnimationFrame=()=>0;window.confirm=()=>true;window.alert=s=>window.notice=s')
        page.goto((root / name).as_uri())
        return page
    camp = open_page('英语训练营/开始训练.html')
    codes = camp.evaluate("""()=>{
      function attempt(i,miss=0,help=false){
        const x=bank[i]
        d.run={ids:[x.id],i:0,n:0,first:0,pts:0,help}
        quiz()
        for(let j=0;j<miss;j++)answer('wrong@@')
        if(miss<3)answer(x.a.split(' / ')[0])
        if(!!$('#praise')!==r.right)throw Error('praise')
        return r.gain
      }
      if(attempt(0)!==25||attempt(0)!==0)throw Error('replay')
      for(let i=1;i<20;i++)attempt(i)
      if(d.points!==800||day().solo!==20)throw Error('milestones')
      if(attempt(20,0,true)!==15||attempt(21,1)!==15||attempt(22,2)!==10||attempt(23,3)!==0)throw Error('help')
      for(let i=24;i<60;i++)attempt(i)
      if(day().earned!==1500||d.points!==1500)throw Error('cap')
      shop('天罚')
      if(!main.textContent.includes('天罚券 × 3'))throw Error('shop')
      for(const i of [40,41,42])buy(i)
      if(d.points!==1000||!limit(42)||checkStudy(d)!==d)throw Error('purchase')
      return d.codes.map(c=>c.code)
    }""")
    for name in ['Adventure-V25.html','英语训练营/冒险联动版.html']:
        game = open_page(name)
        game.evaluate("""async codes=>{
          const redeem=async code=>{window.prompt=()=>code;await redeemNova()}
          await redeem(codes[0]);await redeem(codes[0]);await redeem(codes[1])
          if(ticketCount()!==4)throw Error('balance '+ticketCount())
          if(typeof academyRedeem==='function'){
            const old=saved.gold,gems=saved.gems
            await redeem(codes[2])
            if(saved.gold!==old+200||saved.gems!==gems+10)throw Error('daily pack')
          }
        }""", codes)
        game.reload()
        game.evaluate("""()=>{
          if(ticketCount()!==4)throw Error('reload')
          saved.isles={};saved.job=1;saved.starReady=false;saved.starEnergy=32
          $('shade').hidden=true
          const b={pack:[],foes:[],shots:[],effects:[],time:0,delay:0}
          voyage={i:0,g:6,x:320,y:0,battle:b}
          releaseNova()
          if(ticketCount()!==4)throw Error('empty cast')
          const target={x:320,y:0,vault:true,hp:100,phases:1,phase:0,segment:100,combo:0}
          b.foes.push(target)
          releaseNova()
          if(target.hp!==21||ticketCount()!==3||saved.starEnergy!==32)throw Error('ticket cast')
          b.delay=0;target.hp=100;saved.starReady=true;saved.starEnergy=100
          releaseNova()
          if(target.hp!==21||ticketCount()!==3||saved.starEnergy!==0)throw Error('free priority')
          if(campBank.length!==876||campRows(5).length!==148||campRows(6).length!==728)throw Error('bank')
          for(const x of campBank){
            const card=campCard(x)
            if(card.options.filter(o=>o===card.answer).length!==1)throw Error(x.id)
          }
          for(const g of [5,6]){
            voyage.g=g
            const log=islandLog(g),enemy=huntChallenge(0)
            log.campNext=true
            guardianQuiz(enemy)
            const id=huntLog().pending[0].campId
            const row=campRows(g).find(x=>x.id===id)
            const answer=campCard(row).answer
            const btn=[...$('panel').querySelectorAll('[data-answer]')].find(el=>el.textContent===answer)
            btn.click()
            if(!log.campDone[id]||!$('campPraise')||log.campNext||!$('shade').hidden)throw Error('sync '+g)
          }
        }""")
    assert not errors, errors
    browser.close()
    print('PASS scoring, shop, redemption, nova use, sync and praise')
