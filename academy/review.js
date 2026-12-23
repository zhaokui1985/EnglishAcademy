// Calendar days, not elapsed hours: a practice session near midnight still counts.
function calendar40(date=new Date()){
 return Date.UTC(date.getFullYear(),date.getMonth(),date.getDate())/86400000
}
function schedule40(l,solo){
 const now=calendar40(),steps=[1,3,7,14,30]
 l.attempts=(l.attempts||0)+1
 l.independent=(l.independent||0)+Number(solo)
 if(!solo){l.interval=0;l.due=now+1}
 else if(!l.due||l.due<=now){
  l.interval=l.due?Math.min((l.interval||0)+1,steps.length-1):0
  l.due=now+steps[l.interval]
 }
}
function due40(x){const l=log(x);return (l.due||Infinity)<=calendar40()||l.wrong&&l.last!==today()}
function skill40(x){
 if(x.p)return '阅读理解'
 if(x.q.includes(' / '))return '连词成句'
 if(x.q.startsWith('写单词'))return '词汇拼写'
 if(/\b(yesterday|ago|last (week|month|night|year)|did)\b/i.test(x.q))return '过去时间与动词'
 if(/\b(must|should|can|could|may)\b/i.test(x.q))return '情态动词'
 if(/\b(will|tomorrow|next (week|year)|going to)\b/i.test(x.q))return '计划与将来'
 if(/\b(look!|listen!|right now)\s/i.test(x.q))return '正在发生的动作'
 return x.t
}
function weak40(){
 const groups=new Map()
 for(const x of current()){
  const t=skill40(x),l=log(x),a=groups.get(t)||{t,n:0,ok:0}
  a.n+=l.attempts||Number(!!l.last)
  a.ok+=l.independent??Number(!!l.master&&!!l.last)
  groups.set(t,a)
 }
 return [...groups.values()].filter(x=>x.n).sort((a,b)=>a.ok/a.n-b.ok/b.n||b.n-a.n)
}
const levels41=['未学习','认识','提示后答对','独立答对','跨日熟练','同类迁移','长期掌握']
function level41(l){return l.level41??(l.master?3:l.last?1:0)}
function record41(x,l,solo){
 const now=calendar40(),old=level41(l)
 if(solo){
  if(l.day41!==now)l.days41=(l.days41||0)+1
  if(l.days41>=3&&old>=5&&now-l.day41>=30)l.level41=6
  l.day41=now
  l.level41=Math.max(level41(l),l.days41>=3?4:3)
  for(const y of current()){
   const v=log(y)
   if(y.q!==x.q&&skill40(y)===skill40(x)&&level41(v)===4)v.level41=5
  }
  if(l.tower41){
   l.tower41=false
   if(r.floor41){
    d.tower41??={}
    d.tower41[x.g]=(d.tower41[x.g]||0)+1
    r.beat41=true
   }
  }
 }else{
  l.level41=Math.max(old,r.right?2:1)
  if(r.n)l.tower41=true
 }
}
function foe41(x){
 if(!Number.isInteger(r.floor41)||r.floor41<1||r.floor41>10)return ''
 const won=d.tower41?.[x.g]||0,passed=r.beat41&&won%3===0
 const n=passed?3:Math.abs(Number(won)||0)%3
 return `<div style="background:#263856;color:white;padding:12px;border-radius:14px;text-align:center">
 第 ${r.floor41} 层 · ${safe40(skill40(x))}　${'⭐'.repeat(n)}${'☆'.repeat(3-n)}
 <div style="font-size:40px">${r.beat41?'✨':r.floor41===10?'🐲':['👾','🦇','🕷️'][n]}</div>
 ${passed?(r.floor41===10?'塔顶通关！下一轮从第一层开始':'本层通关！'):r.beat41?'独立答对，击败错题怪！':r.done?'再练一次，独立答对就能过关':'独立答对，击败错题怪'}</div>`
}
function tower41(){
 const pool=current().filter(x=>log(x).wrong||log(x).tower41)
 const won=Math.abs(Number(d.tower41?.[d.g])||0),floor=Math.floor(won/3)%10+1
 show(`<section><h1>🗼 ${d.g}错题之塔 · 第 ${floor} 层</h1>
 ${Array.from({length:10},(_,i)=>`<span style="opacity:${i<floor?1:.35}">${i===9?'🐲':'🏰'}${i+1} </span>`).join('')}
 <p>每击败 3 只晋级，十层后开启新一轮。累计击败 ${won} 只 · 本层 ${won%3}/3</p>
 <p>独立答对才能击败怪物。提示后答对可再次挑战，进度随档案保存。</p>
 ${pool.length?`<p>${pool.slice(0,3-won%3).map(x=>'👾 '+safe40(skill40(x))).join('　')}</p><button class="on" id="fight41">挑战${floor===10?'塔顶首领':'本层'} · 剩余 ${pool.length} 只</button>`:'本学期的错题怪已清空！'}
 <button onclick="home()">返回</button></section>`)
 if(pool.length)$('#fight41').onclick=()=>{
  const a=pool.slice(0,3-won%3)
  if(d.run&&!confirm('切换到错题之塔？已完成的题目会保留。'))return
  for(const x of a)log(x).tower41=true
  d.run={floor41:floor,ids:a.map(x=>x.id),i:0,n:0,first:0,pts:0}
  quiz()
 }
}
function mastery41(){
 const a=current()
 show(`<section><h2>${d.g} · 最高掌握等级</h2><p>独立答对累计三天后，再独立答对同类不同题可达五级；此后间隔至少 30 天独立通过原题可达六级。错题另行安排复习。</p>
 ${levels41.map((v,i)=>{
  const rows=a.filter(x=>level41(log(x))===i)
  return `<details><summary>Lv.${i} ${v} · ${rows.length} 题</summary>${rows.map(x=>`<p>${safe40(x.q)}</p>`).join('')}</details>`
 }).join('')}<button onclick="home()">返回</button></section>`)
}
function plan40(){
 const all=current(),due=all.filter(due40),weak=weak40().slice(0,3)
 return `<section><b>${d.g} · 今日复习 ${due.length} 题</b>　<button class="on" onclick="smart40()">智能组题</button>
 <button onclick="tower41()">🗼 错题之塔</button> <button onclick="mastery41()">掌握等级</button>
 <p>按到期、薄弱点、新题排序。独立答对后隔 1、3、7、14、30 天复习。</p>
 ${weak.length?'<small>优先练习 · 独立答对 / 已练次数</small><div class="row">'+weak.map((w,i)=>`<button onclick="practice40(${i})">${safe40(w.t)} ${w.ok}/${w.n}</button>`).join('')+'</div>':''}</section>`
}
function safe40(s){return String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')}
function practice40(i){start(current().filter(x=>skill40(x)===weak40()[i].t))}
function smart40(){
 const weak=new Set(weak40().filter(w=>w.ok/w.n<.8).slice(0,3).map(w=>w.t))
 const weight=x=>log(x).last===today()?5:due40(x)?0:weak.has(skill40(x))?1:!log(x).last?2:3
 const pool=mix(current()).sort((a,b)=>weight(a)-weight(b)||(log(a).due||0)-(log(b).due||0))
 start(pool.slice(0,d.goal))
}
function similar40(){
 const x=question()
 if(!x||r.assignment||!r.done||r.extra40||r.ids.length>=20)return
 const candidates=mix(current()).filter(y=>!r.ids.includes(y.id)&&skill40(y)===skill40(x)&&y.q!==x.q)
 const id=candidates.sort((a,b)=>Number(log(a).last===today())-Number(log(b).last===today()))[0]?.id
 if(!id)return
 const b=document.createElement('button')
 b.textContent='举一反三 · 加练一道'
 b.onclick=()=>{r.ids.splice(r.i+1,0,id);r.extra40=true;next()}
 $('#question').append(b)
}
function print40(){
 const questions=current().filter(x=>log(x).wrong).sort((a,b)=>log(b).errors-log(a).errors).slice(0,20)
 if(!questions.length)return alert('本学期没有待巩固的错题')
 const lines=questions.map((x,i)=>`<article>${x.p?'<p>'+safe40(x.p)+'</p>':''}<b>${i+1}. ${safe40(x.q)}</b><p>${(x.o||[]).map((o,j)=>'ABCD'[j]+'. '+safe40(o)).join('　')}</p>答：_______________________</article>`).join('')
 show(`<style>article{break-inside:avoid;margin:20px 0}@media print{header,button,dialog{display:none!important}body{background:white}main{padding:0}.keys40{break-before:page}}</style>
 <h2>${d.g}错题复习 · ${questions.length} 题</h2>姓名：__________　日期：__________
 <button onclick="window.print()">打印 / 另存 PDF</button> <button onclick="review()">返回</button>${lines}
 <div class="keys40"><h2>参考答案</h2>${questions.map((x,i)=>`<p>${i+1}. ${safe40(x.a)}</p>`).join('')}</div>`)
}
