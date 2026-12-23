"""Build the independent online client using the V51 family practice data."""
from pathlib import Path
import json,sys

root=Path(__file__).resolve().parents[1]
release=Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/'Adventure-V51.html'
data=json.JSONDecoder().raw_decode(release.read_text('utf8').split('const clients=',1)[1])[0]
study=data['study']
bank=data['bank']
assert len({x['id'] for x in bank})==len(bank)==1049
page=(root/'开始训练.html').read_text('utf8')
old=json.JSONDecoder().raw_decode(page.split('const bank=',1)[1])[0]
retired=sorted({x['id'] for x in old}-{x['id'] for x in bank})

def section(s,a,b):
    i=s.index(a)
    return s[i:s.index(b,i)]

def change(a,b):
    global page
    assert a in page,a
    page=page.replace(a,b,1)

change('英语训练营 · Little Steps','英语训练营 V51 · Little Steps')
change(section(page,'const bank=',',words='),'const bank='+json.dumps(bank,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
change(section(page,'function markHints(root)','const archiveKey'),section(study,'function mark46(root','const archiveKey'))
change(section(page,'function start(a)','const en=s=>'),section(study,'function pace49()','const en=s=>'))
change(section(page,'function quiz()','function answer(v)'),section(study,'function quiz()','function answer(v)').replace('${goalLine39()}','').replace('${hub.buddyReply} ${hub.buddyText}<br>',''))
change(' r.last=v;r.right='," if(x.guide46[0]===405)v=v.replace(/[;；]/g,' ')\n r.last=v;r.right=")
change(' let first=r.right&&!r.n&&!r.help',' let first=r.right&&!r.n&&!r.help\n note49(d,first)')
change("['五上','五下','六上','六下'].map(g=>","hub.terms.map(g=>")
change('function home(){',section(study,'function search45()','function home()')+"""
const hub={terms:['五上','五下','六上'],policy:{mode49:'auto',new49:10,review49:20,hints:true,campLevel46:3},
 get study(){return d},get game(){return d}}
const retired51=new Set("""+json.dumps(retired)+""")
function upgrade51(profile){
 if(!hub.terms.includes(profile.g))profile.g='五上'
 const q=profile.run
 if(q?.ids?.some(id=>retired51.has(id))){
  const pos=q.ids.slice(0,q.i).filter(byId).length
  const ids=q.ids.filter(byId)
  if(!ids[pos])profile.run=null
  else if(!byId(q.ids[q.i]))profile.run={ids,i:pos,n:0,first:q.first,pts:q.pts,opts:mix(byId(ids[pos]).o)}
  else Object.assign(q,{ids,i:pos})
 }
 return profile
}
function home(){
 upgrade51(d)
""")
change('ok(byId(id)&&record(l)','ok((byId(id)||retired51.has(id))&&record(l)')
change(' const q=x.run\n if(q!=null){',""" if(x.run!=null)ok(Array.isArray(x.run.ids)&&x.run.ids.every(id=>byId(id)||retired51.has(id)))
 upgrade51(x)
 const q=x.run
 if(q!=null){""")
change('DAILY PRACTICE　/','V51 · 独立训练营　/')
change('  ${rewardProgress()}\n  ${d.g===',"""  <div class="row"><button class="on" onclick="warmup49()">🌱 选择题热身 · 最多3题</button>
  <button onclick="search45()">查找题目 · 1,049 题</button></div>
  <p class="muted">热身优先当前学期，五下暂无选择题，使用五上练习。独立档案保存在本浏览器。<a href="https://zhaokui1985.github.io/EnglishAdventure/mobile/">进入家庭版</a></p>
  ${rewardProgress()}
  ${d.g===""")
change('return words.every(w=>text.includes(w))',r"return words.every(w=>/^#\d+$/.test(w)?w==='#'+x.guide46[0]:text.includes(w))")
change('</style>','.guide46{line-height:1.65}.guide46 button{margin:5px}.guide46 b{color:#754709}#results45{overflow-wrap:anywhere}</style>')
(root/'index.html').write_text(page,'utf8')
