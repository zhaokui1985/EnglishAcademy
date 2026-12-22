def upgrade(g,base,read,catalog,hashes):
    def edit(a,b):
        nonlocal g
        assert a in g,a
        g=g.replace(a,b,1)
    def block(a,b,new):
        nonlocal g
        start=g.index(a)
        g=g[:start]+new+g[g.index(b,start):]
    for fname in ['files.js','outfits.js','atelier.js','mastery.js','redeem.js']:
        edit('function backupMenu(',read(base/fname).replace('HASHES',hashes)+'\nfunction backupMenu(')
    edit('let saved={}',f'const catalog={catalog}\nlet saved={{}}')
    edit("['存档备份',()=>backupMenu()]","['学习奖励',academyRedeem],['学习收藏',academyCloset],['存档迁移',portableMenu]")
    edit("['荣耀家园',homeMenu]","['荣耀家园',homeMenu],['存档迁移',portableMenu],['学习收藏',academyCloset]")
    edit("[...buttons,['返回',closePanel]]","[...buttons,['存档迁移',portableMenu],['返回',closePanel]]")
    edit("['错题本 · '+Object.keys(saved.misses)","['存档迁移',portableMenu],['学习收藏',academyCloset],['错题本 · '+Object.keys(saved.misses)")
    edit("['装备店',()=>gearShop()],['角色属性'","['装备店',()=>gearShop()],['学习收藏',academyCloset],['角色属性'")
    edit('${pet} ${done?', '${academyFurniture()} ${pet} ${done?')
    edit('applyGrowth(p)\n p.attack','applyGrowth(p)\n p.hp+=academySuit()\n p.attack')
    edit('canvas.height/144,72,76','canvas.height/144,canvas.width/2,canvas.height*76/144')
    edit('#heroBadge,#classFace{','#heroBadge,#classFace{height:auto!important;aspect-ratio:1;position:static;')
    edit("text('✦',-53,39", "if(j===saved.job&&(rank(0)||academyStyle('hat')))at(0,5,1.1,()=>kitCrown(j,t,true,accent))\n   text('✦',-53,39")
    edit("function drawRelicWeapon(){\n const color=relicColor(2,'#ffe36a'),jobId=items[saved.worn[2]].profession","function drawRelicWeapon(previewJob){\n const jobId=previewJob??items[saved.worn[2]]?.profession??saved.job,color=previewJob!=null?combatRoles[jobId][4]:relicColor(2,'#ffe36a')")
    edit("},true],['取消',()=>{look=old;saved.outfits", "},true],['读取 / 导出存档',()=>{look=old;saved.outfits=oldOutfits;portableMenu()}],['取消',()=>{look=old;saved.outfits")
    block(' if(job<2){\n  try{c.translate(98,260)','function portal(',''' try{c.translate(110,267);c.scale(1.43,1.43);drawHero(job,1,false,false,null,true)}
 finally{c=ctx}
}
''')
    edit('const cloth=(mage?', 'const cloth=j>=2?[combatRoles[j][4],"#4a5499","#116b7c"][tone%3]:(mage?')
    edit("const armor=equipped&&rank(1)?relicColor(1,['', '#91db70','#ffd667','#75e6ff'][rank(1)]):mage?'#8979ed':'#b9d4ea'", """const armor=equipped?kitTint(1,mage?'#8979ed':j>=2?combatRoles[j][5]:'#b9d4ea'):combatRoles[j][5]
  if(equipped)kitBack(t,walk)""")
    edit("egg(x,y,11,7,side<0?'#51304a':'#884451',ink,2)","""const boot=equipped&&(saved.worn[4]!=null||academyStyle('boot'))
   if(boot)box(x-9,y-11,18,14,3,kitTint(4,'#47af87'))
   egg(x,y,11,7,boot?kitTint(4,'#47af87'):side<0?'#51304a':'#884451',ink,2)""")
    edit("L9 33Z',cloth,ink,3)","L9 33Z',equipped&&saved.worn[8]!=null?kitTint(8,'#dc5573'):cloth,ink,3)")
    edit("egg(1,-44,5,5,gold,ink,2)","""egg(1,-44,5,5,gold,ink,2)
  if(equipped){
   kitChest(t,armor)
   if(saved.worn[8]!=null)line(kitTint(8,'#dc5573'),6,-21,-50,-40,-36,-46-step*5,-18)
   if(academyStyle('scarf')){egg(0,-48,24,6,'#ed3456',ink,2);line('#ed3456',6,-16,-45,-30,-24)}
   extraArt()
  }""")
    edit("if(equipped&&rank(0))sparkle(-23,-13,1.1)","kitCrown(j,t,equipped,cloth)")
    edit("if(mage||look[2]===1){","if(equipped&&academyStyle('hat')){egg(0,-21,33,6,kitTint(0,cloth),ink,2)}else if(mage||look[2]===1){")
    edit("if(look[2]!==1)for(const d","if(!(equipped&&academyStyle('hat'))&&look[2]!==1)for(const d")
    edit("if(saved.job<2)heroAction=", "heroAction=")
    edit("if(p<1)heroEffects(a,p)", "if(p<1&&saved.job<2)heroEffects(a,p)")
    edit('if(equipped&&rank(2)){c.translate','''if(equipped&&academyStyle('blade'))kitBlade(academyStyle('blade'))
   else if(equipped&&rank(2)){c.translate''')
    edit('else{\n   c.rotate(mage?.29:.66)',"""else if(j>=2&&!look[4]){c.translate(-24,23);drawRelicWeapon(j);c.translate(24,-23)}
   else{
    c.rotate(mage?.29:.66)""")
    edit("egg(0,0,9,9,armor,ink,3)","egg(0,0,9,9,equipped&&saved.worn[7]!=null?kitTint(7,'#fff6b3'):armor,ink,3)")
    for needle in [' if(on(4))for',' if(on(7))oval',' if(on(8))cape']:
        block(needle,'\n','')
    edit("if(on(16))for(const a of [-1,1])egg(7+a*14,-62","if(on(16))for(const a of [-1,1])egg(4+a*13,-71")
    edit("function courier(t){\n if(saved.job<2){","""function courier(t){
 const pet=catalog[saved.styleKit?.companion]
 if(pet)text(pet[0],px-facing*61,539-py+5*Math.sin(t*5),32,milk)
 {""")
    start=g.index(' const skin=',g.index('function courier(t){'))
    g=g[:start]+'}\n'+g[g.index('function friend(t)',start):]
    edit('c.rotate(-.29*flash)','c.rotate(-.29*flash+.17*Math.sin(Math.min(1,swing/.38)*Math.PI))')
    edit("const labels=j<2&&i===4?", "const labels=i===4?")
    edit("]:j<2&&i===3?","]:i===3?")
    block("if(j<2){ob.textContent=", " }\n ob.onclick", "ob.textContent='↻ '+['晨曦','暮色','极光'][saved.outfits[j]||0]\n")
    edit("else{oval(x,9,5,7,ink);oval(x-1,6,2,2,milk)}","else kitEye(x,j,ink)")
    edit("}else if(mage||look[2]===1){","}else if(look[2]===0&&!(equipped&&rank(0)))kitHead(j,cloth,armor)\n  else if(mage||look[2]===1){")
    edit("&&look[2]!==1)for(const d","&&(look[2]===2||look[2]===0&&j===0))for(const d")
    edit("'兔耳帽','星巫帽'","'职业帽','星巫帽'")
    edit("kitCrown(j,t,equipped,cloth)","kitCrown(j,t,equipped,cloth);kitPin(j)")
    edit("if(boot)box(x-9,y-11,18,14,3,kitTint(4,'#47af87'))","if(boot)kitBoot(x,y,side)")
    edit("const cloth=j>=2?", "const cloth=dyeColor(1)||(j>=2?")
    edit("[tone%3]\n const light=mage", "[tone%3])\n const light=mage")
    edit("c.translate(hit*7-wind*3,breath-3*Math.abs(step))","""const motion=classMotion[j]
 c.translate(hit*motion[0]-wind*3,breath-3*Math.abs(step)+hit*motion[1])
 classTail(j,hair,cloth,step,t)""")
    edit("c.rotate(.06*Number(walk)+.09*hit-.08*wind)","c.rotate(.06*Number(walk)+motion[2]*hit-.08*wind)")
    edit("if(mage)for(const x of [-13,0,13])", "classCoat(j,cloth,armor);if(mage)for(const x of [-13,0,13])")
    block("  path('M-29 8 Q-37 -31","  for(const x of [-8,17])","  classBangs(j,hair)\n")
    edit("kitCrown(j,t,equipped,cloth);kitPin(j)", """kitCrown(j,t,equipped,cloth);kitPin(j)
  if(equipped&&!academyStyle('hat'))qualityTrim(0,-22,25)""")
    edit("kitChest(t,armor)","kitChest(t,armor);if(!academyStyle('coat'))qualityTrim(1,-29,16)")
    edit("at(23-step*9+hit*12,-35-wind*14,1,()=>{","""at(23-step*9+hit*motion[3],-35-wind*14+hit*motion[4],1,()=>{
  if(equipped)weaponTrail(j,p,hit)
 """)
    edit("c.rotate(-wind*.85+hit*(mage?.53:1.34)+step*.12)", """c.rotate(-wind*motion[5]+hit*motion[6]+step*.12)
  if(equipped)weaponAura(t)""")
    edit("else if(equipped&&rank(2)){c.translate(-22,26);wornWeapon();c.translate(22,-26)}","else if(equipped&&rank(2))forgedWeapon(j)")
    edit("else if(j>=2&&!look[4]){c.translate(-24,23);drawRelicWeapon(j);c.translate(24,-23)}","else if(j>=2&&!look[4])forgedWeapon(j,true)")
    edit("look[4]?'#72eeff':'#daeeff',ink,3","dyeColor(2)||(look[4]?'#72eeff':'#daeeff'),ink,3")
    edit("L-10 -58Z',light,ink,2)","L-10 -58Z',dyeColor(2)||light,ink,2)")
    from combat_upgrade import apply
    apply(edit,block)
    return g
