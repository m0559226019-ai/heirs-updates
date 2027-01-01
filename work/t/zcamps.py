from h import *
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,fl=1)
G=Game(420,200,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30)
print(G.ev("""(()=>{const D=G.rpg.dbg,o=[];const P={zwood:[140,-150],vio:[-61,177],zbridge:[-7,160],zmead:[-170,20],zcamp:[60,-190]};for(const k in P){const[x,z]=P[k];o.push(k+' '+D.camps.map(c=>[Math.hypot(c.x-x,c.z-z)|0,c.k||c.b||'',c.lv,c.wb?'BOSS':'',c.x|0,c.z|0]).filter(c=>c[0]<60).sort((a,b)=>a[0]-b[0]).map(c=>c.join('/')).join('  '))}o.push(JSON.stringify(Object.keys(D.camps[0])));o.push(JSON.stringify(D.camps.filter(c=>c.wb).map(c=>[c.wb,c.x|0,c.z|0])));return o.join('\\n')})()"""));G.end()
