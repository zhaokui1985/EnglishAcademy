// Derived from the equipped item so old drops and previews receive the same affix.
function skillAffix(it){
 if(!it||!(it.grade>=2))return null
 const key=it.part??it.base
 return {id:[0,4,1,3,5,7,2,6][(key+(it.setId||0))%8],pct:it.grade*5}
}
function affixText(it){
 const a=skillAffix(it)
 if(!a)return ''
 const weapon=it.profession!=null&&it.positions.includes(2)&&it.grade>=4
 return ` · ${abilities()[a.id][0]}效果 +${a.pct}%`+(weapon?' · '+weaponGift(it.profession):'')
}
function weaponGift(j){
 return ['重击震波：技能打断 1 秒','冰焰：攻击技能冻结 1.5 秒','穿透：技能射程 +90，追加目标','背刺：技能附加 35% 追击','圣光：攻击技能回血 2','爆破：技能范围 +100，追加目标'][j]
}
function skillRank(id){return saved.skillRanks?.[saved.job]?.[id]||1}
function rankCost(id){return 5*skillRank(id)}
function raiseSkill(id){
 const lv=skillRank(id),cost=rankCost(id)
 if(lv>=10||level()<abilities()[id][3])return
 if(saved.gold<cost)return alert('金币不足，还差 '+(cost-saved.gold)+' 金币。')
 if(!confirm(`花费 ${cost} 金币将${abilities()[id][0]}升至 ${lv+1} 级？`))return
 saved.skillRanks??=[]
 saved.skillRanks[saved.job]??=Array(8).fill(1)
 saved.skillRanks[saved.job][id]=lv+1
 saved.gold-=cost;save();training(id)
}
function skillGear(p,worn){
 const bonuses=Array(8).fill(0)
 for(const id of new Set(worn)){
  const a=skillAffix(items[id])
  if(a)bonuses[a.id]+=a.pct
 }
 const w=items[worn[2]]
 p.mods={bonuses,legend:w?.grade>=4&&w.profession===saved.job,
  two:p.counts.filter(n=>n>=2).length,
  four:p.counts.filter(n=>n>=4).length,
  six:p.counts.filter(n=>n>=6).length}
}
function mastery(id,p=gearProfile(),field=false,lv=skillRank(id)){
 const j=saved.job,[,,cd,,kind,mult,magic]=abilities()[id]
 const {bonuses,legend,two,four,six}=p.mods
 const attribute=[p.strength,p.mind,p.agility+p.crit/4,p.luck+p.impact/4,p.guard+p.hp/3,p.mind+p.strength][j]
 const pct=(lv-1)*5+Math.min(60,bonuses[id])+two*5+six*15+Math.min(20,Math.floor(attribute))
 const scale=1+pct/100
 const cdr=Math.min(.45,.015*(lv-1)+four*.08+(j===1?Math.min(.15,p.mind*.01):0))
 const cooldown=Math.max(1,(cd-(field?saved.growth.ranks[4]*.4:id===0?saved.points[0]:0))*(1-cdr))
 const drone=j===5&&id===0
 const attack=drone||['strike','aoe','ulti'].includes(kind)||kind==='dash'&&mult>0
 const boost=Math.min(1,(p.attack+p.magic)/300+p.guard*.025+p.speed/1200)
 const duration=base=>Math.round(base*(1+Math.min(.8,pct/150+boost*.35))*10)/10
 const heal=n=>n?Math.max(n,Math.round((n+p.heal*.5+p.guard*.2+p.magic*.025)*scale)):0
 const dashBase=field?classReach(j,id)*(j===2?-1:1):(({0:{0:206},1:{2:210},2:{2:-156},3:{2:185},4:{2:0},5:{2:0}}[j]||{})[id]??220)
 const dash=Math.round(dashBase*(1+Math.min(.5,pct/200+boost*.2)))
 const reach=classReach(j,id)+p.range+(attack&&legend?(j===2?90:j===5?100:0):0)
 const guard=duration(id===0?(j===3?6:5):j===4?4:3)
 const raw=(magic?p.magic:p.attack)*mult*scale
 const follow=legend&&j===3?Math.round(raw*.35):0
 const damage=Math.round(raw)+follow
 const interrupt=Math.max(id===5&&[0,1,5].includes(j)?(j===1?3:2):id===1&&[1,5].includes(j)?2:0,legend?(j===0?1:j===1?1.5:0):0)
 const recovery=heal(kind==='heal'?mult:kind==='buff'?[2,3,0,0,3,0][j]:attack?((id===1&&j===2?1:0)+(j===4?(id===7?2:0)+(legend?2:0):0)):0)
 const buff=duration(8),control=duration(5),protection=duration(1.2)
 const blast=legend&&[2,5].includes(j)&&attack
 const extra=[kind==='dash'?`位移 ${Math.abs(dash)} · 保护 ${protection} 秒`:'',interrupt?`打断 ${interrupt} 秒`:'',recovery?`回复 ${recovery}`:'',blast?'追加目标':'',follow?`含追击 ${follow}`:''].filter(Boolean)
 if(j===3&&id===4)extra.push('每秒中毒 25%，持续 3 秒')
 const text=drone?`每秒自动射击 · 伤害 ${damage} · 射程 ${reach} · 持续 ${buff} 秒 · ${field?'伤害 +20%':'吸取金币'}`:
   attack?`${magic?'魔攻':'物攻'} × ${mult} · 伤害 ${damage} · 射程 ${reach}${extra.length?' · '+extra.join(' · '):''}`:
  kind==='guard'?`免伤 ${guard} 秒`:kind==='control'?`冻结 ${control} 秒`:
  kind==='dash'?`位移 ${Math.abs(dash)} · 保护 ${protection} 秒`:
  kind==='heal'?`回复 ${recovery} 生命 · 保护 ${protection} 秒`:
  j===4?`回复 ${recovery} · 免伤 ${guard} 秒`:j===2&&id===0?`射程 +90，持续 ${buff} 秒`:
  `伤害 +20%，持续 ${buff} 秒${recovery?' · 回复 '+recovery:''}`
 return {attack,damage,reach,dash,heal,recovery,interrupt,control,guard,buff,protection,blast,pct,
  cooldown:Math.round(cooldown*10)/10,text}
}
function skillPanel(id){
 const p=gearProfile(),lv=skillRank(id),field=!!voyage?.battle,m=mastery(id,p,field)
 const {bonuses,two,four,six,legend}=p.mods
 const next=lv<10?mastery(id,p,field,lv+1):null
 return `<b>${abilities()[id][0]} · 技能 ${lv}/10</b> · 冷却 ${m.cooldown} 秒<br>${m.text}
 <br><small>词条 +${Math.min(60,bonuses[id])}%（上限 60%） · 套装增效 +${two*5+six*15}% · 套装减冷却 ${four*8}%
 ${legend?'<br>传说专武 · '+weaponGift(saved.job):''}
 ${next?`<br>下一级：${next.text} · 冷却 ${next.cooldown} 秒`:''}
 <br>伤害为暴击、增益及敌方防御前的单目标值。秘境内位移只提供保护。</small>`
}
function skillComparison(p,q){
 return abilities().map(([name],id)=>{
  const a=mastery(id,p,!!voyage?.battle),b=mastery(id,q,!!voyage?.battle)
  const label=m=>(m.attack?`伤害 ${m.damage} / 射程 ${m.reach}`:m.text)+`，${m.cooldown}秒`
  return label(a)===label(b)?'':`${name}：${label(a)} → ${label(b)}`
 }).filter(Boolean).join('<br>')
}
function novaStats(){
 const p=gearProfile()
 return {radius:240+Math.min(130,Math.round(p.range+(p.attack+p.magic)/3+20*p.mods.six)),
  grace:3+Math.min(3,Math.floor((p.guard+p.hp/4)/2)*.5),heal:mastery(1,p).heal(2)}
}
