function exportPlayer(){
 const a=document.createElement('a')
 const data={format:'english-adventure',version:2,slot:profile,time:Date.now(),data:{...saved,step}}
 a.href=URL.createObjectURL(new Blob([JSON.stringify(data)],{type:'application/json'}))
 a.download=`英语创世大陆-角色${profile}-${Date.now()}.json`
 a.click();setTimeout(()=>URL.revokeObjectURL(a.href),60000)
}
function portableMenu(){
 const key=profileKey(profile)
 const readFile=()=>{
  const input=document.createElement('input')
  input.type='file';input.accept='.json,application/json'
  input.onchange=async()=>{
   const file=input.files[0]
   if(!file)return
   try{
    if(file.size>5000000)throw Error('文件过大')
    previewSave(JSON.parse(await file.text()))
   }catch(e){alert('无法读取存档：'+e.message)}
  }
  input.click()
 }
 modal('存档迁移 · 角色 '+profile,'<p>换设备前，请导出当前角色的 JSON 文件，发到新设备后选择「读取文件」。三个档位请分别导出。</p><small>请只导入自己保存的文件。角色进度从地图检查点恢复，家长锁和训练营积分不随角色迁移。</small>',[
  ['导出当前角色',exportPlayer,true],['读取文件',readFile],['切换角色',profiles],['本地备份',()=>backupMenu()],
  ...(localStorage.getItem(key+'.beforeImport')?[['恢复导入前的角色',()=>previewSave(JSON.parse(localStorage.getItem(key+'.beforeImport')))]]:[]),
  ['返回',closePanel]])
}
function previewSave(file){
 const x=file.data||file
 const check=(ok,msg='档案格式或版本不兼容')=>{if(!ok)throw Error(msg)}
 check(!file.format||file.format==='english-adventure'&&[1,2].includes(file.version))
 const int=(v,n=Number.MAX_SAFE_INTEGER)=>Number.isSafeInteger(v)&&v>=0&&v<=n
 check(int(x.job,5)&&int(x.step,3)&&[x.gold,x.gems,x.xp].every(v=>int(v)))
 check(x.novaTickets==null||int(x.novaTickets))
 check(!x.nickname||typeof x.nickname==='string'&&x.nickname.length<=40)
 check(Array.isArray(x.gearRecords)&&Array.isArray(x.worn)&&Array.isArray(x.bag)&&Array.isArray(x.points))
  if(x.look)check(Array.isArray(x.look)&&x.look.length===5&&x.look.every(v=>int(v,2)))
  if(x.dyes)check(Array.isArray(x.dyes)&&x.dyes.length===5&&x.dyes.every(v=>int(v,dyePalette.length-1)))
  if(x.skillRanks)check(Array.isArray(x.skillRanks)&&x.skillRanks.length<=6&&x.skillRanks.every(row=>row==null||Array.isArray(row)&&row.length===8&&row.every(v=>int(v,10)&&v>=1)))
 if(x.styleKit)for(const [key,id] of Object.entries(x.styleKit))check(id==null||int(id,catalog.length-1)&&catalog[id][4]===key&&x.collection?.[id]>0)
 if(x.collection)for(const [id,n] of Object.entries(x.collection))check(int(+id,catalog.length-1)&&String(+id)===id&&int(n))
 if(x.sailing)check(int(x.sailing.g,6)&&Number.isFinite(x.sailing.x))
 for(const g of x.gearRecords){
  check(int(g.base,gearStart-1)&&int(g.grade,6)&&int(g.plus))
  if(g.setId!=null)check(int(g.setId,relicSets.length-1)&&int(g.part,5)&&Array.isArray(g.potential)&&(g.part!==2||int(g.profession,5)))
 }
 for(const id of [...x.worn,...x.bag,...(x.reserve||[])])check(id==null||int(id,gearStart+x.gearRecords.length-1))
 if(x.academyUsed)check(Array.isArray(x.academyUsed)&&x.academyUsed.every(v=>/^[a-f0-9]{64}$/.test(v)))
 function plain(v,depth=0){
  check(depth<45)
  if(typeof v==='string')check(!/<[a-z!\/]/i.test(v),'文件含不支持的标签')
  if(v&&typeof v==='object')for(const [k,y] of Object.entries(v)){
   check(!['__proto__','prototype','constructor'].includes(k)&&!/[<>]/.test(k));plain(y,depth+1)
  }
 }
 plain(x)
 const actions=[]
 for(let n=1;n<=3;n++){
  const key=profileKey(n),prior=n===profile?{...saved,step}:JSON.parse(localStorage.getItem(key)||'null')
  actions.push([`档位 ${n} · ${prior?(prior.nickname||'小信使')+' Lv.'+(1+Math.floor(prior.xp/30)):'空档'}`,()=>{
   if(!confirm(`读入到档位 ${n}？${prior?'会自动备份此档当前进度，替换上次导入前的备份。':''}`))return
   try{
    if(n!==profile)localStorage.setItem(profileKey(profile),JSON.stringify({...saved,step}))
    if(prior)localStorage.setItem(key+'.beforeImport',JSON.stringify(prior))
    localStorage.setItem(key,JSON.stringify(x))
   }catch{return alert('保存空间不足，未完成读取。')}
   const url=new URL(location.href);url.searchParams.set('slot',n);location.replace(url.href)
  }])
 }
 modal('选择目标档位',`<p>来源：${x.nickname||'小信使'} · ${jobs[x.job][0]} · Lv.${1+Math.floor(x.xp/30)}<br>金币 ${x.gold} · 宝石 ${x.gems}</p>`,[...actions,['取消',portableMenu]])
}
