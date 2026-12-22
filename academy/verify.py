from playwright.sync_api import sync_playwright
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
out=root/'英语训练营'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    errors=[]
    def page(path):
        p=b.new_page(viewport={'width':390,'height':844})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_default_timeout(5000)
        p.goto(path.as_uri())
        return p
    trainer=page(out/'开始训练.html')
    trainer.on('dialog',lambda a:a.accept())
    print('cues',trainer.evaluate("""()=>{
    for(const x of bank){
      d.run={ids:[x.id],i:0,n:0,first:0,pts:0};quiz()
      if(document.querySelector('.redClue'))throw Error('early')
      answer('wrong test')
      if(!document.querySelector('h3 .redClue'))throw Error(x.q)
    }
    return bank.length}"""))
    codes=trainer.evaluate("""()=>{
      d.points=80000;shop('全部')
      for(let i=0;i<40;i++)buy(i)
      return d.codes.map(x=>x.code)
    }""")
    assert len(codes)==40
    old=page(root/'Adventure-V22.html')
    old.evaluate("Object.assign(saved,{nickname:'云朵',xp:120,look:[0,0,0,0,0],gold:63});put(makeRelic(0,2,1));save();backupMenu()")
    def download(p,btn):
        with p.expect_download() as info:p.get_by_text(btn,exact=True).click()
        return info.value.path()
    legacy=download(old,'导出角色文件')
    def migrate(p,path,n):
        p.on('dialog',lambda a:a.accept())
        p.evaluate("portableMenu()")
        with p.expect_file_chooser() as file:p.get_by_text('读取文件',exact=True).click()
        file.value.set_files(path)
        p.get_by_text('档位 '+str(n)+' ·').click()
        p.wait_for_url('**slot='+str(n))
        p.wait_for_function("typeof saved==='object' && saved.nickname==='云朵'")
    game=page(out/'冒险联动版.html')
    migrate(game,legacy,2)
    assert game.evaluate("saved.gold===63 && saved.gearRecords.length===1")
    game.evaluate("""()=>{
      academyCloset();fittingRoom()
      const click=name=>Array.from(document.querySelectorAll('#panel button')).find(b=>b.textContent===name).click()
      click('智慧全套')
      document.querySelector('[data-color="5"]').click()
      if(saved.dyes?.[1])throw Error('dye persisted before save')
      if(academySuit()||document.querySelector('#panel').textContent.includes('保存搭配'))throw Error('preview')
      click('对比原装');click('查看试穿');click('取消')
    }""")
    game.evaluate("""async codes=>{
      window.prompt=()=>codes.shift();window.alert=s=>window.lastMessage=s
      while(codes.length){await academyRedeem();if(window.lastMessage!=='领取成功！')throw Error(window.lastMessage)}
      academyCloset()
    }""",codes[:])
    assert game.evaluate('saved.academyUsed.length')==40
    game.evaluate("""()=>{
     for(const name of ['试衣间','智慧全套','保存搭配','天使之翼','橘子猫','星空光环','树屋']){
       if(name==='保存搭配')document.querySelector('[data-color="5"]').click()
       Array.from(document.querySelectorAll('#panel button')).find(b=>b.textContent.includes(name)).click()
     }
     if(academySuit()!==2)throw Error('set')
     for(let i=0;i<6;i++){saved.job=i;courier(0.2);renderPortrait(i);characterSheet();tickFaces(1);equippedView()}
     academyCloset()
    }""")
    game.locator('#portrait').screenshot(path=str(root/'academy/kit.png'))
    game.evaluate('portableMenu()')
    data=download(game,'导出当前角色')
    copy=page(out/'冒险联动版.html')
    migrate(copy,data,3)
    assert copy.evaluate('saved.academyUsed.length===40&&academySuit()===2&&saved.job===5&&saved.dyes[1]===5')
    copy.evaluate("""()=>{
      academyCloset();saved.styleKit={};saved.worn.fill(null);saved.dyes=null
      for(let j=0;j<6;j++){
        saved.job=j
        const frames=new Set()
        for(let g=0;g<7;g++){
          for(let part=0;part<3;part++){
            const id=makeRelic(j,part,g,g===4?6:0)
            saved.worn[items[id].positions[0]]=id
          }
          renderPortrait()
          frames.add($('portrait').toDataURL())
          for(const skill of [false,true]){
            heroAction={job:j,skill,start:performance.now()-150,x:px+70,y:py}
            courier(.5)
          }
        }
        if(frames.size!==7)throw Error('quality variants '+j)
      }
    }""")
    copy.evaluate("async code=>{window.prompt=()=>code;window.alert=s=>window.lastMessage=s;await academyRedeem()}",codes[0])
    print(copy.evaluate('window.lastMessage'))
    game.evaluate("""()=>{
      saved.job=0;saved.gold=5000;saved.styleKit={};saved.worn.fill(null);saved.skillRanks=null
      const p=gearProfile()
      if(!p.mods||!Array.isArray(p.mods.bonuses))throw Error('mods')
      if(mastery(1).attack!==true)throw Error('offensive mastery')
      if(mastery(0).text.indexOf('位移')<0)throw Error('dash text')
      const cd=mastery(1).cooldown,raise=()=>{saved.gold=5000;raiseSkill(1)}
      raise()
      if(skillRank(1)!==2||mastery(1).cooldown>=cd||mastery(1).damage<=mastery(1,gearProfile(),false,1).damage)throw Error('rank')
      saved.gold=0;const before=skillRank(1);raiseSkill(1);if(skillRank(1)!==before)throw Error('cost')
      const id=makeRelic(0,2,4,6);saved.worn[items[id].positions[0]]=id
      if(!skillAffix(items[id]))throw Error('affix')
      if(!items[id].name||items[id].name.indexOf('传说')<0)throw Error('legend name')
      const withLegend=gearProfile()
      if(!withLegend.mods.legend||withLegend.mods.legend!==true)throw Error('legend mod')
      if(mastery(0,withLegend).reach!==classReach(0,0)+withLegend.range)throw Error('reach')
      if(mastery(1,withLegend).damage<=mastery(1,p).damage)throw Error('legend damage')
      if(skillComparison(p,withLegend)==='')throw Error('skill comparison')
      if(!affixText(items[id]).includes('技能'))throw Error('affix text')
      if(!novaStats().radius||novaStats().radius<240)throw Error('nova radius')
    }""")
    game.evaluate("""()=>{
      // Exercise classic combat paths across all classes and skill kinds.
      if(!$('shade').hidden)closePanel()
      saved.gold=0;saved.styleKit={};saved.worn.fill(null);saved.skillRanks=null
      for(let j=0;j<6;j++){
        saved.job=j
        for(let id=0;id<8;id++){
          if(id>=4&&!Number.isInteger(id))continue
          const m=mastery(id)
          if(!m.text||typeof m.cooldown!=='number'||typeof m.reach!=='number')throw Error('mastery '+j+'-'+id)
        }
      }
      // Offensive strike with a legend weapon and stun.
      saved.job=0;saved.worn[2]=makeRelic(0,2,4,6)
      const hp=foes[0].hp
      dealBlow(0,1)
      if(!(foes[0].hp<hp))throw Error('no damage')
      if(foes[0].stun<=0)throw Error('no stun from legend warrior')
      foes[0].stun=0
      // Non-offensive skill casting (dash and buff) must not crash.
      if(!$('shade').hidden)closePanel()
      saved.job=4;saved.worn.fill(null)
      cast(0);cast(1)
      if(!timers[4][0]||!timers[4][1])throw Error('cast cooldown')
      // skillPanel renders for every skill of every class.
      for(let j=0;j<6;j++){saved.job=j;for(let id=0;id<8;id++)if(!skillPanel(id).includes('技能'))throw Error('panel '+j+'-'+id)}
    }""")
    assert not errors,errors
    print('V22 to slot2 to slot3 OK')
    b.close()