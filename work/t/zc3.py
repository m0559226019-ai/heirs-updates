from h import *
S=json.loads(PRO);S.update(q=100,act={},lv=60,rk=6,fl=1)
G=Game(420,200,lvl=3,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30)
print(G.g.evaluate("""async()=>{const D=G.rpg.dbg,L=await import('./land.js'),o=[];for(let z=160;z<=196;z+=1.5){let r=z.toFixed(1).padStart(6)+' ';for(let x=-82;x<=-34;x+=1.5){const h=L.landY(x,z);r+=Math.hypot(x+61,z-177)<.8?'@':L.blocked(x,z,.5)?'#':h>10?'.':h>6?'-':h>1?'~':' '}o.push(r)}o.push(JSON.stringify(D.npcs.filter(n=>n.d.zo).map(n=>[n.id,n.p.x,n.p.y,n.p.z])));o.push(JSON.stringify(D.npcs.filter(n=>!n.d.zo&&Math.hypot(n.p.x+61,n.p.z-177)<40).map(n=>[n.id,n.p.x|0,n.p.z|0])));return o.join('\\n')}"""));G.end()
