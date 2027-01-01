from h import *
import sys
W9=['kirin','fenix','draco','malik','emperor','salaf','zalam','lahab','jalid','jabal','riyah','zaman']
def mk(wb):
    S=json.loads(PRO);S.update(q=100,act={'m':{'s':0,'c':0}},lv=79,rk=7,form=4,fl=1,wk=30,ka=1,gv=1,hv=1,gl=100,gf=[0,1,2,3,4],lk=['karm','dawn','vthunder'],eq=['karm','dawn','vthunder'],wb=wb,up=dict(a=24,h=22,e=16,s=16),pos=[6,52]);return json.dumps(S)
G=Game(844,390,lvl=1,save=mk(W9[:-1]));G.g.set_default_timeout(0);ev=G.ev
def vis(): return ev("[...document.querySelectorAll('.scr')].filter(e=>!e.hidden).map(e=>e.id)")
def click(t): return ev("(()=>{const e=[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&b.textContent.includes('%s'))[0];if(!e)return 'none';e.click();return e.textContent.slice(0,60)})()"%t)
G.step(.3,20,True)
print('tales locked:',click('قصص الأبطال'));G.g.wait_for_timeout(400);G.shot('tales_locked');print(ev("(()=>{const e=[...document.querySelectorAll('button')].find(b=>b.textContent.includes('حكاية زوهان'));return e&&[e.disabled,e.textContent]})()"))
G.world();G.step(1,30)
print(ev("JSON.stringify(G.rpg.zo())"));ev("void G.rpg.zGo()");G.g.wait_for_timeout(400);G.step(.2,20);print('locked toast:',ev("document.getElementById('msg')&&document.getElementById('msg').textContent"),ev("G.rpg.zo().on"))
ev("G.rpg.menu()");G.g.wait_for_timeout(300);G.step(.2,20);G.shot('menu_locked');print(vis(),click('حكاية زوهان'));G.g.wait_for_timeout(300);G.step(.2,20);G.shot('locked_after');print(vis(),ev("G.rpg.zo().on"))
ev("G.rpg.save().wb.push('zaman')");ev("trQ.click()");G.step(.3,20)
ev("G.rpg.menu()");G.g.wait_for_timeout(300);G.step(.2,20);G.shot('menu_open');print('open:',click('حكاية زوهان'))
for i in range(120):
    G.g.wait_for_timeout(100);G.step(.1,20)
    if ev("G.rpg.zo().on&&G.rpg.dbg.hero().id==='zohan'"): break
print('in',ev("G.rpg.zo().on"),vis())
G.g.wait_for_timeout(1200);G.step(.5,20)
# set him at the end of chapter five, look at the pages
ev("(()=>{const s=G.rpg.save();s.done=['z1','z2','z3','z4','z5'];s.act={z6:{s:0,c:0}};s.tr='z6';s.zc=4;s.lv=7;s.rk=2;s.form=1;s.lk=['abyss'];s.eq=['abyss',null,null]})()");
for i in range(60):
    G.g.wait_for_timeout(100);G.step(.2,20)
    if ev("G.mode()==='world'&&!G.rpg.busy()"): break
print(ev("[G.mode(),G.rpg.busy(),JSON.stringify(G.rpg.save().act)]"));ev("G.rpg.dbg.put(-66,188)");G.step(2,30);ev("G.rpg.dbg.look(.4,.2)");G.step(1,30);G.shot('house')
ev("G.rpg.menu()");G.g.wait_for_timeout(300);G.step(.2,20);G.shot('zmenu')
for t in ('المهارات','التطوير','الأبطال','الكتاب','المهامّ','الخريطة'):
    r=click(t);G.g.wait_for_timeout(500);G.step(.2,20);G.shot('z_'+t);print(t,r,vis())
    if vis()==['pg']:
        G.g.wait_for_timeout(100);ev("pgQ.click()")
    elif vis()==['log']:
        for k in ('now','tale'): ev("(()=>{const b=document.querySelector('#log [data-t=\"%s\"]');b&&b.click()})()"%k);G.g.wait_for_timeout(200);G.shot('log_'+k)
        ev("lgX.click()")
    elif vis()==['mapS']: ev("[...document.querySelectorAll('#mapS button')].find(b=>b.textContent.trim()==='رجوع').click()")
    G.g.wait_for_timeout(300);G.step(.2,20)
    if vis()!=['tree']: print('  after',vis(),ev("[G.mode(),G.rpg.busy()]"));ev("G.rpg.menu()");G.g.wait_for_timeout(300)
print(G.err[:5]);G.sheet('/home/claude/work/t/zui.png',3,.6)
print('back:',click('عُد إلى حكاية شهاب'),vis())
for i in range(80):
    G.g.wait_for_timeout(100);G.step(.1,20)
    if ev("!G.rpg.zo().on&&G.rpg.dbg.hero().id==='shihab'&&!G.rpg.busy()"): break
G.g.wait_for_timeout(800);G.step(.5,20);print('main',ev("[G.rpg.zo().on,G.rpg.dbg.hero().id,G.rpg.save().lv,G.rpg.save().q,JSON.stringify(G.rpg.zo())]"),ev("JSON.stringify([JSON.parse(localStorage.wsh_world).lv,JSON.parse(localStorage.wsh_world_z).lv,Object.keys(JSON.parse(localStorage.wsh_world_z).act)])"))
# again in, then leave through the title page, and in from the tales page
ev("void G.rpg.zGo()")
for i in range(80):
    G.g.wait_for_timeout(100);G.step(.1,20)
    if ev("G.rpg.zo().on&&G.rpg.dbg.hero().id==='zohan'&&!G.rpg.busy()"): break
G.g.wait_for_timeout(900);G.step(.4,20);print('again',ev("[G.rpg.zo().on,G.rpg.save().lv,JSON.stringify(G.rpg.save().act)]"))
ev("G.rpg.menu()");G.g.wait_for_timeout(200);print('title:',click('القائمة الرئيس'), ev("[...document.querySelectorAll('.scr:not([hidden]) button')].map(b=>b.textContent.slice(0,24)).join(' | ')"))
G.g.wait_for_timeout(500);G.step(.3,20);print(ev("G.mode()"),ev("G.rpg.zo().on"),ev("JSON.parse(localStorage.wsh_world).lv"))
print(G.err[:5]);G.end()
