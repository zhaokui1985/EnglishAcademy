const archiveKey='academy1.beforeImport'
function backupReminder(){
 if(!Object.keys(d.log).length&&!Object.keys(d.v).length)return ''
 if(!localStorage.academyReminder)localStorage.academyReminder=Date.now()
 return Date.now()-Number(localStorage.academyReminder)>=7*86400000?
 '<section>记得备份最近的学习记录。 <button onclick="archiveMenu()">学习档案</button></section>':''
}
function summaryOf(x){
 return `${x.g} · 待巩固 ${Object.values(x.log).filter(l=>l.wrong).length} 题 · 生词 ${Object.keys(x.v).length} 个 · ${x.points} 积分 · 奖励码 ${x.codes.length} 个`
}
function archiveMenu(){
 modal(`<h2>学习档案</h2><p>${summaryOf(d)}</p>
 <p>在旧电脑导出，把 JSON 文件传到新电脑，再在这里导入。文件含奖励码，请妥善保管。冒险角色需在游戏中单独导出。</p>
 <button class="on" onclick="exportStudy()">导出学习档案</button>
 <button onclick="document.getElementById('studyFile').click()">导入学习档案</button>
 <input hidden type="file" id="studyFile" accept=".json,application/json">
 ${localStorage.getItem(archiveKey)?'<button id="undoStudy">恢复导入前的档案</button>':''}
 <p id="archiveStatus">每隔 7 天在训练首页提醒备份。</p>`)
 $('#studyFile').onchange=async e=>{
  const f=e.target.files[0];e.target.value=''
  if(!f)return
  try{
   if(f.size>5000000)throw Error()
   const file=JSON.parse(await f.text())
   if(file.format!=='english-academy'||file.version!==1||!Number.isFinite(file.time))throw Error()
   previewStudy(checkStudy(file.data),new Date(file.time).toLocaleString())
  }catch{alert('无法导入：请选择训练营导出的有效 JSON 档案（不超过 5 MB）。当前记录未改变。')}
 }
 if($('#undoStudy'))$('#undoStudy').onclick=()=>{
  try{previewStudy(checkStudy(JSON.parse(localStorage.getItem(archiveKey))),'上次导入前',true)}
  catch{alert('无法读取备份。当前记录未改变。')}
 }
}
function exportStudy(){
 const time=Date.now(),a=document.createElement('a')
 const text=JSON.stringify({format:'english-academy',version:1,time,data:d})
 a.href=URL.createObjectURL(new Blob([text],{type:'application/json'}))
 a.download=`英语训练营-学习档案-${time}.json`
 a.click();setTimeout(()=>URL.revokeObjectURL(a.href),60000)
 localStorage.academyReminder=time
 $('#archiveStatus').textContent='已发起下载，请确认文件已保存，再离开这台设备。'
}
function checkStudy(x){
 const ok=value=>{if(!value)throw Error('invalid study data')}
 const number=n=>Number.isSafeInteger(n)&&n>=0
 const record=o=>o&&typeof o==='object'&&!Array.isArray(o)
 const date=s=>typeof s==='string'&&new Date(s).toDateString()===s&&s!=='Invalid Date'
 ok(record(x)&&['五上','五下','六上','六下'].includes(x.g)&&[5,10,20].includes(x.goal)&&number(x.points))
 ok(record(x.v)&&record(x.log)&&record(x.days)&&Array.isArray(x.codes))
 ok(x.wish==null||number(x.wish)&&catalog[x.wish])
 for(const [word,n] of Object.entries(x.v))ok(/^[a-z]+('[a-z]+)*$/.test(word)&&number(n))
 for(const [id,l] of Object.entries(x.log)){
  ok(byId(id)&&record(l)&&(l.last==null||date(l.last))&&(l.errors==null||number(l.errors)))
  for(const k of ['wrong','master','recovered'])ok(l[k]==null||typeof l[k]==='boolean')
 }
 for(const [key,a] of Object.entries(x.days))
  ok(date(key)&&record(a)&&number(a.n)&&number(a.first)&&a.first<=a.n&&number(a.earned)&&a.earned<=dailyLimit&&(a.solo==null||number(a.solo)&&a.solo<=a.first))
 for(const c of x.codes)ok(record(c)&&number(c.i)&&tickets[c.i]?.includes(c.code)&&number(c.time)&&(c.badge==null||number(c.badge)&&c.badge<4))
 const q=x.run
 if(q!=null){
  ok(record(q)&&Array.isArray(q.ids)&&q.ids.length<=20&&q.ids.every(byId)&&number(q.i)&&q.i<q.ids.length)
  ok([q.n,q.first,q.pts].every(number)&&(!q.done||number(q.gain))&&(q.last==null||typeof q.last==='string'))
  const item=byId(q.ids[q.i])
  const same=(a,b)=>Array.isArray(a)&&JSON.stringify([...a].sort())===JSON.stringify([...b].sort())
  if(item.oldOpts&&same(q.opts,item.oldOpts))q.opts=mix(item.o)
  ok(same(q.opts,item.o))
  if(item.q.includes(' / ')){
   ok(same(q.tokens,item.a.split(' / ')[0].replace(/[.?]$/,'').split(' ')))
   ok(Array.isArray(q.pick)&&q.pick.every(i=>number(i)&&i<q.tokens.length))
  }
 }
 return x
}
function mergeStudy(incoming){
 const out=JSON.parse(JSON.stringify(d))
 for(const [word,n] of Object.entries(incoming.v))out.v[word]=Math.max(out.v[word]||0,n)
 for(const [id,b] of Object.entries(incoming.log)){
  const a=out.log[id]||{},wrong=!!(a.wrong||b.wrong)
  out.log[id]={...a,...b,wrong,master:!wrong&&!!(a.master||b.master),recovered:!!(a.recovered||b.recovered),
   errors:Math.max(a.errors||0,b.errors||0),last:!a.last||Date.parse(b.last)>Date.parse(a.last)?b.last:a.last}
 }
 for(const [date,b] of Object.entries(incoming.days)){
  const a=out.days[date]??={n:0,first:0,earned:0}
  for(const k of ['n','first','earned'])a[k]=Math.max(a[k],b[k])
  if(a.solo||b.solo)a.solo=Math.max(a.solo||0,b.solo||0)
 }
 const codes=new Map([...incoming.codes,...d.codes].map(c=>[c.code,c]))
 out.codes=[...codes.values()].sort((a,b)=>a.time-b.time)
 const spent=out.codes.reduce((sum,c)=>sum+(c.badge==null?catalog[c.i][2]:0),0)
 out.points=Math.max(0,Object.values(out.days).reduce((sum,a)=>sum+a.earned,0)-spent)
 out.run??=incoming.run
 out.wish??=incoming.wish
 return out
}
function previewStudy(data,label,undo=false){
 const merged=undo?null:mergeStudy(data)
 modal(`<h2>导入预览</h2><p>本机：${summaryOf(d)}</p><p>${label}<br>${summaryOf(data)}</p>
 <button class="on" id="replaceStudy">${undo?'恢复此备份':'完整恢复（替换本机）'}</button>
 ${undo?'':`<p>合并后：${summaryOf(merged)}</p>
 <small>合并保留双方错题和生词。同一题的错误次数、同一词的查询次数及同日统计分别取较大值，可能少计。奖励码去重，积分按每日所得减兑换花费重算。本机年级、目标、未完成练习及心愿优先。</small><p><button id="mergeStudy">合并学习记录</button></p>`}
 <p>确认后自动保留一份操作前的档案，替换上一次备份。</p><button onclick="archiveMenu()">取消</button>`)
 function apply(next){
  if(!confirm('确认更新本机学习档案？'))return
  try{
   localStorage.setItem(archiveKey,JSON.stringify(d))
   localStorage.setItem('academy1',JSON.stringify(next))
  }catch{return alert('存储空间不足，未更新学习档案。')}
  d=next;r=null;pop.close();home();alert('学习档案已更新。')
 }
 $('#replaceStudy').onclick=()=>apply(data)
 if(merged)$('#mergeStudy').onclick=()=>apply(merged)
}
