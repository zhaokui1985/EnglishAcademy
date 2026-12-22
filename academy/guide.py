from pathlib import Path
from playwright.sync_api import sync_playwright
from html import escape
from zipfile import ZipFile,ZIP_DEFLATED
root=Path(__file__).resolve().parents[1]
out=root/'英语训练营'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    tab=b.new_page()
    tab.goto((out/'冒险联动版.html').as_uri())
    rows=tab.evaluate("""()=>jobs.map(([name],j)=>{
      saved.job=j;look=[0,j%3,0,0,0]
      saved.styleKit={};saved.worn.fill(null)
      academyCloset()
      function grab(){renderPortrait();return $('portrait').toDataURL()}
      const before=grab()
      for(let n=0;n<6;n++){
        const id=makeRelic(j,n,2)
        saved.worn[items[id].positions[0]]=id
      }
      const after=grab()
      saved.styleKit={wing:j%2?34:33,halo:35,scarf:32}
      return [name,combatRoles[j][0],pathsByJob[j].map(x=>x[0]),skillKits[j],novaStyles[j][0],before,after,grab(),relicSets[j].name]
    })""")
    showcase=tab.evaluate("""()=>{
      saved.job=0;look=[0,0,0,0,0];saved.styleKit={};saved.worn.fill(null)
      function grab(){renderPortrait();return $('portrait').toDataURL()}
      const gallery=[0,2,3,4].map(g=>{
        for(let part=0;part<3;part++){
          const id=makeRelic(0,part,g,g===4?6:0)
          saved.worn[items[id].positions[0]]=id
        }
        return [grades[g]+(g===4?' +6':''),grab()]
      })
      saved.worn.fill(null)
      for(const n of [1,2]){
        saved.styleKit={}
        catalog.forEach((x,i)=>{if(x[3]==='套装'&&x[5]===n)saved.styleKit[x[4]]=i})
        gallery.push([n===1?'学徒套装':'智慧套装',grab()])
      }
      saved.dyes=[5,5,6,0,5]
      gallery.push(['智慧 · 鸢尾染色',grab()])
      return gallery
    }""")
    b.close()
html="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>六职业换装与技能图鉴</title>
<style>body{background:#f1f6f8;color:#203c53;font:16px/1.7 system-ui;margin:auto;max-width:900px;padding:18px}section{background:white;padding:18px;border-radius:20px;margin:18px auto;break-inside:avoid}h1,h2,b{color:#126952}figure{margin:0;text-align:center;flex:1}img{width:100%;max-width:200px}div{display:flex;border-radius:14px;background:linear-gradient(#c8e6ff,#fff3d0);padding-bottom:10px}td{padding:6px;border-bottom:1px solid #ddd}table{width:100%}a{color:#115949}small{color:#526780}</style>
<h1>V5 · 六职业换装与技能图鉴</h1><a href="冒险联动版.html">打开游戏</a>　<a href="开始训练.html">打开训练营</a>
<p>学习收藏 → 试衣间：点选单件或全套，与原装对比。未获得的外观可免费预览，获得后才能保存。穿齐四件会点亮脚下光环。</p>
<p>三幅图分别取自同一职业的游戏预览：基础造型、星铸套装、加学习商城外观。示例展示实际渲染效果，不会发放物品。</p>
<section><h2>换设备或升级前，先导出角色</h2>
<p>新版：更多 → 存档迁移 → 导出当前角色。每个档位分别保存一份 JSON 文件。旧版 V22 迁移工具：更多 → 存档备份 → 导出角色文件。</p>
<p>将文件传到新设备。在新版初次造型页选「读取 / 导出存档」，或打开「存档迁移」→ 读取文件 → 选择档位。覆盖前会自动保留该档一份备份。只导入自己保存的档案。进度从地图检查点继续，训练营积分、心愿和家长锁独立保存在原浏览器。</p>
<p>旧设备上的本地存档依赖原浏览器和文件路径或网址。如果手头的独立 V22 页面没有导出按钮，先备份原 HTML，再把迁移版 Adventure-V22.html 放回原位置，保持原文件名，用原浏览器刷新。请勿清除浏览数据。</p></section>
<section><h2>装备与学习收藏</h2>背包里穿戴装备，打开「身上装备」检查搭配。学习奖励码在「更多 → 学习奖励」输入；「学习收藏」可使用补给，切换伙伴、家园摆件和外观。学徒和智慧套装每套四件，穿齐分别加 1、2 生命。外观覆盖同部位装备，卸下后显示原装备。部分小饰品用共用图标或光点表示。<p>每个职业 8 个技能，选 4 个装配。经典战斗按 Q/W/R/F，冰雪与天空战斗按 1–4 或屏幕按钮。U 为独立职业大招。5 级可切换进阶方向。下表为基础技能配置，具体效果随地图和战斗规则变化。</p></section>
<section><h2>V5 · 技能与装备联动</h2><p>技能库新增升级：花费金币提升单个技能，最高 10 级，每级伤害和功能增强约 5%。各职业升级和重置加点互相独立。稀有及以上装备附带「技能词条」——提升某个技能的效果，同档叠加，上限 60%。星铸套装 2 件技能增效 5%、4 件冷却缩短 8%、6 件再增效 15%；所有冷却缩减总和上限 45%。</p><p>传说及以上专武赋予职业特效：战士震波打断、魔法师冰焰冻结、弓箭手穿透、刺客背刺追击、圣骑士攻击回血、机械师爆炸追加目标。职业加成分别为力量、智力与冷却、敏捷与暴击、幸运与暴伤、减伤与生命、智力与力量。U 键大招的范围、护体时间也随装备提升。换装预览会显示技能伤害、射程和冷却的变化。</p></section>"""
for title,desc,images in [
    ('装备品质','以战士为例：观察头饰、胸甲和武器的变化。武器强化后发光，强化到 +3 时增加星光，攻击拖尾也会加宽。',showcase[:4]),
    ('时装与染色','进入试衣间，选择头饰、服装、武器或战靴，再点色块。选原色可恢复默认配色。保存后该部位换装仍沿用染色。',showcase[4:])]:
    html+=f'<section><h2>{title}</h2><p>{desc}</p><div>'
    for label,src in images:
        html+=f'<figure><img src="{src}" alt="{label}"><figcaption>{label}</figcaption></figure>'
    html+='</div></section>'
for name,role,paths,skills,nova,a,b,c,suit in rows:
    html+=f'<section><h2>{name}　{role}</h2>进阶：{" / ".join(paths)}　<b>U · {nova}</b><div>'
    for src,title in zip([a,b,c],['基础造型',suit+'套装','叠加外观']):
        html+=f'<figure><img src="{src}" alt="{title}"><figcaption>{title}</figcaption></figure>'
    html+='</div><table>'
    for title,desc,cd,level,*_ in skills:
        html+=f'<tr><td><b>{title}</b></td><td>{escape(desc)}</td><td>Lv.{level} · {cd} 秒</td></tr>'
    html+='</table></section>'
(out/'职业与换装图鉴.html').write_text(html+'</html>',encoding='utf8')
with ZipFile(root/'EnglishAcademy-V5-Trial.zip','w',ZIP_DEFLATED) as z:
    for name in ['开始训练.html','冒险联动版.html','职业与换装图鉴.html','五上.pdf','五下.pdf','六上3.pdf','六上7.pdf']:
        if (out/name).is_file():z.write(out/name,'英语训练营/'+name)
    z.write(root/'Adventure-V22.html','旧版导出工具/Adventure-V22.html')
    z.write(root/'EnglishAdventure-OpenSource/LICENSE','LICENSE')
    z.write(root/'EnglishAdventure-OpenSource/assets/Kenney-License.txt','Kenney-License.txt')
