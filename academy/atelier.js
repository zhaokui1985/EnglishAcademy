// Body offset, lean, hand offset, wind-up and follow-through in local coordinates.
const classMotion=[
 [9,0,.17,15,5,1.1,1.48],[-3,-6,-.08,9,-13,.55,.45],
 [-6,1,-.11,15,-5,.4,-.64],[19,5,.31,19,0,.65,.95],
 [6,3,.14,12,9,1.6,1.7],[-8,2,-.16,-6,-3,.2,.81]
]
const fringe=[
 'M-32 12Q-42 -33 -3 -33Q35 -32 36 2L20 -9 22 1 6 -11 -10 4 -8 -7 -22 0 -26 16Z',
 'M-30 21Q-45 -30 0 -34Q40 -31 35 17L26 -5Q8 -1 3 -12Q-3 0 -20 0L-24 21Z',
 'M-30 13Q-41 -33 -2 -32Q30 -33 37 0L18 -12Q8 1 -13 2L-6 -10 -25 0Z',
 'M-33 11Q-37 -37 5 -34L35 -15 39 7 20 -8 9 1 14 -10 -20 10 -14 -3Z',
 'M-34 12Q-39 -32 0 -34Q39 -32 35 14L26 -3Q7 1 3 -14Q-7 2 -23 -1L-25 15Z',
 'M-33 15L-37 -15 -24 -32 17 -33 35 -17 36 2 22 -7 24 0 9 -5 7 -1 -13 -2 -20 -9 -23 12Z'
]
function classBangs(j,hair){
 path(fringe[j],hair,plum,2)
 line('#ffffff56',2,-21,-9,-15,-13,-7,-14)
}
function classTail(j,hair,cloth,step,t){
 at(-23,-83,1,()=>{
  c.rotate(step*.13+Math.sin(t*3)*.05)
  if(j===0)path('M3 -11L-23 -22 -17 -6 -28 -4 -12 7 -17 12 3 17Z',hair,plum,2)
  if(j===1)path('M8 -19Q-26 -2 -16 22Q-9 37 -25 46Q10 51 14 16Z',hair,plum,2)
  if(j===2){
   path('M-4 -12Q-32 -27 -42 1L-33 -2Q-38 19 -51 24Q-16 29 -4 1Z',hair,plum,3)
   egg(-12,-7,5,8,cloth,plum,2)
  }
  if(j===3)for(const y of [0,9])path(`M-7 ${y}l-41 -8 -14 7 20 2 33 6Z`,cloth,plum,2)
  if(j===4)for(let i=0;i<5;i++)egg(-10-i*2,7+i*8,8-i*.65,7,hair,plum,2)
  if(j===5){egg(-11,-15,14,14,hair,plum,3);line('#ffce6b',3,-21,-8,-8,-20)}
 })
}
function classCoat(j,cloth,metal){
 const trim='#ffe293'
 if(j===0){
  path('M-23 -41L0 -34 22 -41 16 -25 0 -18 -16 -25Z',metal,plum,2)
  line(trim,3,-16,-36,0,-28,16,-36)
 }else if(j===1){
  path('M-15 -42L-28 -10 0 -16 27 -10 15 -42 0 -29Z',cloth,plum,2)
  line(trim,2,-20,-16,0,-21,20,-16)
 }else if(j===2){
  path('M-21 -41Q-20 -18 7 -12L2 -25 21 -20 14 -38Z',cloth,plum,2)
  line('#754238',6,-16,-41,13,-20);egg(0,-29,4,4,trim)
 }else if(j===3){
  path('M-18 -42L17 -42 22 -20 6 -9 0 -18 -14 -9Z','#352946',plum,2)
  line(cloth,5,-16,-40,11,-20);line(trim,2,15,-41,-10,-20)
 }else if(j===4){
  path('M-15 -42L15 -42 14 -16 0 -6 -14 -16Z',milk,plum,2)
  line(cloth,5,0,-39,0,-15);line(cloth,5,-9,-31,9,-31)
 }else{
  box(-19,-39,38,23,5,'#384964');box(-15,-37,30,14,3,metal)
  for(const x of [-10,0,10])line(plum,3,x,-34,x,-27)
  line(trim,4,-17,-19,16,-19)
 }
}
const dyePalette=[['原色',null],['朱砂','#f45c54'],['蜜金','#f4b534'],['青竹','#31bb8a'],['海蓝','#3799ec'],['鸢尾','#a277ed'],['樱粉','#ff93b4'],['墨夜','#455078']]
const dyeColor=slot=>dyePalette[saved.dyes?.[slot]]?.[1]
const forgeColors=['#bdd0de','#73dc87','#50cfff','#c587ff','#ffc142','#ff6173','#ff89e9']
function qualityTrim(slot,y,w){
 const grade=items[saved.worn[slot]]?.grade||0
 if(!grade)return
 at(0,y,w/20,()=>{
  const col=forgeColors[grade]
  for(const s of [-1,1])at(0,0,1,()=>{
   c.scale(s,1)
   if(grade>=4)path('M8 0L28 -19 25 -6 31 -9 22 3Z',col,plum,1.6)
   else if(grade>=3)path('M5 1L22 -12 18 3Z',col,plum,1.6)
   else if(grade>=2)line(col,3,3,1,18,-4)
  })
  path('M0 -8L6 -1 0 6 -6 -1Z',col,plum,1.6)
  if(grade>4)sparkle(0,-8,.5)
 })
}
function forgedWeapon(j,basic=false){
 const item=items[saved.worn[2]],g=basic?0:item.grade||0
 const color=dyeColor(2)||(basic?combatRoles[j][4]:relicColor(2,forgeColors[g])),edge=basic?roleJewels[j]:forgeColors[g]
 at(0,0,1,()=>{
  c.rotate(.71)
  line(plum,8,0,9,0,-46);line(color,4,0,8,0,-44)
  if(j===0||j===3){
   const blade=['M-6 -12L-6 -48 0 -59 6 -48 6 -12Z','M-8 -12L-10 -49 0 -66 10 -49 8 -12Z','M-8 -12L-14 -38 -6 -39 0 -70 6 -39 14 -38 8 -12Z','M-9 -12L-16 -51 -6 -43 0 -75 6 -43 16 -51 9 -12Z']
   for(const x of j===3?[-6,6]:[0])at(x,0,j===3?.72:1,()=>{
    c.rotate(x*.026);path(blade[Math.max(0,Math.min(3,g-1))],color,plum,3)
    line(milk,2,0,-18,0,-51)
   })
  }else if(j===1){
   egg(0,-53,14,14,color,plum,3);sparkle(0,-54,.8)
  }else if(j===2){
   path('M0 -69Q39 -29 0 12',null,plum,10);path('M0 -69Q39 -29 0 12',null,color,6)
   line('#573b51',2,0,-69,-6,-27,0,12)
   line('#ffce62',3,0,-67,6,-60);line('#ffce62',3,0,10,6,3)
  }else if(j===4){
   box(-22,-61,44,24,5,plum);box(-19,-58,38,18,4,color)
   for(const x of [-16,16])line('#fff4c1',4,x,-57,x,-41)
   path('M0 -60L9 -49 0 -38 -9 -49Z','#76432f',plum,2)
   path('M0 -56L5 -49 0 -42 -5 -49Z','#fff4bb')
  }else{
   box(-12,-63,24,48,5,plum);box(-9,-58,18,39,3,color)
   box(-15,-66,30,9,3,plum);line('#6cffff',3,-9,-63,9,-63)
   for(const y of [-52,-46,-40])line(plum,3,-9,y,9,y)
   egg(0,-28,6,6,'#81fcff',plum,2)
  }
  line(plum,7,-13,-13,13,-13);line(edge,4,-13,-13,13,-13)
  if(g>=2)path('M0 -23L7 -14 0 -6 -7 -14Z',edge,plum,2)
  if(g>=3)for(const s of [-1,1])at(0,0,1,()=>{
   c.scale(s,1)
   path(g>=4?'M4 -16L22 -36 19 -23 26 -27 17 -12Z':'M5 -15L18 -26 15 -13Z',edge,plum,2)
  })
  if(g>=4)sparkle(0,-14,.6)
  if(g>=5)for(const x of [-14,14])sparkle(x,-43,.45)
 })
}
function weaponAura(t){
 const item=items[saved.worn[2]]
 if(!item?.plus)return
 const col=dyeColor(2)||forgeColors[item.grade||0]
 at(0,0,1,()=>{
  c.rotate(.71);c.globalAlpha*=.34+.09*Math.sin(t*5)
  line(col,15+Math.min(15,item.plus*2),0,-12,0,-62)
  if(item.plus>=3)for(const s of [-1,1])sparkle(16*s,-38+17*Math.sin(t*4+s),.65)
 })
}
function weaponTrail(j,p,hit){
 if(hit<=.01||p>=1)return
 const item=items[saved.worn[2]],col=dyeColor(2)||forgeColors[item?.grade]||roleJewels[j]
 at(0,0,1,()=>{
  c.globalAlpha*=hit*.8
  const width=item?.plus>=3?12:7
  if(j===2||j===5){
   const end=65+80*p
   for(const y of j===2?[-15,-5,5]:[0]){
    line(col,width,39,y,end,y);line(milk,2,45,y,end,y)
   }
  }else if(j===1){
   c.rotate(p*3);egg(0,-52,27,27,null,col,4)
   for(const x of [-26,26])sparkle(x,-52,.8)
  }else{
   for(const dy of j===3?[-17,6]:[0]){
    c.beginPath();c.arc(0,dy,j===4?73:65,-1.9+p*.9,-1.8+p*3.5)
    c.strokeStyle=col;c.lineWidth=width;c.stroke()
    c.strokeStyle=milk;c.lineWidth=2;c.stroke()
   }
  }
 })
}
