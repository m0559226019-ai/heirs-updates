from h import *
S=json.loads(PRO);S.update(lv=60,rk=7,form=4,q=60,eq=['pulse','snatch'],gl=900,sv=3,fl=1,wk=30,up=dict(a=14,h=14,e=8,s=8));G=Game(915,412,lvl=1,save=json.dumps(S));D='G.rpg.dbg.';ev=G.ev;G.world();G.step(1.2);ev(D+"hero().core=55");G.step(2)
ev("(()=>{const f=document.getElementById('form');f.dispatchEvent(new PointerEvent('pointerdown',{pointerId:5,bubbles:true}));f.dispatchEvent(new PointerEvent('pointerup',{pointerId:5,bubbles:true}))})()");G.step(.3);G.shot('strip')
print(ev("JSON.stringify(G.rpg.forms().map(q=>[q.n,q.x,q.ok]))"),ev("(()=>{document.querySelector('#fms button[data-i=\"2\"]').dispatchEvent(new PointerEvent('pointerdown',{pointerId:6,bubbles:true}))})()"));G.step(.2);G.shot('quick');G.step(.5);G.shot('form2');print(ev("[%shero().form,%shero().core,G.rpg.powNow()]"%(D,D)))
ev("G.rpg.shift(1)");G.step(.3);print(ev("[%shero().form,%shero().core,G.rpg.powNow()]"%(D,D)));ev("G.btn.ki=true;G.act('ki')");G.step(1.2);G.shot('ki');print(ev("[%shero().st,%shero().form,%shero().core,%shero().en]"%(D,D,D,D)));ev("G.btn.ki=false");G.step(.2)
print(G.err);G.sheet(cols=2,k=.8);G.end()
