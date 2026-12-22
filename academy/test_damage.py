from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    for path in ['Adventure-V25.html', '英语训练营/冒险联动版.html']:
        page = browser.new_page()
        page.add_init_script('window.requestAnimationFrame=()=>0')
        page.goto((root/path).as_uri())
        print(path, page.evaluate("""() => {
          $('shade').hidden=true
          saved.xp=300;saved.isles={}
          Math.random=()=>.99
          let count=0
          for(let j=0;j<6;j++){
            saved.job=j
            for(let id=0;id<8;id++){
              const [name,,,,kind]=abilities()[id]
              const drone=j===5&&id===0
              const attack=drone||['strike','aoe','ulti'].includes(kind)||j===0&&kind==='dash'
              const check=(ok,where)=>{if(!ok)throw Error(name+' '+where)}
              const verifyFollowUp=(a,enemy)=>{
                const state=a?a.battle:foes
                if(signatures[j].id!==id)return
                check(state.signature,'missing follow-up')
                if(j===4)check(!(a?state.shots:shots).length,'projectile clear')
                if(a)a.x=j===5||j===1?1550:650
                else px=j===5||j===1?1550:650
                life=maxHP()-3
                const t=state.signature.wait
                $('shade').hidden=false;tickSignature(a,.1);$('shade').hidden=true
                check(state.signature.wait===t,'paused during quiz')
                let hits=0
                for(let n=0;n<62;n++){
                  const hp=enemy.hp
                  tickSignature(a,.1)
                  drawSignature(state)
                  if(enemy.hp<hp)hits++
                }
                check(!state.signature,'expiry')
                check(j===4?life===maxHP():hits===[2,4,2,4,0,5][j],'follow-ups '+hits)
              }
              saved.bars[j]=[id,...[0,1,2,3].filter(x=>x!==id).slice(0,3)]
              voyage=null;px=650;py=0;facing=1;active=swing=combatBoost=0;casts=[]
              resetScouts()
              for(let k=0;k<2;k++){
                foes[k].hp=10000;scouts[k].x=px+40+k*20
              }
              timers[j][id]=0
              const interrupt=id===5&&[0,1,5].includes(j)
              if(interrupt)foes[0].wind=foes[1].wind=.5
              if(j===4&&id===6)shots.push({})
              if(j===3&&id===5){scouts[0].x=800;scouts[1].x=830}
              cast(0)
              if(j===3&&id===5)check(px===754,'classic blink')
              if(attack&&!drone&&kind!=='dash')px+=900
              for(let n=0;n<20;n++){skillTick(.033);resolveStrike()}
              check(timers[j][id]>0,'classic cooldown')
              check((foes[0].hp<10000)===attack,'classic damage '+foes[0].hp)
              verifyFollowUp(null,foes[0])
              if(interrupt){
                check(foes.slice(0,2).every(f=>!f.wind&&f.stun===(j===1?3:2)),'area interrupt')
                for(let n=0;n<32;n++)tickCombat(.1)
                check(foes.slice(0,2).every(f=>!f.stun),'interrupt expiry')
              }
              if(j===3&&id===4){
                const hp=foes[0].hp
                for(let n=0;n<40;n++)tickCombat(.1)
                check(hp-foes[0].hp===3*Math.round((10000-hp)/4)&&!foes[0].poison,'classic poison')
              }
              if(j<2&&id===4){
                dealBlow(0,-1)
                const boosted=numbers.at(-1).amount
                skillTick(20);dealBlow(0,-1)
                check(!combatBoost&&numbers.at(-1).amount<boosted,'boost expires')
              }
              if(j===0&&id===1){
                for(let n=2;n<=15;n++){
                  dealBlow(0,-1)
                  check(numbers.at(-1).crit===(n%3===0),'crit '+n)
                }
              }
              if(drone){
                const first=foes[0].hp
                tickClassicDrone(1)
                check(foes[0].hp<first,'classic repeat')
                px+=900
                const after=foes[0].hp
                tickClassicDrone(1)
                check(foes[0].hp===after,'classic range')
                px-=900;skillTick(20);tickClassicDrone(1)
                check(foes[0].hp===after,'classic expiry')
              }
              if(['aoe','ulti'].includes(kind)||attack&&kind==='dash')check(foes[1].hp<10000,'splash')
              const mob={x:690,home:690,base:0,y:0,hp:10000,type:{armor:0}}
              voyage={g:6,i:0,x:650,y:0,dir:1,battle:{time:1,delay:0,skill:0,grace:0,pack:[mob],foes:[],effects:[],shots:[]}}
              if(j===4&&id===6)voyage.battle.shots.push({})
              if(j===3&&id===5)mob.x=mob.home=800
              skyAttack(0)
              if(j===3&&id===5)check(voyage.x===754,'island blink')
              check(voyage.battle.cd[0]>0,'island cooldown')
              check((mob.hp<10000)===attack,'island damage '+mob.hp)
              verifyFollowUp(voyage,mob)
              if(j===3&&id===4){
                const hp=mob.hp
                for(let n=0;n<40;n++)tickIslandPoison(voyage,.1)
                check(hp-mob.hp===3*Math.round((10000-hp)/4)&&!mob.poison,'island poison')
              }
              if(drone){
                const b=voyage.battle,first=mob.hp
                b.time++;tickSkyDrone(voyage,1)
                check(mob.hp<first,'island repeat')
                mob.dead=true
                const boss={...mob,dead:false,vault:true,phases:1,phase:0,combo:0,segment:10000}
                b.foes=[boss];b.time++;tickSkyDrone(voyage,1)
                check(boss.hp<mob.hp,'guardian damage')
                const after=boss.hp
                b.time=b.drone.until;tickSkyDrone(voyage,1)
                check(boss.hp===after&&!b.drone,'island expiry')
              }
              count++
            }
          }
          saved.job=5;saved.bars[5]=[0,1,2,3]
          voyage=null;px=650;py=0;swing=active=0;casts=[];resetScouts()
          timers[5].fill(0)
          for(let i=0;i<2;i++){scouts[i].x=1600;foes[i].hp=10000}
          cast(1)
          for(let n=0;n<20;n++){skillTick(.033);resolveStrike()}
          scouts[0].x=680;px=1550;cast(0)
          tickSignature(null,1.5)
          if(foes.signature?.x!==650||foes.some((f,i)=>i<2&&f.hp===10000))throw Error('classic turret/drone')
          const b={time:1,delay:0,skill:0,grace:0,pack:[],foes:[],effects:[],shots:[]}
          voyage={g:6,i:0,x:650,y:0,dir:1,battle:b}
          skyAttack(1)
          b.delay=0;voyage.x=1550
          b.pack=[680,1600].map(x=>({x,home:x,y:0,base:0,hp:10000,type:{armor:0}}))
          skyAttack(0);tickSignature(voyage,1)
          if(b.signature?.x!==650||b.pack.some(f=>f.hp===10000))throw Error('island turret/drone')
          return count
        }"""))
        page.close()
    browser.close()
