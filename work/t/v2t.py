from h import *
S=json.loads(PRO);S.update(lv=14,rk=2,q=20,eq=['pulse','snatch'],gl=900,sv=3,fl=1);G=Game(915,412,lvl=1,save=json.dumps(S));D='G.rpg.dbg.';ev=G.ev;G.world();G.step(1.2)
print(ev("[...document.querySelectorAll('#qk,#qa,#qb')].map(e=>e.textContent)"));G.shot('hud')
ev(D+"openLog('now')");G.shot('log');ev(D+"openLog('side')");G.shot('side');ev(D+"openUps()");G.shot('ups');ev(D+"openMap()") ;G.shot('map');ev("document.getElementById('mapX').click()");G.step(.2);print(ev("G.mode()"),G.err);G.sheet(cols=2,k=.75);G.end()
