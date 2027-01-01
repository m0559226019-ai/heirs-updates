from h import *
import shutil
G=Game(780,360,lvl=2,save=PRO,init="localStorage.setItem('hm_arc','1')");ev=G.ev;ev("void G.go({p:'shihab',e:'kusuf',a:'desert',lv:.3,mf:3,ef:1,eq:['horn','wings','sword']})");G.g.wait_for_function('G.mode()==="play"',timeout=90000);G.step(1.2,20);ev("G.B().ai=99;G.P().en=100;G.P().core=80;G.P().ul=100");G.step(.2,20);m=G.g.mouse
def tap(i): b=G.g.query_selector('#'+i).bounding_box();m.move(b['x']+b['width']/2,b['y']+b['height']/2);m.down();G.step(.05,20);m.up();G.step(.1,20)
s=lambda t:print(t,ev("[G.P().st,G.P().form,G.P().en|0,G.P().core|0,G.mode()]"))
print(ev("[...document.querySelectorAll('#btns button,#lft button')].filter(e=>e.getClientRects().length&&getComputedStyle(e).display!=='none').map(e=>e.id).join()"));G.shot('d')
for k in ('hit','shot','dodge','s1','s2','s3','beam'): ev("G.P().en=100");tap(k);s(k);G.step(2.2,20)
b=G.g.query_selector('#cor').bounding_box();m.move(b['x']+20,b['y']+20);m.down();G.step(1,20);s('charging');m.up();G.step(.3,20);s('off');tap('wak');s('wak');G.step(.3,20);G.shot('w');print(G.err);G.sheet(cols=2);G.end()
