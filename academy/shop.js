let tab='推荐'
const week=t=>{let a=new Date(t);a.setDate(a.getDate()-(a.getDay()+6)%7);return a.toDateString()}
function limit(i){
 const cap=catalog[i][6]
 const n=d.codes.filter(c=>c.i===i&&(!cap||(cap<0?week(c.time)===week(Date.now()):new Date(c.time).toDateString()===today()))).length
 return n>=Math.abs(cap||1)?cap?'本期限额已满':'已出码':''
}
function wish(){
 if(d.wish==null)return ''
 let [icon,name,price]=catalog[d.wish]
 return `<section><div class="row"><b class="fill">♡ 我的心愿　${icon} ${name}</b><button onclick="shop('心愿')">${d.points>=price?'可以兑换':'还差 '+(price-d.points)+' 分'}</button></div><progress value="${Math.min(price,d.points)}" max="${price}"></progress></section>`
}
function shop(category=tab){
 tab=category
 const tags=['推荐','全部',...new Set(catalog.map(x=>x[3])),'心愿','成就','奖励码']
 const order=catalog.map((_,i)=>i)
 const featured=i=>Number(['nova','dailyPack'].includes(catalog[i][4]))
 if(category==='推荐')order.sort((a,b)=>featured(b)-featured(a))
 let cards=order.map(i=>{
   const [icon,name,price,group,type,num,cap]=catalog[i]
   if(!(category==='全部'||category===group||category==='推荐'&&(['nova','dailyPack'].includes(type)||[0,1,8,13,18,26,32,33,36].includes(i))||category==='心愿'&&i===d.wish))return ''
   let info=cap?(cap>0?'每日':'每周')+Math.abs(cap)+' 次':'永久 · 每人限一次'
   return `<div class="tile"><span class="tag">${group}　${info}</span><b>${icon} ${name}</b><div class="row"><button class="on fill" ${limit(i)?'disabled':''} onclick="buy(${i})">${limit(i)||'★ '+price+' 兑换'}</button><button aria-label="设为心愿" onclick="d.wish=d.wish===${i}?null:${i};shop()">${d.wish===i?'♥':'♡'}</button></div></div>`
  }).join('')
 if(category==='成就'){
   const entries=Object.values(d.log),days=Object.values(d.days).filter(v=>v.n)
   cards=[['初出茅庐',entries.filter(v=>v.last).length,1,3],['独立百题',entries.filter(v=>v.master).length,100,1],['七日坚持',days.length,7,0],['错题克星',entries.filter(v=>v.recovered).length,30,2]].map(([title,n,goal,i],j)=>`<div class="tile"><b>🏅 ${title}</b>${n} / ${goal} · ${catalog[i][1]}<button ${n<goal||d.codes.some(c=>c.badge===j)?'disabled':''} onclick="buy(${i},${j})">${d.codes.some(c=>c.badge===j)?'已领取':'领取成就奖励'}</button></div>`).join('')
 }
 const history=d.codes.slice().reverse().map(c=>`<p>${catalog[c.i][1]}　<code>${c.code.match(/.{4}/g).join('-')}</code> <button onclick="copyCode(this)">复制</button></p>`).join('')
 show(`<section class="hero"><small>学习商城　/　积分余额</small><h1>★ ${d.points}</h1><a class="coin" target="_blank" href="冒险联动版.html">游戏联动版 ↗</a> <button onclick="shop('奖励码')">我的奖励码</button><p>进入游戏 → 更多 → 学习奖励。补给和外观在「学习收藏」使用。</p></section>${wish()}<nav class="row">${tags.map(t=>`<button class="${t===category?'on':''}" onclick="shop('${t}')">${t}</button>`).join('')}</nav>`+
 (category==='奖励码'?`<section>${history||'尚未兑换。'}</section>`:`<div class="grid">${cards||'点商品旁边的 ♡ 设定目标。'}</div>`)+
  `<section>⚡ 天罚券：五、六年级战斗按 U 或点职业大招。满能量优先，能量不足时自动用券，保留已有能量。<br>独立答对 25 分，查词、提示或错一次后答对 15 分，错两次后答对 10 分，查看答案 0 分。每日独立首答正确达到 5 / 10 / 20 题，再送 50 / 100 / 150 分。</section>
  <details><summary>使用规则</summary>每题每天只结算一次，每日上限 1500 分。成就额外送码。周一重置周限额。生成后不可退分；领取状态仅记录在游戏角色中，请勿跨角色重用。套装是独立外观层，集齐并穿戴四件可获生命加成。宠物跟随展示，喂食道具用于原有星龙。</details>`)
}
function buy(i,badge){
 let [icon,name,price]=catalog[i]
 if(badge!=null){if(d.codes.some(c=>c.badge===badge))return;price=0}
 else if(limit(i))return
 if(d.points<price)return alert('还差 '+(price-d.points)+' 积分')
 const code=mix(tickets[i].filter(t=>!d.codes.some(c=>c.code===t)))[0]
 if(!code)return alert('本批奖励码已用完')
 if(confirm(`${icon} ${name}\n消耗 ${price} 积分生成奖励码？`)){
  d.points-=price;d.codes.push({code,i,time:Date.now(),badge});if(d.wish===i)d.wish=null;shop('奖励码')
 }
}
