async function academyRedeem(){
 const code=(prompt('学习奖励 · 角色 '+profile+' 号\n请输入英语训练营的 16 位奖励码')||'').replace(/[-\s]/g,'').toUpperCase()
 if(!code)return
 const key=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(code))),x=>x.toString(16).padStart(2,'0')).join('')
 const i=(HASHES)[key]
 if(i===undefined)return alert('没有找到奖励码，请检查输入或联动版本。')
 if(saved.academyUsed?.includes(key))return alert('这个角色已经领过这份奖励。')
 const [icon,name,,group,type,n,cap]=catalog[i]
 if(!cap&&saved.collection?.[i])return alert('当前角色已拥有。')
 if(!confirm(`角色 ${profile} 号领取 ${icon} ${name}？`))return
 const next={...saved,step,collection:{...saved.collection},sigils:[...saved.sigils],academyUsed:[...(saved.academyUsed||[]),key]}
  if(['gold','gems','dust'].includes(type))next[type]+=n
  else if(type==='nova')next.novaTickets=(saved.novaTickets||0)+n
  else if(type==='dailyPack'){next.gold+=n;next.gems+=10}
 else if(type==='pack'){next.gold+=n;next.gems+=6}
 else if(type==='seal')next.sigils[n]++
 else if(type==='supply'){for(let k of [10,11])next.collection[k]=(next.collection[k]||0)+1}
 else next.collection[i]=(next.collection[i]||0)+1
 try{localStorage.setItem(profileKey(profile),JSON.stringify(next))}catch{return alert('无法保存，未兑换。')}
 Object.assign(saved,next)
  alert(type==='nova'?`领取成功！天罚券 +${n}，现有 ${next.novaTickets} 次。冰雪岛或天空岛按 U 或点大招使用。`:'领取成功！')
}
function academyCloset(){
 const owned=saved.collection??={},style=saved.styleKit??={}
 const actions=[['试衣间 · V4',()=>fittingRoom(),true],['输入奖励码',async()=>{await academyRedeem();academyCloset()}]]
 for(const [k,count] of Object.entries(owned)){
  if(!count)continue
  const i=Number(k),[icon,name,,,type,value,cap]=catalog[i],on=style[type]===i
  actions.push([`${icon} ${name} · ${cap?'使用 ×'+count:on?'卸下':'装备'}`,()=>{
   if(!cap)style[type]=on?null:i
   else{
    if(type==='heal'){
     if(life>=maxHP())return alert('生命已满')
     life=Math.min(maxHP(),life+Math.ceil(maxHP()*value/100))
    }else if(type==='shield'){
     if(saved.shield)return alert('已有护盾')
     saved.shield=true
    }else if(type==='bond'){
     if(!saved.egg||saved.growth.bond>=10)return alert('请先领养龙蛋，并确认亲密度未满。')
     saved.growth.bond=Math.min(10,saved.growth.bond+value)
    }else return
    owned[k]--
   }
   life=Math.min(life,maxHP());save();academyCloset()
  },on])
 }
 modal('学习收藏',`<canvas id="portrait" width="232" height="288"></canvas><p>生命 ${life}/${maxHP()} · 星龙亲密度 ${saved.growth.bond}/10</p><small>外观覆盖同部位装备，卸下后恢复。穿齐学徒 / 智慧四件分别加 1 / 2 生命。家园装饰请在家园查看。</small><br>`,[...actions,['返回',closePanel]])
 renderPortrait()
}
function fittingRoom(draft={...saved.styleKit},original=false,dyes=[...(saved.dyes||[0,0,0,0,0])],slot=1){
 const slots=['hat','coat','boot','blade','wing','scarf','halo']
 const current=saved.styleKit,currentDyes=saved.dyes
 const pieces=catalog.map((item,i)=>i).filter(i=>slots.includes(catalog[i][4]))
 const missing=pieces.filter(i=>draft[catalog[i][4]]===i&&!saved.collection[i])
 const actions=[]
 const change=patch=>fittingRoom({...draft,...patch},false,dyes,slot)
 if(!missing.length&&!original)actions.push(['保存搭配',()=>{
  saved.styleKit=draft;saved.dyes=dyes;life=Math.min(life,maxHP());save();academyCloset()
 },true])
 actions.push(['取消',academyCloset],[original?'查看试穿':'对比原装',()=>fittingRoom(draft,!original,dyes,slot)])
 const sets=[]
 for(const n of [1,2]){
  const set={}
  for(const i of pieces){
   const [,,,,k,v]=catalog[i]
   if(slots.indexOf(k)<4&&v===n)set[k]=i
  }
  const title=n===1?'学徒全套':'智慧全套',ids=Object.values(set)
  const count=ids.filter(i=>saved.collection[i]).length
  sets.push(`${title} ${count}/4${ids.every(i=>(original?current:draft)[catalog[i][4]]===i)?' · 穿齐 +'+n+' 生命':''}`)
  actions.push([title,()=>change(set)])
 }
 actions.push(['显示原装备',()=>change(Object.fromEntries(slots.map(k=>[k,null])))])
 for(const i of pieces){
  const [icon,name,,,k]=catalog[i],on=draft[k]===i
  actions.push([`${on?'✓ ':''}${icon} ${name}${saved.collection[i]?' · 已收藏':' · 试穿'}`,()=>change({[k]:on?null:i}),on])
 }
 const parts=[[0,'头饰'],[1,'服装'],[2,'武器'],[4,'战靴']]
 const colors=dyePalette.map(([name,color],i)=>`<button type="button" data-color="${i}" title="${name}" aria-label="${name}" aria-pressed="${dyes[slot]===i}" style="min-width:30px;width:32px;height:32px;margin:3px;padding:0;border-radius:50%;background:${color||'white'};border:2px solid #45385d;color:#201833">${dyes[slot]===i?'✓':i?'':'↺'}</button>`).join('')
 modal('试衣间 · '+(original?'原装':'试穿'),`<canvas id="portrait" width="232" height="288" style="width:145px;height:auto"></canvas>
 <p>时装收藏 ${pieces.filter(i=>saved.collection[i]).length}/${pieces.length}　${sets.join('　')}</p>
 ${original?'':`<div><label>染色部位 <select id="dyeSlot">${parts.map(([i,name])=>`<option value="${i}" ${slot===i?'selected':''}>${name}</option>`).join('')}</select></label> · ${dyePalette[dyes[slot]][0]}</div>
 <div id="swatches">${colors}</div><small>免费染色，随部位保留。头饰和战靴需穿戴后显色。</small>`}
 <p>${missing.length?'尚未获得：'+missing.map(i=>catalog[i][1]).join('、'):'保存后生效，保留原装备属性。'}</p>`,actions)
 if(!original){
  $('dyeSlot').onchange=e=>fittingRoom(draft,false,dyes,+e.target.value)
  for(const b of $('swatches').children)b.onclick=()=>{
   dyes[slot]=+b.dataset.color;fittingRoom(draft,false,dyes,slot)
  }
 }
 try{
  if(!original){saved.styleKit=draft;saved.dyes=dyes}
  renderPortrait()
 }finally{saved.styleKit=current;saved.dyes=currentDyes}
}
function academyStyle(k){return catalog[saved.styleKit?.[k]]?.[5]||0}
function academySuit(){
 const v=academyStyle('coat')
 return v&&['hat','boot','blade'].every(k=>academyStyle(k)===v)?v:0
}
function academyFurniture(){
 return ['plant','books','garden','house'].map(k=>catalog[saved.styleKit?.[k]]?.[0]||'').join(' ')
}
