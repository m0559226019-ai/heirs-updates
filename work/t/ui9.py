# every screen of the world, as it looks on a phone
from h import *
import json,shutil,sys
D='G.rpg.dbg.'
S=json.loads(PRO);S.update(q=64,act={},lv=24,rk=4,form=2,wk=6,eq=['pulse','snatch'],rl='horn',wb=['horn','ramk'],up=dict(a=9,h=6,e=5,s=4),gl=430)
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '780x360').split('x'))
G=Game(w,h,lvl=0,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev
print(ev("[...document.querySelectorAll('body>*')].map(e=>e.tagName+'#'+e.id+(e.hidden?'(h)':'')).join(' ')"))
G.world();G.step(1,20);ev(f"{D}put(-150,60)");G.step(3,10)
print(ev("Object.keys(G.rpg.dbg).join(' ')"))
for n,js in (('world','1'),('bag',"document.getElementById('bagB').click()"),('log',"document.getElementById('logB').click()"),('map',"document.getElementById('mapB').click()"),('set',"document.getElementById('setB').click()")):
    ev(js);G.g.wait_for_timeout(500);G.shot(n);print(n,ev("[...document.querySelectorAll('.scr,.pan,section')].filter(e=>!e.hidden&&e.offsetParent!==null).map(e=>e.id).join()"));
    ev("(()=>{const s=[...document.querySelectorAll('.scr')].filter(e=>!e.hidden&&e.offsetParent!==null);for(const e of s){const b=e.querySelector('.x,.cl,[data-x]');b&&b.click()}})()");G.g.wait_for_timeout(200)
for n in ('openPath','openUps'):
    try: ev(f"{D}{n}()");G.g.wait_for_timeout(500);G.shot(n)
    except Exception as e: print(n,str(e)[:100])
    ev("(()=>{const s=[...document.querySelectorAll('.scr')].filter(e=>!e.hidden&&e.offsetParent!==null);for(const e of s){const b=e.querySelector('.x,.cl,[data-x]');b&&b.click()}})()");G.g.wait_for_timeout(200)
print(G.err);G.sheet(cols=2,k=1.);shutil.copy('c1.png','c_ui.png');G.end()
