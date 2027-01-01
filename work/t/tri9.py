from h import *
import json
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=21)
G=Game(800,400,lvl=2,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.world();G.step(3,30)
G.ev("G.rpg.dbg.put(430,128)");G.step(2,30,True)
print(G.ev("(()=>{const o=[];const h=G.rpg.dbg.hero().m.root;h.traverse(m=>{if(m.isMesh)o.push([m.geometry.index?m.geometry.index.count/3|0:0,m.geometry.drawRange.count,m.visible,m.lv,JSON.stringify(m.geometry.userData.L||0).slice(0,90)])});return JSON.stringify(o)})()"));G.end()
