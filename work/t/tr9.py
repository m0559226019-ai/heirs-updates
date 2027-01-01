from h import *
import shutil,sys
D='G.rpg.dbg.';S=json.loads(PRO);S.update(q=96,act={},lv=37,rk=5,form=3,wk=14,lk=['horn','sword'],eq=['horn',None,None],ld={'hawkk':2},wb=['ramk','shardk','crabk'],up=dict(a=9,h=6,e=5,s=4),gl=1430,sh=[0,1,2])
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '780x360').split('x'))
G=Game(w,h,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;G.world();G.step(1,20);ev(f"{D}put(-150,60)");G.step(6,10)
ck=lambda q:ev(f"document.querySelector('{q}').click()")
ck('#mnB');G.g.wait_for_timeout(1500);G.shot('tree')
for k in ('up','path','map','hero','log','net','opt'):
    ck(f'.nd[data-k={k}]');G.g.wait_for_timeout(500)
    if k!='map': G.shot(k)
    if k=='opt': ck('#opM');G.g.wait_for_timeout(200);G.shot('more');ck('#opM')
    ck({'map':'#mapX','log':'#lgX','opt':'#opX'}.get(k,'#pgQ'));G.g.wait_for_timeout(200);print(k,'back',ev("[...document.querySelectorAll('.scr')].filter(e=>!e.hidden).map(e=>e.id).join()"))
ck('.nd[data-k=book]');G.g.wait_for_timeout(400)
for i in (2,4,6,9): ev(f"document.querySelectorAll('.bl button')[{i}].click()");G.g.wait_for_timeout(400);G.shot('b%d'%i)
ck('#pgQ');ck('#trQ');G.step(.3);print(G.ev('G.mode()'),ev("[...document.querySelectorAll('.scr')].filter(e=>!e.hidden).map(e=>e.id).join()"),G.err);G.sheet(cols=3,k=.95);shutil.copy('c1.png','c_tr.png');G.end()
