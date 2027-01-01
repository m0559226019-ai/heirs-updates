from h import *
import json,sys
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=10)
G=Game(600,400,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;G.world();G.step(2,30)
r=ev("""(async()=>{const D=G.rpg.dbg,L=await import('./land.js');const o=[];const P=(k,x,z)=>o.push([k,Math.round(x),Math.round(z)]);
D.camps.forEach((c,i)=>P('camp'+i,c.x??c.p.x,c.z??c.p.z));D.shr.forEach((c,i)=>P('shr'+i,(c.p||c).x,(c.p||c).z));D.stars.forEach((c,i)=>P('star'+i,(c.p||c).x,(c.p||c).z));D.chests.forEach((c,i)=>P('chest'+i,(c.p||c).x,(c.p||c).z));D.npcs.forEach(n=>P('n_'+n.id,n.p?n.p.x:n.x,n.p?n.p.z:n.z));try{(D.nests||[]).forEach((c,i)=>P('nest'+i,(c.p||c).x,(c.p||c).z))}catch(e){}
const H=[];for(let z=-200;z<=240;z+=20){const l=[];for(let x=-300;x<=80;x+=20)l.push([Math.round(L.landY(x,z)),Math.min(99,Math.round(L.roadD(x,z)))]);H.push(l)}return JSON.stringify([o,H])})()""")
o,H=json.loads(r)
near=[q for q in o if q[1] is not None and -330<q[1]<100 and -230<q[2]<260]
print(len(o),near)
print('z\\x',*[f'{x:7d}' for x in range(-300,81,20)])
for i,l in enumerate(H): print(f'{-200+i*20:4d}',*[f'{a:3d}/{b:<3d}' for a,b in l])
G.end()
