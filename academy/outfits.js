const roleJewels=['#ff6449','#b891ff','#52e5a2','#ec75ba','#ffe380','#55edff']
function kitEye(x,j,ink){
 oval(x,9,5.6,7.8,ink)
 oval(x,12,3.7,3.4,roleJewels[j])
 oval(x,9,3,4,ink)
 oval(x-1.6,5.8,2.2,2.1,milk)
 oval(x+2,12,1,1,milk)
}
function kitPin(j){
 at(-29,-9,1,()=>{
  egg(0,0,7,7,'#ffd887',plum,2)
  path('M0 -6L5 0 0 6 -5 0Z',roleJewels[j],plum,1)
  oval(-1,-2,1.6,1.2,milk)
 })
}
function kitHead(j,cloth,armor){
 const gold='#ffdb86',gem=roleJewels[j]
 if(j===0){
  path('M-12 -31Q-22 -68 -53 -39L-39 -40 -44 -27Q-27 -41 -17 -23Z',cloth,plum,3)
  path('M-37 3Q-43 -43 0 -40Q35 -39 38 -6L5 -15Z',armor,plum,3)
  path('M-8 -39L3 -42 12 -14 4 -7 -3 -15Z',gold,plum,2)
 }else if(j===1){
  path('M-32 -20Q-17 -68 27 -61L44 -48 23 -51 33 -17Z',cloth,plum,3)
  egg(0,-19,46,8,cloth,plum,3)
  line(gold,3,-25,-28,0,-25,27,-29)
  sparkle(8,-27,.8);line(gold,2,41,-48,41,-37);egg(41,-35,4,5,gem,plum,1)
 }else if(j===2){
  path('M-38 2Q-44 -40 -5 -39L44 -30 17 -23 35 -12Q0 -25 -38 2Z','#22795e',plum,3)
  path('M-30 -11Q-58 -24 -53 -51Q-29 -43 -30 -11Z',gem,plum,2)
  line(gold,2,-46,-40,-30,-12)
 }else if(j===3){
  path('M-34 17Q-58 -18 -14 -49L28 -37Q47 -23 35 8Q22 -39 -17 -11Z','#463267',plum,3)
  line(gem,3,-36,-3,-15,-18,9,-21,31,-11)
 }else if(j===4){
  for(const s of [-1,1])at(s*26,-16,1,()=>{
   c.scale(s,1);path('M0 0Q21 -5 21 -32L9 -24 8 -30 -4 -10Z',milk,plum,2)
   line(gold,2,0,-3,14,-19)
  })
 }else{
  path('M-34 -10Q-33 -46 5 -40L31 -29 39 -17Z','#365274',plum,3)
  for(const s of [-1,1])egg(s*34,-1,7,13,gem,plum,3)
 }
 line(gold,2,-28,-10,3,-17,27,-13)
}
function kitBoot(x,y,s){
 at(x,y,1,()=>{
  c.scale(s,1)
  path('M-8 0L-10 -14 11 -18 8 -7 14 -3 10 3Z',kitTint(4,'#47af87'),plum,2)
  line('#ffdf85',2,-7,-11,8,-14)
  if(academyStyle('boot')===2)path('M6 -8L16 -18 14 -9 8 -5Z',milk,plum,1)
 })
}
function kitTint(slot,fallback){
 if(dyeColor(slot))return dyeColor(slot)
 const tint=academyStyle(({0:'hat',1:'coat',4:'boot',2:'blade'})[slot])
 if(tint)return tint===1?'#39bf92':'#56bdff'
 const it=items[saved.worn[slot]]
 if(it?.setId!=null)return relicSets[it.setId].color
 if(it&&slot<3)return ['#9adb61','#ffc751','#7edfff'][((it.base??saved.worn[slot])/3|0)%3]
 return fallback
}
function kitBack(t,walk){
 const flap=Math.sin(t*4),wing=academyStyle('wing')
 const suit=academySuit()
 if(suit){
  c.beginPath();c.ellipse(0,-4,39+flap*2,7,0,0,Math.PI*2)
  c.strokeStyle=suit===1?'#ffdf85':'#7efaff';c.lineWidth=2;c.stroke()
  for(const s of [-1,1])sparkle(s*34,-16+s*flap*6,.46)
 }
 if(wing)for(const s of [-1,1])at(s*14,-43,1,()=>{
  c.scale(s,1);c.rotate(flap*.15+(walk?.3:0))
  path('M0 0 Q32 -8 55 -55 Q62 -28 46 -15 L54 -19 Q47 0 29 4 L40 6 Q23 20 0 5Z',wing===1?'#efffff':'#ff763a',wing===1?'#518bcd':'#962743',3)
  path('M8 2 Q40 -13 51 -38 Q41 -9 17 6Z',wing===1?'#a4dffc':'#ffd557')
 })
 if(academyStyle('halo')){
  c.beginPath();c.ellipse(0,-161+flap*3,28,6,0,0,Math.PI*2);c.strokeStyle='#ffd66b';c.lineWidth=4;c.stroke()
  sparkle(24,-163+flap*3,.55)
 }
}
function kitCrown(j,t,active,color){
 const gem=active?kitTint(0,color):color,hat=active?academyStyle('hat'):0
 if(hat===1){
  path('M-37 -22L0 -40L38 -23L0 -11Z',gem,plum,3);line('#ffd86b',3,31,-21,31,-3)
 }else if(hat||active&&rank(0)){
  const h=hat===2?3:rank(0)
  if(h===1)for(let s of [-1,1])egg(s*11,-26,17,7,gem,plum,2,s*.5)
  else if(h===2)for(let s of [-1,1])at(s*21,-22,1,()=>{c.scale(s,1);path('M0 0L24 -24L20 -9L29 -12L10 5Z',gem,plum,2)})
  else path('M-26 -16 L-31 -42 L-10 -29 L0 -50 L10 -29 L31 -42 L26 -16Z',gem,plum,3)
  egg(0,-22,6,7,'#fff5b7',plum,2)
 }else if(j===2)path('M-30 -11 Q-62 -48 -33 -47 L-23 -20Z','#67eaa5',plum,2)
 else if(j===4)path('M-19 -19L-25 -43L-8 -31L0 -52L8 -31L25 -43L19 -19Z','#ffe275',plum,3)
 else if(j===5)for(let s of [-1,1]){egg(s*16,-23,14,11,'#6bf4ff',plum,4);line('white',2,s*16-4,-21,s*16+1,-27)}
 if(j===3)path('M-25 12 Q4 21 33 10 L20 27 L3 32 L-19 25Z','#372053',color,2)
}
function kitChest(t,base){
 const style=academyStyle('coat'),equipped=items[saved.worn[1]]
 if(!style&&!equipped)return
 const shape=style===1?0:style===2?2:equipped.setId!=null?equipped.setId%3:rank(1)-1
 const trim=style===1?'#ffe68d':style===2?'#e0ffff':'#fff4b7'
 if(shape===0){
  path('M-16 -39L-26 -12L-9 -15L0 -9L10 -14L25 -12L16 -39L0 -24Z',base,plum,2)
  line(trim,3,-13,-40,8,-16);line(trim,3,13,-40,-6,-18)
 }else if(shape===1){
  for(const s of [-1,1])at(0,0,1,()=>{
   c.scale(s,1);path('M3 -38L19 -46L32 -41L18 -29L4 -26Z',base,plum,2)
   line(trim,2,7,-33,20,-38)
  })
  sparkle(0,-30,.6)
 }else{
  for(const s of [-1,1])at(s*17,-39,1,()=>{
   c.scale(s,1);path('M-6 -4L8 -10L17 3L3 5L-5 2Z',base,plum,2);line(trim,2,0,-3,10,0)
  })
  path('M-11 -38L0 -33L11 -38L8 -23L0 -17L-8 -23Z',trim,plum,2)
  egg(0,-29,4,5,base,plum,1)
 }
 if(academySuit()||equipped?.plus>=3)sparkle(-19,-28,.4+.18*Math.sin(t*4))
}
function kitBlade(n){
 c.rotate(.68)
 line(plum,7,0,10,0,-40)
 path(n===1?'M-6 -12L-6 -48L0 -58L6 -48L6 -12Z':'M-9 -12L-14 -54L0 -78L14 -54L9 -12L0 -18Z',dyeColor(2)||(n===1?'#d69450':'#95faff'),plum,3)
 line('#fff5bf',3,0,-18,0,n===1?-51:-66);line('#ffb642',6,-15,-12,15,-12)
 egg(0,-12,5,5,n===1?'#36ce90':'#3e86e6',plum,2)
}
