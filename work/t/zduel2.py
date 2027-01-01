from h import *
G=Game(400,200,lvl=3,save=PRO,init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);print(G.g.evaluate(open('zduel2.js').read()));print(G.err[:4]);G.end()
