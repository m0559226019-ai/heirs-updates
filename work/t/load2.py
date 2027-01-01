from h import *
G=Game(640,320,lvl=1,save=PRO,init="localStorage.setItem('hm_arc','1')")
G.g.on('console',lambda m:print('LOG',m.type,m.text[:300]) if m.type!='debug' else None)
G.ev("void G.enter().catch(e=>console.log('ENTERFAIL',e.stack))")
for i in range(6):
    G.g.wait_for_timeout(25000);print(G.ev("[G.mode(),document.getElementById('load').hidden,document.getElementById('load').innerText.slice(0,200)]"))
    if G.ev("G.mode()")=='world':break
print(G.err[:5]);G.end()
