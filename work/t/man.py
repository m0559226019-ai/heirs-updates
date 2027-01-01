from h import *
G=Game(760,620,lvl=0,save=PRO);ev=G.ev;ev("document.querySelectorAll('body>*').forEach(e=>{if(e.tagName!=='CANVAS')e.style.visibility='hidden'})")
ev("G.hero('shihab').then(()=>window.k1=1)");G.g.wait_for_function('window.k1');y=ev("G.P().p.y")
sk=ev("G.P().m.sk");print(sk)
for c in ['menu','rest','rest2','proud',sk+'_st','ul_still','ul_crown',sk+'_a1','win']:
    ev("(()=>{const P=G.P();P.clip='%s';P.t=0;G.eye=[.9,%f,4.0,0,%f,0,32]})()"%(c,y+1.1,y+1.02))
    try: G.step(.25 if '_a1' in c else 1.3);G.shot(c)
    except Exception as e: print(c,str(e)[:100])
print([n[-16:] for n in G.names]);print(G.err);G.sheet(cols=3,k=.8);G.end()
