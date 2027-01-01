from h import *
G=Game(915,412,lvl=3,save=PRO);ev=G.ev;ev("window.AL=[];window.AppShell={ok(){AL.push('ok')},apply(){AL.push('apply')}}")
ev("appUpdate('get',43)");G.g.wait_for_timeout(200);G.shot('get');G.world();G.step(.5);ev("appUpdate('ready',100)");G.step(.5);G.g.wait_for_timeout(900);print('in world',ev("AL"),ev("G.mode()"));G.shot('w');ev("appBack()");G.step(.2)
ev("(()=>{const b=[...document.querySelectorAll('#bag button')].find(e=>/القائمة/.test(e.textContent));b&&b.click()})()");G.g.wait_for_timeout(1500);print('menu',ev("G.mode()"),ev("AL"));print(G.err);G.sheet(cols=1,k=.8);G.end()
