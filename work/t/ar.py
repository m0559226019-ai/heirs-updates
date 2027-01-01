from h import *
G=Game(1280,600,lvl=1,save=PRO);ev=G.ev;ev('G.lowres=1');ev('G.setLvl(1)');G.shot('home')
for a in ['valley','desert','coast','tower','frost','void','heart']:
    try:
        ev(f"void G.go({{p:'shihab',e:'saqr',a:'{a}',lv:.4,mf:1,ef:1}})");G.g.wait_for_function('G.mode()==="play"',timeout=90000);G.step(.6,20);G.g.wait_for_timeout(300);G.shot(a)
    except Exception as x: print(a,str(x)[:200])
G.sheet(k=.7);print(G.err);G.end()
