from h import *
from fgt import S0
S=S0(34);S['at']=1000;w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '780x360').split('x'))
G=Game(w,h,lvl=3,save=json.dumps(S));ev=G.ev;c=lambda i:(ev(f"document.getElementById('{i}').click()"),G.g.wait_for_timeout(250))
G.g.wait_for_timeout(300);G.shot('home')
c('vs');G.g.wait_for_timeout(900);G.shot('pick');c('pb');c('tw2');G.shot('tower');c('tlX');c('onl');G.shot('net');ev("G.sel.md='hero';G.lobby()");G.shot('lobbyH');ev("G.sel.md='eq';G.lobby()");G.shot('lobbyE');ev("G.lobby0()");
ev("document.querySelector('#ntB button:last-child').click()");c('opB');G.shot('opts');c('opX')
G.world();G.step(1);D='G.rpg.dbg.';ev(D+"openPath()");G.shot('path');ev("document.getElementById('ptX').click()");ev(D+"openUps()");G.shot('ups');ev("document.getElementById('upX').click()");ev(D+"openBag()");G.shot('bag');ev("document.getElementById('bagX').click()");ev(D+"openLog('side')");G.shot('side');ev("document.getElementById('lgX').click()");ev(D+"openMap()");G.shot('map');ev("document.getElementById('mapX').click()");G.step(.4)
ev(D+"chapter(5)");G.step(2.2);G.shot('film');ev("G.rpg.skipCine()");G.step(1)
print(G.err);G.sheet(cols=3,k=.62);G.end()
