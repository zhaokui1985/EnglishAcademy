def apply(edit,block):
    edit(' p.impact+=p.luck',' p.impact+=p.luck\n skillGear(p,worn)')
    edit('+relicEffect(items[id])','+relicEffect(items[id])+affixText(items[id])')
    edit('  const replacingBoth=', '''  const preview=skillComparison(now,after)
  if(preview)lines.push(`<details><summary>换装前后 · 技能对比</summary>${preview}</details>`)
  const replacingBoth=''')
    edit('  <div id="skillInfo">${kindIcon[chosen[4]]||\'✦\'} ${chosen[0]} · Lv.${chosen[3]}${locked?\' <b>未解锁</b>\':\' 已解锁\'} · 冷却 ${chosen[2]} 秒 · ${voyage?.battle?fieldSkillNote(saved.job,selected):chosen[1]}</div>',
         '''  <div id="skillInfo">${locked?'角色 Lv.'+chosen[3]+' 解锁 · ':''}${skillPanel(selected)}
  <br>金币 ${saved.gold} ${locked?'':skillRank(selected)===10?'已满级':`<button id="rankUp" onclick="raiseSkill(${selected})">升级 · ${rankCost(selected)} 金币</button>`}
  <details><summary>V5 · 装备与技能规则</summary>
  稀有及以上装备附带技能词条。同套 2 件技能增效 5%，4 件冷却缩短 8%，6 件再增效 15%。同档叠加，总冷却减幅上限 45%。<br>
  职业加成：${['力量','智力与冷却','敏捷与暴击','幸运与暴伤','减伤与生命','智力与力量'][saved.job]}。传说及以上专武：${weaponGift(saved.job)}。<br>
  U 键大招：范围 ${novaStats().radius} · 护体 ${novaStats().grace} 秒。伤害受答题护盾限制。技能升级与重置加点互相独立。
  </details></div>''')
    edit("const l=lv<list[i][3]","const l=lv<list[i][3]")
    edit("${title}${l?`<small>Lv.${list[i][3]} 解锁</small>`:''}", "${title}${l?`<small>Lv.${list[i][3]} 解锁</small>`:`<small>${skillRank(i)}/10</small>`}")
    edit("if(saved.job===4)life=Math.min(maxHP(),life+4)","if(saved.job===4)life=Math.min(maxHP(),life+mastery(1).recovery)")
    block(" timers[j][id]=id===0?", " if(j===4&&id===6)beginSignature",''' const m=mastery(id)
 timers[j][id]=m.cooldown
 if(offensive)strike(id)
 else{
  casts.push({id,x:px,y:py,dir:facing,age:0,duration:.65})
  if(m.recovery)life=Math.min(maxHP(),life+m.recovery)
  danger=0
  const fieldActive=[1,5,8,6,5,8][j]
  if(kind==='dash'){
   grace=Math.max(grace,m.protection)
   if(j===0)active=fieldActive
   shiftPlayer(m.dash*facing)
   if(id===2&&![1,3].includes(j)){
    v=Math.min(j===5?960:845,Math.sqrt(3640*Math.max(0,1080-py)))
    grounded=false
   }
  }else if(kind==='control'){
   active=m.control;freezeTime=clock;grace=Math.max(grace,1)
  }else if(kind==='guard'){
   grace=Math.max(grace,m.guard)
   if(j===3||j===4)active=Math.max(active,m.guard)
  }else if(kind==='buff'){
   if(id===0)active=m.buff
   else combatBoost=m.buff
   grace=Math.max(grace,1.1)
  }else if(kind==='heal'){
   grace=Math.max(grace,1.1)
  }
  skillNotice(m.text)
 }
'''
)
    edit("const distance=classReach(saved.job,id)+stat('range')","const distance=id<0?classReach(saved.job,id)+stat('range'):mastery(id).reach")
    block('  const def=id>=0?abilities()[id]:null','  f.hp=Math.max(0,f.hp-amount)', '''  const m=id>=0?mastery(id,stats):null
  const base=m?m.damage:saved.job===1?stats.magic:stats.attack
  const amount=Math.round(base*(combatBoost?1.2:1)*(crit?1.65+stats.impact/100:1)*(i===2?1+stats.boss/100:1))
  if(m){
   if(m.recovery)life=Math.min(maxHP(),life+m.recovery)
   if(m.interrupt)stunFoe(f,m.interrupt)
   if(targets||m.blast||['aoe','ulti'].includes(abilities()[id][4])){
    splashDamage(i,targets||nearbyFoes(px,classicReach(id)),amount,m.blast?.8:.55,m.interrupt)
   }
  }
''')
    edit("const reach=classReach(j,id)+stats.range+(b.eagle>b.time?90:0)",'''const mod=def?mastery(id,stats,true):null
 const reach=(mod?mod.reach:classReach(j,id)+stats.range)+(b.eagle>b.time?90:0)''')
    edit("slice(0,def?(kind==='ulti'?12:8):role[3])","slice(0,def?(kind==='ulti'?12:8)+(mod.blast?4:0):role[3])")
    edit('const power=(abilities()[id][6]?stats.magic:stats.attack)*(combatBoost?1.2:1)', 'const power=mastery(id,stats).damage/abilities()[id][5]*(combatBoost?1.2:1)')
    block("  if(slot===1)b.skill=Math.max(1,def[2]", " if(offensive&&def)beginSignature",'''  if(slot===1)b.skill=mod.cooldown
  else b.cd[slot]=mod.cooldown
  if(mod.recovery)life=Math.min(maxHP(),life+mod.recovery)
  if(mod.interrupt)interrupt(mod.interrupt)
  if(id===1&&offensive&&[0,3].includes(j))b.grace=Math.max(b.grace,2)
  if(!offensive){
   if(kind==='guard'||kind==='buff'&&j===4){
    b.grace=Math.max(b.grace,mod.guard);b.shots=[]
   }else if(kind==='buff'){
    if(j===2&&id===0)b.eagle=b.time+mod.buff
    else b.boost=b.time+mod.buff
    if(j===5&&id===0)launchDrone(a,reach,mod.damage)
   }else if(kind==='control')interrupt(mod.control)
   else if(kind==='dash'){
    if(!a.vault)a.x=Math.max(dock(a.i)-1075,Math.min(dock(a.i)+4950,a.x+a.dir*mod.dash))
    fx.x=a.x
   }
   if(kind!=='buff')b.grace=Math.max(b.grace,mod.protection)
    skyHint(mod.text)
    if(!dashHit||!nearest)return
  }
 }
 const force=(mod?mod.damage:j===1?stats.magic:stats.attack)*(huntBuff('power')?1.2:1)*(b.boost>b.time?1.2:1)
''')
    edit('const starfallRadius=240','')
    edit('function castStarfall(a){','function castStarfall(a){\n const nova=novaStats(),starfallRadius=nova.radius')
    edit(' b.grace=3;b.shots=b.shots.filter',' b.grace=Math.max(b.grace,nova.grace);b.shots=b.shots.filter')
    edit('if(job===4)life=Math.min(maxHP(),life+2)','if(job===4)life=Math.min(maxHP(),life+nova.heal)')
    edit('${novaStyles[job][0]} · 护体 3 秒','${novaStyles[job][0]} · 护体 ${nova.grace} 秒')
    edit('c.arc(a.x,545-a.y,starfallRadius,','c.arc(a.x,545-a.y,novaStats().radius,')
    edit('${starfallRadius} 范围内的敌人、清除附近飞弹、护体 3 秒','${novaStats().radius} 范围内的敌人、清除附近飞弹、护体 ${novaStats().grace} 秒')
